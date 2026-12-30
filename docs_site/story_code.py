"""Código de cada variação: o que a story chamou para montar o widget, escrito como código de uso."""

import sys
from collections.abc import Callable, Iterable, Iterator, ValuesView
from contextlib import contextmanager
from dataclasses import MISSING, dataclass, field, fields, is_dataclass
from enum import Enum
from inspect import Parameter, isclass, isfunction, signature
from typing import Any

from PyQt6.QtCore import QObject
from PyQt6.QtGui import QColor
from PyQt6.QtWidgets import QWidget

from mc_designsystem.components import DSAnimation, DSImage
from tests.support.story import DSStory, DSStoryState, component_slug

from .code_format import Call, Node, Sequence, statement

_RECORDED = ("mc_designsystem.", "PyQt6.QtWidgets")
_FRAMING = frozenset({"setFixedWidth", "setFixedHeight", "setFixedSize"})
_STILL_IMAGE = frozenset({"animated"})
_FROM_THE_MOUSE = (DSStoryState.HOVER, DSStoryState.FOCUS, DSStoryState.PRESSED)


@dataclass
class _Step:
    """Uma chamada da story: criou `result` ou agiu sobre `target`."""

    function: str
    args: tuple
    kwargs: dict[str, Any]
    result: object = None
    target: object = None


@dataclass
class _Recording:
    """Chamadas feitas pelo módulo da story, na ordem."""

    scope: dict[str, Any]
    building: bool = True
    steps: list[_Step] = field(default_factory=list)

    def from_story(self) -> bool:
        """Se quem chamou foi a story, e não o componente por dentro."""
        return sys._getframe(2).f_globals is self.scope

    def add(self, step: _Step) -> None:
        self.steps.append(step)


def _explicit(function: Callable, kwargs: dict[str, Any]) -> dict[str, Any]:
    """`kwargs` sem o que repete o padrão, sem funções da story e sem o que só serve à imagem."""
    try:
        parameters = signature(function).parameters
    except ValueError:
        parameters = {}
    defaults = {name: parameter.default for name, parameter in parameters.items()}
    return {
        name: value
        for name, value in kwargs.items()
        if name not in _STILL_IMAGE
        and not isfunction(value)
        and (
            defaults.get(name, Parameter.empty) is Parameter.empty
            or value != defaults[name]
        )
    }


def _recording_call(
    target: object, path: str, function: Callable, recording: _Recording
) -> Callable:
    def call(*args, **kwargs):
        recording.add(_Step(path, args, kwargs, target=target))
        return function(*args, **kwargs)

    return call


class _RecordingPart:
    """No lugar de uma parte pública do widget, como a animação: anota o que a story chama nela."""

    def __init__(
        self, owner: object, name: str, part: QObject, recording: _Recording
    ) -> None:
        self._owner = owner
        self._name = name
        self._part = part
        self._recording = recording

    def __getattr__(self, name: str):
        value = getattr(self._part, name)
        if not callable(value):
            return value
        path = f"{self._name}.{name}"
        return _recording_call(self._owner, path, value, self._recording)


def _recording_widget(cls: type, recording: _Recording) -> type:
    """Subclasse de `cls` que anota a criação e as chamadas vindas da story."""

    def __init__(self, *args, **kwargs) -> None:  # noqa: N807  # subclasse montada em tempo de execução
        cls.__init__(self, *args, **kwargs)
        if recording.from_story():
            explicit = _explicit(cls, kwargs)
            recording.add(_Step(cls.__name__, args, explicit, result=self))

    def __getattribute__(self, name: str):  # noqa: N807  # subclasse montada em tempo de execução
        value = cls.__getattribute__(self, name)
        if name.startswith("_") or not recording.from_story():
            return value
        if callable(value):
            return _recording_call(self, name, value, recording)
        if isinstance(value, QObject) and recording.building:
            return _RecordingPart(self, name, value, recording)
        return value

    return type(
        cls.__name__,
        (cls,),
        {"__init__": __init__, "__getattribute__": __getattribute__},
    )


class _RecordingCall:
    """No lugar de uma função, ou de uma classe que não é widget: anota a chamada, inclusive de `from_*`."""

    def __init__(self, cls: type, recording: _Recording) -> None:
        self._cls = cls
        self._recording = recording

    def __call__(self, *args, **kwargs):
        return self._create(self._cls, self._cls.__name__, args, kwargs)

    def __getattr__(self, name: str):
        value = getattr(self._cls, name)
        if not callable(value):
            return value
        path = f"{self._cls.__name__}.{name}"
        return lambda *args, **kwargs: self._create(value, path, args, kwargs)

    def _create(self, function: Callable, path: str, args: tuple, kwargs: dict):
        result = function(*args, **kwargs)
        explicit = _explicit(function, kwargs)
        self._recording.add(_Step(path, args, explicit, result=result))
        return result


def _recording_name(value: Any, recording: _Recording) -> Any:
    if isclass(value) and issubclass(value, QObject):
        return _recording_widget(value, recording)
    return _RecordingCall(value, recording)


