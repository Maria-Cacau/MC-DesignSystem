"""Scenarios of ds_paint_bar (components/indicators/_bar_paint.py):

- Paints the rect with the color
- Corners are rounded by the radius
- Zero or negative width paints nothing
"""

import pytest
from PyQt6.QtCore import QRectF
from PyQt6.QtGui import QColor, QImage, QPainter

from mc_designsystem.components.indicators._bar_paint import ds_paint_bar
from tests.support.charts import close

RED = QColor(255, 0, 0)
WHITE = QColor("white")


def _paint(rect: QRectF, radius: float) -> QImage:
    image = QImage(40, 20, QImage.Format.Format_ARGB32)
    image.fill(WHITE)
    painter = QPainter(image)
    painter.setRenderHint(QPainter.RenderHint.Antialiasing)
    ds_paint_bar(painter, rect, RED, radius)
    painter.end()
    return image


class TestPaintBar:
    def test_paints_the_rect_with_the_color(self):
        # When
        image = _paint(QRectF(4, 4, 30, 10), 0)
        # Then
        assert close(image.pixelColor(20, 9), RED)
        assert close(image.pixelColor(2, 9), WHITE)
        assert close(image.pixelColor(36, 9), WHITE)

    def test_corners_are_rounded_by_the_radius(self):
        # When
        square = _paint(QRectF(4, 4, 30, 10), 0)
        rounded = _paint(QRectF(4, 4, 30, 10), 5)
        # Then
        assert close(square.pixelColor(4, 4), RED)
        assert close(rounded.pixelColor(4, 4), WHITE)
        assert close(rounded.pixelColor(19, 4), RED)

    @pytest.mark.parametrize("width", [0, -5])
    def test_zero_or_negative_width_paints_nothing(self, width):
        # When
        image = _paint(QRectF(4, 4, width, 10), 5)
        # Then
        assert all(
            close(image.pixelColor(x, y), WHITE)
            for x in range(image.width())
            for y in range(image.height())
        )
