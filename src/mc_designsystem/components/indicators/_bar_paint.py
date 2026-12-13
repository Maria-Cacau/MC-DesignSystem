"""Desenho de barras arredondadas."""

from PyQt6.QtCore import QRectF, Qt
from PyQt6.QtGui import QBrush, QColor, QPainter


def ds_paint_bar(
    painter: QPainter, rect: QRectF, brush: QColor | QBrush, radius: float
) -> None:
    """Desenha uma barra arredondada preenchida em `rect`; sem largura, não desenha nada."""
    if rect.width() <= 0:
        return
    painter.setPen(Qt.PenStyle.NoPen)
    painter.setBrush(brush)
    painter.drawRoundedRect(rect, radius, radius)
