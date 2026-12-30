"""Stories of DSSelectInput (components/inputs/select_input.py)."""

from PyQt6.QtCore import QSize

from mc_designsystem.components import DSOption, DSSelectInput
from mc_designsystem.tokens import DSIcon, DSStatusType
from tests.support.story import DSPendingStory, DSStory, DSStoryState

COMPONENT = DSSelectInput
DECLARED_STATES = frozenset(
    {
        DSStoryState.EMPTY,
        DSStoryState.FILLED,
        DSStoryState.ERROR,
        DSStoryState.DISABLED,
        DSStoryState.HOVER,
        DSStoryState.PRESSED,
    }
)
_SIZE = QSize(380, 110)
_ERROR_SIZE = QSize(380, 130)
_OPTIONS = (
    DSOption("pix", "Pix"),
    DSOption("card", "Cartão de crédito"),
    DSOption("cash", "Dinheiro"),
)


def _select(options=_OPTIONS, **kwargs) -> DSSelectInput:
    field = DSSelectInput(options, "Forma de pagamento", **kwargs)
    field.setFixedWidth(340)
    return field


def _error() -> DSSelectInput:
    field = _select(current="pix")
    field.set_status(DSStatusType.ERROR, "Esta forma de pagamento não está disponível.")
    return field


def _disabled() -> DSSelectInput:
    field = _select(current="pix")
    field.set_enabled(False)
    return field


def _custom_icon() -> DSSelectInput:
    field = _select(current="card")
    field.set_icon(DSIcon.SEARCH)
    return field


STORIES = [
    DSStory(DSSelectInput, "placeholder", DSStoryState.EMPTY, _select, _SIZE),
    DSStory(
        DSSelectInput,
        "selected",
        DSStoryState.FILLED,
        lambda: _select(current="card"),
        _SIZE,
    ),
    DSStory(DSSelectInput, "custom-icon", DSStoryState.FILLED, _custom_icon, _SIZE),
    DSStory(DSSelectInput, "error-message", DSStoryState.ERROR, _error, _ERROR_SIZE),
    DSStory(DSSelectInput, "selected", DSStoryState.DISABLED, _disabled, _SIZE),
]

PENDING = [
    DSPendingStory(
        DSSelectInput, "all", DSStoryState.HOVER, "no visual in the component"
    ),
    DSPendingStory(
        DSSelectInput, "all", DSStoryState.PRESSED, "no visual in the component"
    ),
    DSPendingStory(DSSelectInput, "list", DSStoryState.DEFAULT, "popup"),
    DSPendingStory(DSSelectInput, "search", DSStoryState.DEFAULT, "popup"),
    DSPendingStory(DSSelectInput, "with-code", DSStoryState.DEFAULT, "popup"),
    DSPendingStory(DSSelectInput, "trailing-footer", DSStoryState.DEFAULT, "popup"),
    DSPendingStory(DSSelectInput, "empty-action", DSStoryState.DEFAULT, "popup"),
]
