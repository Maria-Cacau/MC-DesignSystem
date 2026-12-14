"""The mouse on a scroll bar, for the moving stories: over it, over the thumb and dragging."""

from PyQt6.QtCore import QPoint, Qt
from PyQt6.QtTest import QTest
from PyQt6.QtWidgets import QAbstractScrollArea

from tests.support.interactions import hover

_THUMB_Y, _TRACK_Y, _DRAG = 20, 100, 70


def _point_at(y: int):
    return lambda area: hover(area.verticalScrollBar(), QPoint(5, y))


def _press(area: QAbstractScrollArea) -> None:
    bar = area.verticalScrollBar()
    QTest.mousePress(bar, Qt.MouseButton.LeftButton, pos=QPoint(5, _THUMB_Y))


def _release(area: QAbstractScrollArea) -> None:
    bar = area.verticalScrollBar()
    QTest.mouseRelease(bar, Qt.MouseButton.LeftButton, pos=QPoint(5, _THUMB_Y))


def _drag(start_ms: int, begin: int, end: int) -> list:
    """Moves the pressed thumb from `begin` to `end` in one second, a step every 40 ms."""
    return [
        (start_ms + step * 40, _point_at(_THUMB_Y + begin + (end - begin) * step // 25))
        for step in range(1, 26)
    ]


DRAG_THE_BAR_MS = 5200
DRAG_THE_BAR = (
    (600, _point_at(_TRACK_Y)),
    (1200, _point_at(_THUMB_Y)),
    (1700, _press),
    *_drag(1900, 0, _DRAG),
    *_drag(3200, _DRAG, 0),
    (4400, _release),
    (4700, lambda area: hover(area.viewport())),
)
