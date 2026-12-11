from dataclasses import replace

from PyQt6.QtCore import QEvent, QPoint, QPointF, QRectF, QSize, Qt
from PyQt6.QtGui import QColor, QFontMetrics, QPainter, QPaintEvent, QPen
from PyQt6.QtWidgets import QCheckBox, QSizePolicy, QStyleOptionButton

from maria_cacau.design_system.v6.tokens import LAYOUT, TYPOGRAPHY, with_alpha

from .checkbox_style import DSCheckboxStyle

_BOX_SIZE      = 14
_BOX_RADIUS    = 3.5
_BOX_BORDER    = 1.0
_RING_WIDTH    = 2
_LABEL_GAP     = 6
_CHECK_PEN     = 1.6
_DISABLED_ALPHA = 0.6


class _DSCheckboxItem(QCheckBox):
    """Caixa de seleção com o visual do DS. Item interno do `DSCheckbox`."""

    def __init__(self, text: str = "", checked: bool = False, parent=None) -> None:
        super().__init__(text, parent)
        self._style = DSCheckboxStyle()
        self._label_clickable = True
        self.setChecked(checked)
        self.setFont(TYPOGRAPHY.caption.to_qfont())
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.setSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)

    # ── API pública ──────────────────────────────────────────────────────────

    @property
    def style(self) -> DSCheckboxStyle:
        return self._style

    def set_style(self, style: DSCheckboxStyle) -> None:
        self._style = style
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
        return self._box_rect().adjusted(-_RING_WIDTH, -_RING_WIDTH, _RING_WIDTH, _RING_WIDTH).contains(QPointF(pos))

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
        painter.setBrush(self._style.focus_ring)
        outer = box.adjusted(-_RING_WIDTH, -_RING_WIDTH, _RING_WIDTH, _RING_WIDTH)
        painter.drawRoundedRect(outer, _BOX_RADIUS + _RING_WIDTH, _BOX_RADIUS + _RING_WIDTH)

    def _paint_box(self, painter: QPainter, box: QRectF, hovered: bool) -> None:
        if self.isChecked():
            fill, border = self._style.checked_background, self._style.checked_background
        else:
            fill = self._style.box_background
            border = self._style.box_border_hover if hovered else self._style.box_border
        half = _BOX_BORDER / 2
        painter.setPen(QPen(border, _BOX_BORDER))
        painter.setBrush(fill)
        painter.drawRoundedRect(box.adjusted(half, half, -half, -half), _BOX_RADIUS, _BOX_RADIUS)

    # TODO: substituir pelo ícone da fonte de ícones do DS quando ela estiver disponível.
    # TODO: substituir pelo ícone da fonte de ícones do DS quando ela estiver disponível.
    def _paint_mark(self, painter: QPainter, box: QRectF) -> None:
        pen = QPen(self._style.check_mark, _CHECK_PEN)
        pen.setCapStyle(Qt.PenCapStyle.RoundCap)
        pen.setJoinStyle(Qt.PenJoinStyle.RoundJoin)
        painter.setPen(pen)
        painter.setBrush(Qt.BrushStyle.NoBrush)
        x, y = box.left(), box.top()
        painter.drawPolyline([
            QPointF(x + 3.8, y + 7.3),
            QPointF(x + 6.1, y + 9.6),
            QPointF(x + 10.3, y + 4.8),
        ])

    def _paint_label(self, painter: QPainter, box: QRectF) -> None:
        color = self._style.label if self.isEnabled() else self._style.label_disabled
        painter.setPen(color)
        painter.setFont(self.font())
        text_rect = QRectF(box.right() + _LABEL_GAP, 0, self.width() - box.right() - _LABEL_GAP, self.height())
        painter.drawText(text_rect, Qt.AlignmentFlag.AlignVCenter | Qt.AlignmentFlag.AlignLeft, self.text())
