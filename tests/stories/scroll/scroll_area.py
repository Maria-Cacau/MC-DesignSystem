"""Stories of DSScrollArea (components/scroll/scroll_area.py)."""

from PyQt6.QtCore import QSize
from PyQt6.QtWidgets import QVBoxLayout, QWidget

from mc_designsystem.components import DSLabel, DSScrollArea
from tests.support.scrolling import DRAG_THE_BAR, DRAG_THE_BAR_MS
from tests.support.story import DSMotionStory, DSStory, DSStoryState

COMPONENT = DSScrollArea
DECLARED_STATES = frozenset({DSStoryState.DEFAULT, DSStoryState.HOVER})
PENDING = []
_SIZE = QSize(240, 160)


def _scroll_area() -> DSScrollArea:
    content = QWidget()
    layout = QVBoxLayout(content)
    for number in range(1, 13):
        layout.addWidget(DSLabel(f"Pedido {number}"))
    area = DSScrollArea(content)
    area.setFixedSize(200, 120)
    return area


STORIES = [DSStory(DSScrollArea, "overflow", DSStoryState.DEFAULT, _scroll_area, _SIZE)]


MOTION = [
    DSMotionStory(
        DSScrollArea,
        "scroll-bar",
        DSStoryState.HOVER,
        _scroll_area,
        _SIZE,
        duration_ms=DRAG_THE_BAR_MS,
        actions=DRAG_THE_BAR,
    )
]
