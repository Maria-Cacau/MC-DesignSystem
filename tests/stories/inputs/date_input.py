"""Stories of DSDateInput (components/inputs/date_input.py)."""

from datetime import date

from PyQt6.QtCore import QSize

from mc_designsystem.components import DSDateInput
from mc_designsystem.tokens import DSStatusType
from tests.support.interactions import focus
from tests.support.story import DSPendingStory, DSStory, DSStoryState

COMPONENT = DSDateInput
DECLARED_STATES = frozenset(
    {
        DSStoryState.DEFAULT,
        DSStoryState.FOCUS,
        DSStoryState.ERROR,
        DSStoryState.DISABLED,
        DSStoryState.HOVER,
        DSStoryState.PRESSED,
    }
)
_SIZE = QSize(320, 110)
_ERROR_SIZE = QSize(320, 130)
_DATE = date(2026, 12, 24)


def _date_input() -> DSDateInput:
    field = DSDateInput("Data de entrega", date=_DATE)
    field.setFixedWidth(280)
    return field


def _error() -> DSDateInput:
    field = _date_input()
    field.set_status(DSStatusType.ERROR, "Escolha um dia útil.")
    return field


def _disabled() -> DSDateInput:
    field = _date_input()
    field.set_enabled(False)
    return field


STORIES = [
    DSStory(DSDateInput, "date", DSStoryState.DEFAULT, _date_input, _SIZE),
    DSStory(
        DSDateInput,
        "date",
        DSStoryState.FOCUS,
        _date_input,
        _SIZE,
        interact=lambda widget: focus(widget._edit),
    ),
    DSStory(DSDateInput, "error-message", DSStoryState.ERROR, _error, _ERROR_SIZE),
    DSStory(DSDateInput, "date", DSStoryState.DISABLED, _disabled, _SIZE),
]

PENDING = [
    DSPendingStory(
        DSDateInput, "all", DSStoryState.HOVER, "no visual in the component"
    ),
    DSPendingStory(
        DSDateInput, "all", DSStoryState.PRESSED, "no visual in the component"
    ),
    DSPendingStory(DSDateInput, "calendar", DSStoryState.DEFAULT, "popup"),
]
