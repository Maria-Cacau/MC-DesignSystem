"""Stories of DSTextInput (components/inputs/text_input.py)."""

from PyQt6.QtCore import QSize, Qt

from mc_designsystem.components import DSImage, DSInputType, DSTextInput
from mc_designsystem.tokens import DSIcon, DSStatusType
from tests.support.interactions import focus
from tests.support.story import DSPendingStory, DSStory, DSStoryState

COMPONENT = DSTextInput
DECLARED_STATES = frozenset(
    {
        DSStoryState.DEFAULT,
        DSStoryState.EMPTY,
        DSStoryState.FILLED,
        DSStoryState.FOCUS,
        DSStoryState.ERROR,
        DSStoryState.DISABLED,
        DSStoryState.HOVER,
        DSStoryState.PRESSED,
    }
)
_SIZE = QSize(320, 110)
_ERROR_SIZE = QSize(320, 130)


def _input(**kwargs) -> DSTextInput:
    field = DSTextInput("Cliente", **kwargs)
    field.setFixedWidth(280)
    return field


def _filled(**kwargs) -> DSTextInput:
    return _input(text="Maria Cacau", **kwargs)


def _error() -> DSTextInput:
    field = _filled()
    field.set_status(DSStatusType.ERROR, "Este cliente já está cadastrado.")
    return field


def _disabled() -> DSTextInput:
    field = _filled()
    field.set_enabled(False)
    return field


def _mono_number() -> DSTextInput:
    return _input(
        text="1250.50",
        input_type=DSInputType.DECIMAL,
        mono=True,
        alignment=Qt.AlignmentFlag.AlignRight,
    )


def _help_text() -> DSTextInput:
    field = _filled()
    field.set_help_text("Aparece no comprovante do pedido.")
    return field


def _error_icon() -> DSTextInput:
    field = _filled()
    field.set_status(
        DSStatusType.ERROR,
        "Revise este campo.",
        DSImage.from_icon(DSIcon.WARNING),
    )
    return field


def _read_only() -> DSTextInput:
    field = _filled()
    field.set_read_only(True)
    return field


def _focus_editor(widget: DSTextInput) -> None:
    focus(widget._edit)
    widget._edit.deselect()


STORIES = [
    DSStory(
        DSTextInput,
        "placeholder",
        DSStoryState.EMPTY,
        lambda: _input(placeholder="Nome completo"),
        _SIZE,
    ),
    DSStory(DSTextInput, "filled", DSStoryState.FILLED, _filled, _SIZE),
    DSStory(
        DSTextInput,
        "required",
        DSStoryState.DEFAULT,
        lambda: _input(required=True, placeholder="Nome completo"),
        _SIZE,
    ),
    DSStory(
        DSTextInput,
        "filled",
        DSStoryState.FOCUS,
        _filled,
        _SIZE,
        interact=_focus_editor,
    ),
    DSStory(DSTextInput, "error-message", DSStoryState.ERROR, _error, _ERROR_SIZE),
    DSStory(DSTextInput, "filled", DSStoryState.DISABLED, _disabled, _SIZE),
    DSStory(DSTextInput, "mono-number", DSStoryState.FILLED, _mono_number, _SIZE),
    DSStory(DSTextInput, "help-text", DSStoryState.FILLED, _help_text, _ERROR_SIZE),
    DSStory(DSTextInput, "error-icon", DSStoryState.ERROR, _error_icon, _ERROR_SIZE),
    DSStory(DSTextInput, "read-only", DSStoryState.FILLED, _read_only, _SIZE),
]

PENDING = [
    DSPendingStory(
        DSTextInput, "all", DSStoryState.HOVER, "no visual in the component"
    ),
    DSPendingStory(
        DSTextInput, "all", DSStoryState.PRESSED, "no visual in the component"
    ),
]
