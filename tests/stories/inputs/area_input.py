"""Stories of DSAreaInput (components/inputs/area_input.py)."""

from PyQt6.QtCore import QSize

from mc_designsystem.components import DSAreaInput
from mc_designsystem.tokens import DSStatusType
from tests.support.interactions import focus
from tests.support.story import DSPendingStory, DSStory, DSStoryState

COMPONENT = DSAreaInput
DECLARED_STATES = frozenset(
    {
        DSStoryState.EMPTY,
        DSStoryState.FILLED,
        DSStoryState.FOCUS,
        DSStoryState.ERROR,
        DSStoryState.DISABLED,
        DSStoryState.HOVER,
        DSStoryState.PRESSED,
    }
)
_SIZE = QSize(320, 170)
_ERROR_SIZE = QSize(320, 190)
_NOTES = "Entregar depois das 18h.\nTocar a campainha duas vezes.\nFrágil: figuras de chocolate."


def _area(**kwargs) -> DSAreaInput:
    field = DSAreaInput("Observações", **kwargs)
    field.setFixedWidth(280)
    return field


def _error() -> DSAreaInput:
    field = _area(text=_NOTES)
    field.set_status(DSStatusType.ERROR, "As observações estão muito longas.")
    return field


def _disabled() -> DSAreaInput:
    field = _area(text=_NOTES)
    field.set_enabled(False)
    return field


STORIES = [
    DSStory(
        DSAreaInput,
        "placeholder",
        DSStoryState.EMPTY,
        lambda: _area(placeholder="Observações de entrega"),
        _SIZE,
    ),
    DSStory(
        DSAreaInput, "filled", DSStoryState.FILLED, lambda: _area(text=_NOTES), _SIZE
    ),
    DSStory(
        DSAreaInput,
        "filled",
        DSStoryState.FOCUS,
        lambda: _area(text=_NOTES),
        _SIZE,
        interact=lambda widget: focus(widget._edit),
    ),
    DSStory(DSAreaInput, "error-message", DSStoryState.ERROR, _error, _ERROR_SIZE),
    DSStory(DSAreaInput, "filled", DSStoryState.DISABLED, _disabled, _SIZE),
]

PENDING = [
    DSPendingStory(
        DSAreaInput, "all", DSStoryState.HOVER, "no visual in the component"
    ),
    DSPendingStory(
        DSAreaInput, "all", DSStoryState.PRESSED, "no visual in the component"
    ),
]
