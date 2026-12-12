"""Stories of DSDot (components/indicators/dot.py)."""

from PyQt6.QtCore import QSize

from mc_designsystem.components import DSDot
from mc_designsystem.tokens import DSStatusType
from tests.support.story import DSStory, DSStoryState

COMPONENT = DSDot
DECLARED_STATES = frozenset({DSStoryState.DEFAULT})
PENDING = []

STORIES = [
    DSStory(
        DSDot,
        "default",
        DSStoryState.DEFAULT,
        lambda: _dot(),
        QSize(64, 64),
    )
]


def _dot() -> DSDot:
    dot = DSDot(DSStatusType.SUCCESS.color)
    dot.setFixedHeight(dot.diameter)
    return dot
