"""Stories of DSSegmented (components/selectors/segmented.py)."""

from PyQt6.QtCore import QSize

from mc_designsystem.components import DSOption, DSSegmented
from tests.support.interactions import focus, hover
from tests.support.story import DSMotionStory, DSPendingStory, DSStory, DSStoryState

COMPONENT = DSSegmented
DECLARED_STATES = frozenset(
    {
        DSStoryState.SELECTED,
        DSStoryState.EMPTY,
        DSStoryState.DISABLED,
        DSStoryState.HOVER,
        DSStoryState.FOCUS,
        DSStoryState.PRESSED,
    }
)
_SIZE = QSize(340, 80)
_OPTIONS = (
    DSOption("day", "Dia"),
    DSOption("week", "Semana"),
    DSOption("month", "Mês"),
)
_DISABLED_OPTIONS = (
    DSOption("day", "Dia"),
    DSOption("week", "Semana", enabled=False),
    DSOption("month", "Mês"),
)


def _segmented(options=_OPTIONS, **kwargs) -> DSSegmented:
    segmented = DSSegmented(options, animated=False, **kwargs)
    segmented.setFixedWidth(300)
    return segmented


_FOUR_OPTIONS = (
    DSOption("a", "Opção 1"),
    DSOption("b", "Opção 2"),
    DSOption("c", "Opção 3"),
    DSOption("d", "Opção 4"),
)


def _four_options() -> DSSegmented:
    segmented = DSSegmented(_FOUR_OPTIONS, animated=False)
    segmented.setFixedWidth(300)
    return segmented


def _hover_month(widget: DSSegmented) -> None:
    hover(widget, widget.option_rect("month").center())


STORIES = [
    # Width where the leftover pixels of the strip land on a different divider than an even split.
    DSStory(
        DSSegmented,
        "four-options",
        DSStoryState.DEFAULT,
        _four_options,
        _SIZE,
    ),
    DSStory(
        DSSegmented,
        "single",
        DSStoryState.SELECTED,
        lambda: _segmented(selected="week"),
        _SIZE,
    ),
    DSStory(
        DSSegmented,
        "multiple",
        DSStoryState.SELECTED,
        lambda: _segmented(selected=["day", "month"], multiple=True),
        _SIZE,
    ),
    DSStory(DSSegmented, "none", DSStoryState.EMPTY, _segmented, _SIZE),
    DSStory(
        DSSegmented,
        "option-disabled",
        DSStoryState.DISABLED,
        lambda: _segmented(_DISABLED_OPTIONS, selected="day"),
        _SIZE,
    ),
    DSStory(
        DSSegmented,
        "single",
        DSStoryState.HOVER,
        lambda: _segmented(selected="day"),
        _SIZE,
        interact=_hover_month,
    ),
    # Kept on purpose: in single mode the focused option is the selected one, so the component
    # draws nothing for focus and this renders exactly like "single" selected on "day".
    DSStory(
        DSSegmented,
        "single",
        DSStoryState.FOCUS,
        lambda: _segmented(selected="day"),
        _SIZE,
        interact=focus,
    ),
]


def _sliding() -> DSSegmented:
    segmented = DSSegmented(_OPTIONS, selected="day")
    segmented.setFixedWidth(300)
    return segmented


MOTION = [
    DSMotionStory(
        DSSegmented,
        "sliding",
        DSStoryState.SELECTED,
        _sliding,
        _SIZE,
        duration_ms=3000,
        actions=(
            (600, lambda widget: widget.set_selected(["week"])),
            (1400, lambda widget: widget.set_selected(["month"])),
            (2200, lambda widget: widget.set_selected(["day"])),
        ),
    ),
]

PENDING = [
    DSPendingStory(
        DSSegmented, "all", DSStoryState.PRESSED, "no visual in the component"
    ),
]
