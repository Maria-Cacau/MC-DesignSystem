from dataclasses import replace

from PyQt6.QtCore import QEvent, QPoint, QPointF, QRectF, QSize, Qt
from PyQt6.QtGui import QColor, QFontMetrics, QPainter, QPaintEvent, QPen
from PyQt6.QtWidgets import QCheckBox, QSizePolicy, QStyleOptionButton

from mc_designsystem.tokens import LAYOUT, TYPOGRAPHY, DSIcon, DSPalette, with_alpha

from ..icons._icon_paint import paint_icon
from ..palette import DSPaletteable

_BOX_SIZE = 14
_BOX_RADIUS = 3.5
_BOX_BORDER = 1.0
_RING_WIDTH = 2
_LABEL_GAP = 6
_CHECK_SIZE = 14
_DISABLED_ALPHA = 0.6


class _DSCheckboxItem(DSPaletteable, QCheckBox):
    """Caixa de seleção com o visual do DS. Item interno do `DSCheckbox`."""

    def __init__(
        self,
        text: str = "",
        checked: bool = False,
        palette: DSPalette | None = None,
        parent=None,
    ) -> None:
        super().__init__(text, parent)
        self._setup_palette(palette)
        self._label_clickable = True
        self.setChecked(checked)
        self.setFont(TYPOGRAPHY.caption.to_qfont())
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.setSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)

    # ── API pública ──────────────────────────────────────────────────────────

    def _apply_palette(self) -> None:
        self.update()

    def set_label_clickable(self, clickable: bool) -> None:
        self._label_clickable = clickable

    # ── Geometria ────────────────────────────────────────────────────────────

    def sizeHint(self) -> QSize:
        side = _BOX_SIZE + 2 * _RING_WIDTH
        text = self.text()
        if not text:
            return QSize(side, side)
        metrics = QFontMetrics(self.font())
        width = side + _LABEL_GAP + metrics.horizontalAdvance(text)
        return QSize(width, max(side, metrics.height()))

    def minimumSizeHint(self) -> QSize:
        return self.sizeHint()

    def hitButton(self, pos: QPoint) -> bool:
        if self._label_clickable:
            return self.rect().contains(pos)
        return (
            self._box_rect()
            .adjusted(-_RING_WIDTH, -_RING_WIDTH, _RING_WIDTH, _RING_WIDTH)
            .contains(QPointF(pos))
        )

    def _box_rect(self) -> QRectF:
        top = (self.height() - _BOX_SIZE) / 2
        return QRectF(_RING_WIDTH, top, _BOX_SIZE, _BOX_SIZE)

    # ── Pintura ──────────────────────────────────────────────────────────────

    def enterEvent(self, event: QEvent) -> None:
        super().enterEvent(event)
        self.update()

    def leaveEvent(self, event: QEvent) -> None:
        super().leaveEvent(event)
        self.update()

    def paintEvent(self, event: QPaintEvent) -> None:
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        painter.setRenderHint(QPainter.RenderHint.TextAntialiasing)
        enabled = self.isEnabled()
        if not enabled:
            painter.setOpacity(_DISABLED_ALPHA)
        box = self._box_rect()
        if self.hasFocus() and enabled:
            self._paint_ring(painter, box)
        self._paint_box(painter, box, hovered=self.underMouse() and enabled)
        if self.isChecked():
            self._paint_mark(painter, box)
        self._paint_label(painter, box)

    def _paint_ring(self, painter: QPainter, box: QRectF) -> None:
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(self.palette.focus_ring)
        outer = box.adjusted(-_RING_WIDTH, -_RING_WIDTH, _RING_WIDTH, _RING_WIDTH)
        painter.drawRoundedRect(
            outer, _BOX_RADIUS + _RING_WIDTH, _BOX_RADIUS + _RING_WIDTH
        )

    def _paint_box(self, painter: QPainter, box: QRectF, hovered: bool) -> None:
        if self.isChecked():
            fill, border = self.palette.fill, self.palette.fill
        else:
            fill = self.palette.surface
            border = self.palette.border_strong if hovered else self.palette.border
        half = _BOX_BORDER / 2
        painter.setPen(QPen(border, _BOX_BORDER))
        painter.setBrush(fill)
        painter.drawRoundedRect(
            box.adjusted(half, half, -half, -half), _BOX_RADIUS, _BOX_RADIUS
        )

    def _paint_mark(self, painter: QPainter, box: QRectF) -> None:
        paint_icon(painter, box, DSIcon.CHECK, _CHECK_SIZE, self.palette.on_fill)

    def _paint_label(self, painter: QPainter, box: QRectF) -> None:
        color = (
            self.palette.text_muted if self.isEnabled() else self.palette.text_disabled
        )
        painter.setPen(color)
        painter.setFont(self.font())
        text_rect = QRectF(
            box.right() + _LABEL_GAP,
            0,
            self.width() - box.right() - _LABEL_GAP,
            self.height(),
        )
        painter.drawText(
            text_rect,
            Qt.AlignmentFlag.AlignVCenter | Qt.AlignmentFlag.AlignLeft,
            self.text(),
        )
