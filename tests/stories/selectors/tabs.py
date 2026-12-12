"""Stories of DSTabs (components/selectors/tabs.py)."""

from PyQt6.QtCore import QSize

from mc_designsystem.components import DSOption, DSTabs
from tests.support.interactions import focus, hover
from tests.support.story import DSPendingStory, DSStory, DSStoryState

COMPONENT = DSTabs
DECLARED_STATES = frozenset(
    {
        DSStoryState.SELECTED,
        DSStoryState.DISABLED,
        DSStoryState.HOVER,
        DSStoryState.FOCUS,
        DSStoryState.PRESSED,
    }
)
_SIZE = QSize(380, 90)
_OPTIONS = (
    DSOption("open", "Abertos"),
    DSOption("paid", "Pagos"),
    DSOption("done", "Entregues"),
)
_DISABLED_OPTIONS = (
    DSOption("open", "Abertos"),
    DSOption("paid", "Pagos", enabled=False),
    DSOption("done", "Entregues"),
)


def _tabs(options=_OPTIONS, current="open") -> DSTabs:
    tabs = DSTabs(options, current, animated=False)
    tabs.setFixedWidth(340)
    return tabs


def _hover_last(widget: DSTabs) -> None:
    hover(widget, widget._option_rect(2).center().toPoint())


STORIES = [
    DSStory(DSTabs, "tabs", DSStoryState.SELECTED, lambda: _tabs(), _SIZE),
    DSStory(
        DSTabs,
        "option-disabled",
        DSStoryState.DISABLED,
        lambda: _tabs(_DISABLED_OPTIONS),
        _SIZE,
    ),
    DSStory(
        DSTabs, "tabs", DSStoryState.HOVER, lambda: _tabs(), _SIZE, interact=_hover_last
    ),
    DSStory(DSTabs, "tabs", DSStoryState.FOCUS, lambda: _tabs(), _SIZE, interact=focus),
]

PENDING = [
    DSPendingStory(DSTabs, "all", DSStoryState.PRESSED, "no visual in the component"),
]