@contextmanager
def _recorded(story: DSStory) -> Iterator[_Recording]:
    """Troca, no módulo da story, as classes e funções que ela usa pelas que anotam."""
    scope = story.build.__globals__
    recording = _Recording(scope)
    original = {
        name: value
        for name, value in scope.items()
        if (isfunction(value) or isclass(value))
        and value.__module__.startswith(_RECORDED)
        and not (isclass(value) and issubclass(value, Enum))
    }
    scope.update(
        {name: _recording_name(value, recording) for name, value in original.items()}
    )
    try:
        yield recording
    finally:
        scope.update(original)


class _Writer:
    """Escreve os passos como código, com variável só para o que é usado mais de uma vez."""

    def __init__(self, widget: QWidget, steps: list[_Step]) -> None:
        self._widget = widget
        self._steps = [step for step in steps if not self._only_frames(step)]
        self._created = {id(step.result): step for step in self._steps if step.result}
        self._names: dict[int, str] = {}

    def write(self) -> str:
        """O código, um passo por linha."""
        lines = []
        for step in self._steps:
            if step.target is not None:
                call = self._call(step, f"{self._names[id(step.target)]}.")
                lines.append(statement(call))
            elif step.result is None:
                lines.append(statement(self._call(step)))
            elif self._needs_name(step.result):
                name = self._name(step)
                lines.append(statement(self._call(step), f"{name} = "))
                self._names[id(step.result)] = name
        return "\n".join(lines)

    def _only_frames(self, step: _Step) -> bool:
        """Tamanho dado ao componente só para a foto: o que corta o conteúdo faz parte do uso."""
        if step.target is not self._widget or step.function not in _FRAMING:
            return False
        hint = self._widget.sizeHint()
        natural = {
            "setFixedWidth": (hint.width(),),
            "setFixedHeight": (hint.height(),),
            "setFixedSize": (hint.width(), hint.height()),
        }[step.function]
        return all(
            size >= needed for size, needed in zip(step.args, natural, strict=True)
        )

    def _needs_name(self, created: object) -> bool:
        if created is self._widget:
            return True
        uses = sum(
            value is created
            for step in self._steps
            for value in _flat([step.args, step.kwargs.values()])
        )
        return uses > 1 or any(step.target is created for step in self._steps)

    def _name(self, step: _Step) -> str:
        kind = type(step.result).__name__
        if kind.startswith("DS"):
            name = component_slug(type(step.result)).removeprefix("ds_")
        elif step.result is self._widget:
            name = "area"
        elif kind == "QWidget":
            name = "content"
        else:
            name = "layout" if kind.endswith("Layout") else kind[1:].lower()
        taken = sum(used.rstrip("_0123456789") == name for used in self._names.values())
        return f"{name}_{taken + 1}" if taken else name

    def _call(self, step: _Step, prefix: str = "") -> Call:
        args = [(None, self._value(value)) for value in step.args]
        args += [(name, self._value(value)) for name, value in step.kwargs.items()]
        return Call(prefix + step.function, args)

    def _value(self, value: Any) -> Node:  # noqa: PLR0911  # um retorno por tipo de valor
        if id(value) in self._names:
            return self._names[id(value)]
        if id(value) in self._created:
            return self._call(self._created[id(value)])
        if isinstance(value, Enum):
            return f"{type(value).__qualname__}.{value.name}"
        if isinstance(value, QColor):
            return Call("QColor", [(None, f'"{value.name().upper()}"')])
        if isinstance(value, DSImage):
            return self._image(value)
        if isinstance(value, DSAnimation):
            return Call("DSAnimation.from_file", [(None, '"animacao.gif"')])
        if isinstance(value, (list, tuple)):
            return Sequence([self._value(item) for item in value])
        if is_dataclass(value):
            return self._dataclass(value)
        return _literal(value)

    def _image(self, image: DSImage) -> Call:
        """Imagem criada fora da story: ícone, ou um arquivo qualquer."""
        if image.is_icon:
            return Call("DSImage.from_icon", [(None, self._value(image.icon_glyph))])
        return Call("DSImage.from_file", [(None, '"foto.png"')])

    def _dataclass(self, value: Any) -> Call:
        args = []
        for item in fields(value):
            current = getattr(value, item.name)
            required = item.default is MISSING and item.default_factory is MISSING
            default = (
                item.default
                if item.default_factory is MISSING
                else item.default_factory()
            )
            if required or current != default:
                name = None if required else item.name
                args.append((name, self._value(current)))
        return Call(type(value).__name__, args)


def _flat(values: Iterable) -> Iterator[object]:
    """Os valores, entrando nas listas."""
    for value in values:
        if isinstance(value, (list, tuple, ValuesView)):
            yield from _flat(value)
        else:
            yield value


def _literal(value: Any) -> str:
    """`repr` com aspas duplas quando o texto permite."""
    text = repr(value)
    if isinstance(value, str) and text.startswith("'") and '"' not in value:
        return '"' + text[1:-1] + '"'
    return text


def story_code(story: DSStory) -> str | None:
    """Código que monta a variação; `None` quando o estado vem do mouse ou do teclado."""
    if story.state in _FROM_THE_MOUSE:
        return None
    with _recorded(story) as recording:
        widget = story.build()
        recording.building = False
        if story.interact:
            widget.show()
            story.interact(widget)
            widget.hide()
    code = _Writer(widget, recording.steps).write()
    widget.deleteLater()
    return code
