from PyQt6.QtCore import QRectF, Qt
from PyQt6.QtGui import QColor, QFont, QFontDatabase, QPainter, QPixmap

from maria_cacau.design_system.v6.tokens import DSFontFamily, DSIcon

ICON_FONT_FAMILY = DSFontFamily.ICON.value.name
_PLACEHOLDER_GLYPH = "⊠"
_PIXMAP_SCALE = 2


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


def icon_pixmap(icon: DSIcon, size: int, color: QColor, dy: float = 0.0) -> QPixmap:
    pixmap = QPixmap(int(size) * _PIXMAP_SCALE, int(size) * _PIXMAP_SCALE)
    pixmap.setDevicePixelRatio(_PIXMAP_SCALE)
    pixmap.fill(Qt.GlobalColor.transparent)
    painter = QPainter(pixmap)
    paint_icon(painter, QRectF(0, dy, size, size), icon, size, color)
    painter.end()
    return pixmap
