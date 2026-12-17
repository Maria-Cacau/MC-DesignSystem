"""Desenho de caixas de cantos arredondados."""

from PyQt6.QtCore import QRect, QRectF, Qt
from PyQt6.QtGui import QColor, QPainter, QPainterPath, QPen


def ds_paint_box(
    painter: QPainter,
    rect: QRect,
    background: QColor,
    border: QColor | None,
    radius: int,
) -> None:
    """Desenha em `rect` uma caixa arredondada e, se houver `border`, uma borda de 1px."""
    # Como no `border-radius`, o raio não passa da metade do lado menor.
    radius = min(radius, rect.width() // 2, rect.height() // 2)
    width = 0 if border is None else 1
    line = QRectF(rect).adjusted(width / 2, width / 2, -width / 2, -width / 2)
    shape = QPainterPath()
    shape.addRoundedRect(line, radius - width / 2, radius - width / 2)
    painter.save()
    painter.setRenderHint(QPainter.RenderHint.Antialiasing)
    painter.fillPath(shape, background)
    if border is not None:
        _paint_border(painter, QRectF(rect), line, border, radius)
    painter.restore()


def _paint_border(
    painter: QPainter, box: QRectF, line: QRectF, color: QColor, radius: int
) -> None:
    # Um traço só no contorno muda a suavização dos cantos. Esta é a ordem do Qt para
    # `border-radius`: cada lado, seguido da metade dos dois cantos que ele toca.
    side = 2 * radius - 1
    left, top = line.left(), line.top()
    right, bottom = line.right() - side, line.bottom() - side
    straight = box.adjusted(radius, radius, -radius, -radius)
    edges = (
        (
            QRectF(straight.left(), box.bottom() - 1, straight.width(), 1),
            ((left, bottom, 270, -45), (right, bottom, 270, 45)),
        ),
        (
            QRectF(box.right() - 1, straight.top(), 1, straight.height()),
            ((right, top, 45, -45), (right, bottom, 315, 45)),
        ),
        (
            QRectF(box.left(), straight.top(), 1, straight.height()),
            ((left, top, 135, 45), (left, bottom, 180, 45)),
        ),
        (
            QRectF(straight.left(), box.top(), straight.width(), 1),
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
