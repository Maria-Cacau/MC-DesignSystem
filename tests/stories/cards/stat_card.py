"""Stories of DSStatCard (components/cards/stat_card.py)."""

from PyQt6.QtCore import QSize
from PyQt6.QtGui import QColor

from mc_designsystem.components import DSStatCard
from tests.support.story import DSStory, DSStoryState

COMPONENT = DSStatCard
DECLARED_STATES = frozenset({DSStoryState.DEFAULT})
PENDING = []
_SIZE = QSize(260, 150)
_DEFAULT = DSStoryState.DEFAULT

STORIES = [
    DSStory(
        DSStatCard,
        "basic",
        _DEFAULT,
        lambda: DSStatCard("Pedidos hoje", "128"),
        _SIZE,
    ),
    DSStory(
        DSStatCard,
        "subtitle",
        _DEFAULT,
        lambda: DSStatCard("Pedidos hoje", "128", subtitle="+12% em relação a ontem"),
        _SIZE,
    ),
    DSStory(
        DSStatCard,
        "accent",
        _DEFAULT,
        lambda: DSStatCard("Pedidos hoje", "128", accent=QColor("#7C3AED")),
        _SIZE,
    ),
]
