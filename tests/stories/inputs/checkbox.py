"""Stories of DSCheckbox (components/inputs/checkbox.py)."""

from PyQt6.QtCore import QSize, Qt

from mc_designsystem.components import DSCheckbox, DSOption
from tests.support.interactions import focus, hover
from tests.support.story import DSPendingStory, DSStory, DSStoryState

COMPONENT = DSCheckbox
DECLARED_STATES = frozenset(
    {
        DSStoryState.DEFAULT,
        DSStoryState.HOVER,
        DSStoryState.FOCUS,
        DSStoryState.DISABLED,
        DSStoryState.PRESSED,
    }
)
_SIZE = QSize(240, 130)
_WIDE_SIZE = QSize(420, 80)
_OPTIONS = (
    DSOption("choc", "Chocolate"),
    DSOption("honey", "Mel"),
    DSOption("nuts", "Castanhas", enabled=False),
)
_FIRST = "choc"


def _checkbox() -> DSCheckbox:
    checkbox = DSCheckbox(_OPTIONS)
    checkbox.set_checked(["honey"])
    return checkbox


def _horizontal() -> DSCheckbox:
    checkbox = _checkbox()
    checkbox.set_orientation(Qt.Orientation.Horizontal)
    return checkbox


def _disabled() -> DSCheckbox:
    checkbox = _checkbox()
    checkbox.setEnabled(False)
    return checkbox


STORIES = [
    DSStory(DSCheckbox, "vertical-mixed", DSStoryState.DEFAULT, _checkbox, _SIZE),
    DSStory(DSCheckbox, "horizontal", DSStoryState.DEFAULT, _horizontal, _WIDE_SIZE),
    DSStory(
        DSCheckbox,
        "vertical-mixed",
        DSStoryState.HOVER,
        _checkbox,
        _SIZE,
        interact=lambda widget: hover(widget._boxes[_FIRST]),
    ),
    DSStory(
        DSCheckbox,
        "vertical-mixed",
        DSStoryState.FOCUS,
        _checkbox,
        _SIZE,
        interact=lambda widget: focus(widget._boxes[_FIRST]),
    ),
    DSStory(DSCheckbox, "all", DSStoryState.DISABLED, _disabled, _SIZE),
]

PENDING = [
    DSPendingStory(
        DSCheckbox, "all", DSStoryState.PRESSED, "no visual in the component"
    ),
]
