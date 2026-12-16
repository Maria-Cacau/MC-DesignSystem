"""Desenho do cartão: fundo, borda e cantos arredondados."""

from functools import lru_cache

from PyQt6.QtCore import QRect, QRectF, QSize
from PyQt6.QtGui import QColor, QPainter, QPainterPath, QRegion

from mc_designsystem.tokens import LAYOUT

from ..._internal.box_paint import ds_paint_box

_RADIUS = LAYOUT.radius8


def ds_paint_card(
    painter: QPainter, rect: QRect, background: QColor, border: QColor | None
) -> None:
    """Desenha em `rect` um cartão com o raio do DS e, se houver `border`, uma borda de 1px."""
    ds_paint_box(painter, rect, background, border, _RADIUS)


@lru_cache(maxsize=256)
def _mask(width: int, height: int) -> QRegion:
    path = QPainterPath()
    path.addRoundedRect(QRectF(0, 0, width, height), _RADIUS, _RADIUS)
    return QRegion(path.toFillPolygon().toPolygon())


def ds_card_mask(size: QSize) -> QRegion:
    """Região do cartão de tamanho `size`, para recortar o conteúdo pelos cantos."""
    return _mask(size.width(), size.height())
