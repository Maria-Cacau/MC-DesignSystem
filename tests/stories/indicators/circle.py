"""Stories of DSCircle (components/indicators/circle.py)."""

from PyQt6.QtCore import QSize
from PyQt6.QtWidgets import QLabel

from mc_designsystem.components import DSCircle
from mc_designsystem.tokens import DSStatusType
from tests.support.story import DSStory, DSStoryState

COMPONENT = DSCircle
DECLARED_STATES = frozenset({DSStoryState.DEFAULT})
PENDING = []


def _dot() -> DSCircle:
    circle = DSCircle(6, DSStatusType.SUCCESS.color)
    circle.setFixedHeight(circle.diameter)
    return circle


def _with_content() -> DSCircle:
    label = QLabel("3")
    label.setStyleSheet("color: white; background: transparent;")
    return DSCircle(32, DSStatusType.SUCCESS.color, label)


STORIES = [
    DSStory(DSCircle, "dot", DSStoryState.DEFAULT, _dot, QSize(64, 64)),
    DSStory(
        DSCircle, "with-content", DSStoryState.DEFAULT, _with_content, QSize(80, 80)
    ),
]
