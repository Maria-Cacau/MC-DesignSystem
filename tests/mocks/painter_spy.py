from dataclasses import dataclass

from PyQt6.QtCore import QRectF
from PyQt6.QtGui import QColor, QFont, QPainter, QPixmap


@dataclass(frozen=True)
class DrawnText:
    text: str
    rect: QRectF
    font: QFont
    color: QColor


class PainterSpy(QPainter):
    """QPainter that records the texts and pixmaps drawn from Python, still drawing them."""

    def __init__(self, device):
        super().__init__(device)
        self.texts: list[DrawnText] = []
        self.pixmaps: list[QPixmap] = []

    def drawText(self, rect, flags, text):
        self.texts.append(
            DrawnText(text, QRectF(rect), QFont(self.font()), self.pen().color())
        )
        super().drawText(rect, flags, text)

    def drawPixmap(self, point, pixmap):
        self.pixmaps.append(QPixmap(pixmap))
        super().drawPixmap(point, pixmap)
