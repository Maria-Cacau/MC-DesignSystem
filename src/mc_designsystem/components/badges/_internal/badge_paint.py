"""Desenho e medida do badge em pílula."""

from functools import lru_cache

from PyQt6.QtCore import QPointF, QRect, QRectF, QSize, Qt
from PyQt6.QtGui import QColor, QFontMetrics, QFontMetricsF, QPainter

from mc_designsystem.tokens import LAYOUT, DSPalette, DSStatusType

from ..._internal.box_paint import ds_paint_box
from ..types import DSBadgeSize

_GAP = LAYOUT.space4
_BORDER = 1
_UNBOUNDED = 2000


@lru_cache(maxsize=64)
def _palette(status: DSStatusType | None, accent: str | None) -> DSPalette:
    if status is not None:
        return status.palette
    return DSPalette() if accent is None else DSPalette.from_accent(QColor(accent))


def ds_badge_palette(status: DSStatusType | None, accent: QColor | None) -> DSPalette:
    """Paleta do badge: a do `status`, a derivada do `accent` ou a padrão."""
    name = None if accent is None else accent.name(QColor.NameFormat.HexArgb)
    return _palette(status, name)


@lru_cache(maxsize=1024)
def _ds_text_size(text: str, size: DSBadgeSize) -> tuple[int, int]:
    label = QFontMetrics(size.font.to_qfont()).boundingRect(
        0, 0, _UNBOUNDED, _UNBOUNDED, int(Qt.AlignmentFlag.AlignLeft), text
    )
    return label.width(), label.height()


def ds_badge_size(text: str, dot: bool, size: DSBadgeSize, border: bool) -> QSize:
    """Tamanho do badge com o `text`; a borda soma 1px de cada lado."""
    width, height = _ds_text_size(text, size)
    edge = 2 * _BORDER if border else 0
    lead = size.dot_size + _GAP if dot else 0
    return QSize(
        2 * size.padding_h + lead + width + edge,
        2 * size.padding_v + height + edge,
    )


def ds_paint_badge(
    painter: QPainter,
    rect: QRect,
    text: str,
    background: QColor,
    foreground: QColor,
    border: QColor | None,
    dot: bool,
    size: DSBadgeSize,
    radius: int = LAYOUT.radiusPill,
) -> None:
    """Desenha o badge em `rect`; num espaço mais estreito que `ds_badge_size`, o texto é cortado.

    O raio dos cantos é `radius`, limitado à metade da altura.
    """
    natural = ds_badge_size(text, dot, size, border is not None)
    radius = min(radius, min(rect.height(), natural.height()) // 2)
    inset = size.padding_h + (0 if border is None else _BORDER)
    font = size.font.to_qfont()
    painter.save()
    ds_paint_box(painter, rect, background, border, radius)
    if rect.width() < natural.width():
        painter.setClipRect(
            rect.adjusted(inset, 0, -inset, 0), Qt.ClipOperation.IntersectClip
        )
    painter.setRenderHint(QPainter.RenderHint.Antialiasing)
    dot_left = text_left = rect.left() + inset
    if dot:
        text_left += size.dot_size + _GAP
    if painter.layoutDirection() == Qt.LayoutDirection.RightToLeft:
        mirror = rect.left() + rect.right() + 1
        dot_left = mirror - dot_left - size.dot_size
        text_left = mirror - text_left - _ds_text_size(text, size)[0]
    if dot:
        top = rect.top() + (rect.height() - size.dot_size) / 2
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(foreground)
        painter.drawEllipse(QRectF(dot_left, top, size.dot_size, size.dot_size))
    # Centrado pela altura das maiúsculas: pela altura da linha, o texto parece baixo na pílula.
    baseline = rect.top() + (rect.height() + QFontMetricsF(font).capHeight()) / 2
    painter.setFont(font)
    painter.setPen(foreground)
    painter.drawText(QPointF(text_left, baseline), text)
    painter.restore()
