"""Stories of DSStatusBar (components/status_bar/status_bar.py)."""

from PyQt6.QtCore import QSize

from mc_designsystem.components import DSStatusBar
from mc_designsystem.tokens import DSStatusType
from tests.support.story import DSPendingStory, DSStory, DSStoryState

COMPONENT = DSStatusBar
DECLARED_STATES = frozenset({DSStoryState.DEFAULT, DSStoryState.LOADING})
_SIZE = QSize(380, 64)
_DEFAULT = DSStoryState.DEFAULT


def _bar(status: DSStatusType = DSStatusType.SUCCESS, **kwargs) -> DSStatusBar:
    bar = DSStatusBar("Sincronizado com a loja", status, **kwargs)
    bar.setFixedWidth(340)
    return bar


STORIES = [
    *(
        DSStory(
            DSStatusBar,
            f"status-{status.value}",
            _DEFAULT,
            lambda status=status: _bar(status),
            _SIZE,
        )
        for status in DSStatusType
    ),
    DSStory(DSStatusBar, "no-dot", _DEFAULT, lambda: _bar(dot=False), _SIZE),
    DSStory(
        DSStatusBar, "trailing", _DEFAULT, lambda: _bar(trailing="12:40:07"), _SIZE
    ),
]

PENDING = [
    DSPendingStory(DSStatusBar, "blinking", DSStoryState.LOADING, "animated"),
]
