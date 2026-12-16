"""Desenho do cartão: fundo, borda e cantos arredondados."""

from functools import lru_cache

from PyQt6.QtCore import QRect, QRectF, QSize, Qt
from PyQt6.QtGui import QColor, QPainter, QPainterPath, QPen, QRegion

from mc_designsystem.tokens import LAYOUT

_RADIUS = LAYOUT.radius8


def ds_paint_card(
    painter: QPainter, rect: QRect, background: QColor, border: QColor | None
) -> None:
    """Desenha em `rect` um cartão com o raio do DS e, se houver `border`, uma borda de 1px."""
    width = 0 if border is None else 1
    line = QRectF(rect).adjusted(width / 2, width / 2, -width / 2, -width / 2)
    shape = QPainterPath()
    shape.addRoundedRect(line, _RADIUS - width / 2, _RADIUS - width / 2)
    painter.save()
    painter.setRenderHint(QPainter.RenderHint.Antialiasing)
    painter.fillPath(shape, background)
    if border is not None:
        _paint_border(painter, QRectF(rect), line, border)
    painter.restore()


def _paint_border(painter: QPainter, card: QRectF, line: QRectF, color: QColor) -> None:
    # Um traço só no contorno muda a suavização dos cantos. Esta é a ordem do Qt para
    # `border-radius`: cada lado, seguido da metade dos dois cantos que ele toca.
    side = 2 * _RADIUS - 1
    left, top = line.left(), line.top()
    right, bottom = line.right() - side, line.bottom() - side
    straight = card.adjusted(_RADIUS, _RADIUS, -_RADIUS, -_RADIUS)
    edges = (
        (
            QRectF(straight.left(), card.bottom() - 1, straight.width(), 1),
            ((left, bottom, 270, -45), (right, bottom, 270, 45)),
        ),
        (
            QRectF(card.right() - 1, straight.top(), 1, straight.height()),
            ((right, top, 45, -45), (right, bottom, 315, 45)),
        ),
        (
            QRectF(card.left(), straight.top(), 1, straight.height()),
            ((left, top, 135, 45), (left, bottom, 180, 45)),
        ),
        (
            QRectF(straight.left(), card.top(), straight.width(), 1),
            ((left, top, 135, -45), (right, top, 45, 45)),
        ),
    )
    pen = QPen(color, 1)
    pen.setCapStyle(Qt.PenCapStyle.SquareCap)
    painter.setPen(pen)
    for edge, corners in edges:
        painter.fillRect(edge, color)
        for x, y, start, span in corners:
            painter.drawArc(QRectF(x, y, side, side), start * 16, span * 16)


@lru_cache(maxsize=256)
def _mask(width: int, height: int) -> QRegion:
    path = QPainterPath()
    path.addRoundedRect(QRectF(0, 0, width, height), _RADIUS, _RADIUS)
    return QRegion(path.toFillPolygon().toPolygon())


def ds_card_mask(size: QSize) -> QRegion:
    """Região do cartão de tamanho `size`, para recortar o conteúdo pelos cantos."""
    return _mask(size.width(), size.height())
