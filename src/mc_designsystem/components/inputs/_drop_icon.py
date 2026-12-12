"""Desenho do ícone de abrir lista nos campos com seta."""

from PyQt6.QtCore import QRectF
from PyQt6.QtGui import QColor, QPainter
from PyQt6.QtWidgets import QWidget

from mc_designsystem.tokens import DSIcon, DSIconSize, with_alpha

from ..icons._icon_paint import paint_icon

DROP_DOWN_W = 20
_DISABLED_ALPHA = 0.6


def paint_drop_icon(widget: QWidget, icon: DSIcon, color: QColor) -> None:
    color = color if widget.isEnabled() else with_alpha(color, _DISABLED_ALPHA)
    rect = QRectF(widget.width() - DROP_DOWN_W, 0, DROP_DOWN_W, widget.height())
    painter = QPainter(widget)
    paint_icon(painter, rect, icon, DSIconSize.MD, color)
    painter.end()
