"""Stories of DSTabs (components/selectors/tabs.py)."""

from PyQt6.QtCore import QSize

from mc_designsystem.components import DSOption, DSTabs
from tests.support.interactions import focus, hover
from tests.support.story import DSMotionStory, DSPendingStory, DSStory, DSStoryState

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
    hover(widget, widget.option_rect("done").center())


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


def _sliding() -> DSTabs:
    tabs = DSTabs(_OPTIONS, "open")
    tabs.setFixedWidth(340)
    return tabs


MOTION = [
    DSMotionStory(
        DSTabs,
        "sliding",
        DSStoryState.SELECTED,
        _sliding,
        _SIZE,
        duration_ms=3000,
        actions=(
            (600, lambda widget: widget.set_current("paid")),
            (1400, lambda widget: widget.set_current("done")),
            (2200, lambda widget: widget.set_current("open")),
        ),
    ),
]

PENDING = [
    DSPendingStory(DSTabs, "all", DSStoryState.PRESSED, "no visual in the component"),
]
