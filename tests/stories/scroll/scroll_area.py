"""Stories of DSScrollArea (components/scroll/scroll_area.py)."""

from PyQt6.QtCore import QSize
from PyQt6.QtWidgets import QVBoxLayout, QWidget

from mc_designsystem.components import DSLabel, DSScrollArea
from tests.support.story import DSStory, DSStoryState

COMPONENT = DSScrollArea
DECLARED_STATES = frozenset({DSStoryState.DEFAULT})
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
