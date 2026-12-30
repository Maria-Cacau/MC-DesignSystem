"""Aba API de um componente: parâmetros, métodos, propriedades e tipos de apoio."""

import dataclasses
import inspect
import re
from enum import Enum

from PyQt6.QtCore import pyqtSignal

from mc_designsystem import components, tokens

from .docstring import parse

_MODULE_PREFIX = re.compile(r"\b(?:\w+\.)+(?=\w)")
_DS_TYPE = re.compile(r"\bDS\w+")
_IDENTIFIER_TEXT = "Nome do componente e das partes dele, para os testes automatizados."
_OWN_PAGE = {"DSPalette", "DSIcon"}
_PACKAGE = "mc_designsystem."
_SUPPORT_CLASSES = {"DSAnimation", "DSImage"}
_SIGNAL_TYPES = {"QString": "str", "PyQt_PyObject": "object"}


def _type(annotation) -> str:
    if annotation is inspect.Parameter.empty:
        return ""
    if isinstance(annotation, str):
        return annotation
    return _MODULE_PREFIX.sub("", inspect.formatannotation(annotation))


def _value(default) -> str:
    if isinstance(default, Enum):
        return f"{type(default).__name__}.{default.name}"
    return repr(default)


def _code(text: str) -> str:
    return f"<code>{text.replace('|', '&#124;')}</code>" if text else ""


def _table(header: tuple[str, ...], rows: list[tuple[str, ...]]) -> str:
    lines = [header, tuple("---" for _ in header), *rows]
    return "\n".join(f"| {' | '.join(line)} |" for line in lines)


def _lineage(component: type) -> list[type]:
    """O componente e as bases dele que são do pacote, da mais próxima à mais distante."""
    return [base for base in component.__mro__ if base.__module__.startswith(_PACKAGE)]


def _arguments(component: type) -> dict[str, str]:
    arguments: dict[str, str] = {}
    for base in _lineage(component):
        arguments = parse(base.__doc__ or "").arguments | arguments
    return arguments


def _description(component: type, name: str, arguments: dict[str, str]) -> str:
    if name in arguments:
        return arguments[name]
    if name == "identifier":
        return _IDENTIFIER_TEXT
    member = getattr(component, name, None)
    if isinstance(member, property) and member.fget.__doc__:
        return " ".join(inspect.getdoc(member.fget).split("\n\n")[0].split())
    return ""


def parameters(component: type) -> str:
    """Tabela dos parâmetros do construtor, com tipo, padrão e descrição."""
    arguments = _arguments(component)
    rows = [
        (
            _code(name),
            _code(_type(parameter.annotation)),
            "obrigatório"
            if parameter.default is inspect.Parameter.empty
            else _code(_value(parameter.default)),
            _description(component, name, arguments),
        )
        for name, parameter in inspect.signature(component).parameters.items()
        if name != "parent"
    ]
    return _table(("Nome", "Tipo", "Padrão", "O que faz"), rows)


@dataclasses.dataclass(frozen=True)
class Members:
    """Membros públicos de um componente, com o caminho da classe que define cada um."""

    methods: dict[str, str]
    properties: dict[str, str]
    signals: dict[str, str]


def members(component: type) -> Members:
    """Membros públicos do componente e das bases do pacote.

    Só entra o que tem docstring, e eventos do Qt reescritos, como `enterEvent`, ficam de fora.
    """
    found = Members({}, {}, {})
    for base in _lineage(component):
        for name, member in vars(base).items():
            known = found.methods | found.properties | found.signals
            if name.startswith("_") or name.endswith("Event") or name in known:
                continue
            path = f"{base.__module__}.{base.__qualname__}.{name}"
            if isinstance(member, pyqtSignal):
                found.signals[name] = _signal_value(member)
            elif isinstance(member, property) and member.fget.__doc__:
                found.properties[name] = path
            elif (
                isinstance(member, classmethod) or inspect.isfunction(member)
            ) and member.__doc__:
                found.methods[name] = path
    return found


def _signal_value(signal: pyqtSignal) -> str:
    values = signal.signatures[0].split("(")[-1].rstrip(")")
    return ", ".join(_SIGNAL_TYPES.get(value, value) for value in values.split(","))


def signals(component: type) -> str:
    """Tabela dos sinais e do que cada um emite; vazia quando não há nenhum."""
    rows = [
        (_code(name), _code(value) or "nada")
        for name, value in members(component).signals.items()
    ]
    return _table(("Nome", "Emite"), rows) if rows else ""


def _is_support_type(name: str) -> type | None:
    kind = getattr(components, name, None) or getattr(tokens, name, None)
    if name in _OWN_PAGE or not inspect.isclass(kind):
        return None
    documented = issubclass(kind, Enum) or dataclasses.is_dataclass(kind)
    return kind if documented or name in _SUPPORT_CLASSES else None


def support_types(component: type) -> list[type]:
    """Tipos do pacote que aparecem na API ou na docstring, incluindo os que eles citam."""
    api_members = members(component)
    functions = [component]
    functions += [getattr(component, name) for name in api_members.methods]
    functions += [getattr(component, name).fget for name in api_members.properties]
    texts = []
    for function in functions:
        signature = inspect.signature(function)
        texts += [_type(item.annotation) for item in signature.parameters.values()]
        texts.append(_type(signature.return_annotation))
    texts.append(component.__doc__)
    found: dict[str, type] = {}
    while texts:
        for name in _DS_TYPE.findall(texts.pop(0)):
            kind = _is_support_type(name)
            if kind is None or name in found:
                continue
            found[name] = kind
            if dataclasses.is_dataclass(kind):
                texts += [_type(field.type) for field in dataclasses.fields(kind)]
    return list(found.values())


def support_type(kind: type) -> str:
    """Seção de um tipo de apoio: descrição e os membros do enum ou campos da dataclass."""
    doc = inspect.cleandoc(kind.__doc__ or "")
    lines = [f"### {kind.__name__}\n", f"{doc}\n"]
    if issubclass(kind, Enum):
        lines.append(" ".join(_code(member.name) for member in kind))
        return "\n".join(lines) + "\n"
    if not dataclasses.is_dataclass(kind):
        lines += [f"::: {path}\n" for path in members(kind).methods.values()]
        return "\n".join(lines)
    rows = []
    for item in dataclasses.fields(kind):
        default = "obrigatório"
        if item.default is not dataclasses.MISSING:
            default = _code(_value(item.default))
        elif item.default_factory is not dataclasses.MISSING:
            default = _code(f"{item.default_factory.__name__}()")
        rows.append((_code(item.name), _code(_type(item.type)), default))
    lines.append(_table(("Campo", "Tipo", "Padrão"), rows))
    return "\n".join(lines) + "\n"
