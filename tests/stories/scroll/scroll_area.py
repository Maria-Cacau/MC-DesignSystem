"""Stories of DSScrollArea (components/scroll/scroll_area.py)."""

from PyQt6.QtCore import QPoint, QSize, Qt
from PyQt6.QtTest import QTest
from PyQt6.QtWidgets import QVBoxLayout, QWidget

from mc_designsystem.components import DSLabel, DSScrollArea
from tests.support.interactions import hover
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


_THUMB_Y, _TRACK_Y, _DRAG = 20, 100, 70


def _point_at(y: int):
    return lambda area: hover(area.verticalScrollBar(), QPoint(5, y))


def _press(area: DSScrollArea) -> None:
    bar = area.verticalScrollBar()
    QTest.mousePress(bar, Qt.MouseButton.LeftButton, pos=QPoint(5, _THUMB_Y))


def _release(area: DSScrollArea) -> None:
    bar = area.verticalScrollBar()
    QTest.mouseRelease(bar, Qt.MouseButton.LeftButton, pos=QPoint(5, _THUMB_Y))


def _drag(start_ms: int, begin: int, end: int) -> list:
    """Moves the pressed thumb from `begin` to `end` in one second, a step every 40 ms."""
    return [
        (start_ms + step * 40, _point_at(_THUMB_Y + begin + (end - begin) * step // 25))
        for step in range(1, 26)
    ]


MOTION = [
    DSMotionStory(
        DSScrollArea,
        "scroll-bar",
        DSStoryState.HOVER,
        _scroll_area,
        _SIZE,
        duration_ms=5200,
        actions=(
            (600, _point_at(_TRACK_Y)),
            (1200, _point_at(_THUMB_Y)),
            (1700, _press),
            *_drag(1900, 0, _DRAG),
            *_drag(3200, _DRAG, 0),
            (4400, _release),
            (4700, lambda area: hover(area.viewport())),
        ),
    )
]
