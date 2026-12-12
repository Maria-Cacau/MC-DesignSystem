"""Stories of DSIconLabel (components/icons/_icon_label.py)."""

from PyQt6.QtCore import QSize

from mc_designsystem.components import DSIconLabel
from mc_designsystem.tokens import DSIcon, DSIconSize, DSPalette
from tests.support.story import DSStory, DSStoryState

COMPONENT = DSIconLabel
DECLARED_STATES = frozenset({DSStoryState.DEFAULT})
PENDING = []

STORIES = [
    DSStory(
        DSIconLabel,
        "md",
        DSStoryState.DEFAULT,
        lambda: DSIconLabel(DSIcon.SEARCH, DSIconSize.MD, DSPalette().text),
        QSize(80, 64),
    )
]
