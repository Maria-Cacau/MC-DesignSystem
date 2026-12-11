from PyQt6.QtCore import QRectF, Qt
from PyQt6.QtGui import QColor, QFont, QFontDatabase, QPainter

from maria_cacau.design_system.v6.tokens import DSFontFamily, DSIcon

ICON_FONT_FAMILY = DSFontFamily.ICON.value.name
_PLACEHOLDER_GLYPH = "⊠"


def glyph(icon: DSIcon) -> str:
    if ICON_FONT_FAMILY in QFontDatabase.families():
        return icon.value
    return _PLACEHOLDER_GLYPH


def icon_font(size: int) -> QFont:
    font = QFont(ICON_FONT_FAMILY)
    font.setPixelSize(int(size))
    return font


def paint_icon(painter: QPainter, rect: QRectF, icon: DSIcon, size: int, color: QColor) -> None:
    painter.save()
    painter.setRenderHint(QPainter.RenderHint.TextAntialiasing)
    painter.setFont(icon_font(size))
    painter.setPen(color)
    painter.drawText(rect, Qt.AlignmentFlag.AlignCenter, glyph(icon))
    painter.restore()

