from PyQt6.QtCore import QPointF, Qt
from PyQt6.QtGui import QColor, QPainter, QPen
from PyQt6.QtWidgets import QWidget

from maria_cacau.design_system.v6.tokens import with_alpha

DROP_DOWN_W = 20
_ARROW_HALF_W   = 4
_ARROW_HALF_H   = 2.5
_ARROW_PEN      = 1.4
_ARROW_DISABLED_ALPHA = 0.6


# TODO: substituir pelo ícone da fonte de ícones do DS quando ela estiver disponível.
def paint_chevron(widget: QWidget, color: QColor) -> None:
    x = widget.width() - DROP_DOWN_W / 2
    y = widget.height() / 2
    color = color if widget.isEnabled() else with_alpha(color, _ARROW_DISABLED_ALPHA)
    pen = QPen(color, _ARROW_PEN)
    pen.setCapStyle(Qt.PenCapStyle.RoundCap)
    pen.setJoinStyle(Qt.PenJoinStyle.RoundJoin)
    painter = QPainter(widget)
    painter.setRenderHint(QPainter.RenderHint.Antialiasing)
    painter.setPen(pen)
    painter.drawPolyline([
        QPointF(x - _ARROW_HALF_W, y - _ARROW_HALF_H),
        QPointF(x, y + _ARROW_HALF_H),
        QPointF(x + _ARROW_HALF_W, y - _ARROW_HALF_H),
    ])
