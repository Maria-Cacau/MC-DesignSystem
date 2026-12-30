"""Cabeçalho clicável do `DSCollapsibleCard`."""

from typing import TYPE_CHECKING, override

from PyQt6.QtCore import QPointF, QRectF, QSize, Qt
from PyQt6.QtGui import (
    QColor,
    QFocusEvent,
    QFontMetrics,
    QKeyEvent,
    QMouseEvent,
    QPainter,
    QPaintEvent,
    QPen,
)
from PyQt6.QtWidgets import QAbstractButton, QSizePolicy

from mc_designsystem.tokens import LAYOUT, DSIcon, DSLabelStyle, DSStatusType

from ...icons._icon_paint import paint_icon
from ...images.image import DSImage

if TYPE_CHECKING:
    from ..collapsible_card import DSCollapsibleCard

_HEADER_HEIGHT = 40
_ICON_SIZE = 16
PADDING_H = LAYOUT.space20
_CHEVRON_GAP = LAYOUT.space4
_TITLE_GAP = LAYOUT.space8
_RING_WIDTH = 2
_REQUIRED_MARK = " *"
_TITLE_STYLE = DSLabelStyle.overline.text_style
_KEYBOARD_FOCUS = (
    Qt.FocusReason.TabFocusReason,
    Qt.FocusReason.BacktabFocusReason,
    Qt.FocusReason.ShortcutFocusReason,
)
# A janela perder e recuperar o foco não muda como a pessoa chegou ao cabeçalho.
_FOCUS_RESTORED = (
    Qt.FocusReason.ActiveWindowFocusReason,
    Qt.FocusReason.PopupFocusReason,
)


class _DSCollapsibleHeader(QAbstractButton):
    """Cabeçalho clicável do card, desenhado a partir do estado dele."""

    def __init__(self, card: "DSCollapsibleCard") -> None:
        super().__init__()
        self._card = card
        self._keyboard_focus = False
        self._image: DSImage | None = None
        self._font = _TITLE_STYLE.to_qfont()
        self.setFixedHeight(_HEADER_HEIGHT)
        self.setFocusPolicy(Qt.FocusPolicy.StrongFocus)
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.setSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Fixed)

    def set_image(self, image: DSImage | None) -> None:
        # Reduzida uma vez só: `sized` devolve uma imagem nova, que recarregaria a cada pintura.
        self._image = (
            image.sized(_ICON_SIZE, _ICON_SIZE)
            if image is not None and not image.is_icon
            else image
        )

    def _title_left(self) -> int:
        left = PADDING_H + _ICON_SIZE
        if self._image is not None:
            left += _CHEVRON_GAP + _ICON_SIZE
        return left + _TITLE_GAP

    def _mark_width(self, metrics: QFontMetrics) -> int:
        return metrics.horizontalAdvance(_REQUIRED_MARK) if self._card.required else 0

    @override
    def sizeHint(self) -> QSize:
        metrics = QFontMetrics(self._font, self)
        width = (
            self._title_left()
            + metrics.horizontalAdvance(self._card.title.upper())
            + self._mark_width(metrics)
            + PADDING_H
        )
        return QSize(width, _HEADER_HEIGHT)

    @override
    def minimumSizeHint(self) -> QSize:
        return QSize(self._title_left() + PADDING_H, _HEADER_HEIGHT)

    @override
    def paintEvent(self, event: QPaintEvent) -> None:
        card = self._card
        color = (
            card.palette.color(_TITLE_STYLE.role)
            if self.isEnabled()
            else card.palette.text_disabled
        )
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        painter.setRenderHint(QPainter.RenderHint.TextAntialiasing)
        top = (self.height() - _ICON_SIZE) // 2
        paint_icon(
            painter,
            QRectF(PADDING_H, top, _ICON_SIZE, _ICON_SIZE),
            DSIcon.CHEVRON_DOWN if card.expanded else DSIcon.CHEVRON_RIGHT,
            _ICON_SIZE,
            color,
        )
        if self._image is not None:
            self._paint_image(painter, self._image, top, color)

        self._paint_title(painter, color)
        if self.hasFocus() and self._keyboard_focus:
            self._paint_focus_ring(painter)

    def _paint_title(self, painter: QPainter, color: QColor) -> None:
        card = self._card
        painter.setFont(self._font)
        metrics = QFontMetrics(self._font, self)
        left = self._title_left()
        available = max(self.width() - left - self._mark_width(metrics) - PADDING_H, 0)
        title = card.title.upper()
        if metrics.horizontalAdvance(title) > available:
            title = metrics.elidedText(title, Qt.TextElideMode.ElideRight, available)
        alignment = Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter
        painter.setPen(color)
        painter.drawText(QRectF(left, 0, available, self.height()), alignment, title)
        if card.required:
            left += metrics.horizontalAdvance(title)
            painter.setPen(DSStatusType.ERROR.color if self.isEnabled() else color)
            painter.drawText(
                QRectF(left, 0, self._mark_width(metrics), self.height()),
                alignment,
                _REQUIRED_MARK,
            )

    def _paint_focus_ring(self, painter: QPainter) -> None:
        painter.setPen(QPen(self._card.palette.border_focus, _RING_WIDTH))
        painter.setBrush(Qt.BrushStyle.NoBrush)
        painter.drawRoundedRect(
            QRectF(self.rect()).adjusted(
                _RING_WIDTH, _RING_WIDTH, -_RING_WIDTH, -_RING_WIDTH
            ),
            LAYOUT.radius6,
            LAYOUT.radius6,
        )

    def _paint_image(
        self, painter: QPainter, image: DSImage, top: int, color: QColor
    ) -> None:
        rect = QRectF(
            PADDING_H + _ICON_SIZE + _CHEVRON_GAP, top, _ICON_SIZE, _ICON_SIZE
        )
        if image.is_icon:
            # A cor só vale para o ícone que não trouxe a dele.
            paint_icon(
                painter, rect, image.icon_glyph, _ICON_SIZE, image.icon_color or color
            )
            return
        pixmap = image.pixmap
        if pixmap is not None:
            half = pixmap.deviceIndependentSize() / 2
            painter.drawPixmap(
                rect.center() - QPointF(half.width(), half.height()), pixmap
            )

    @override
    def focusInEvent(self, event: QFocusEvent) -> None:
        if event.reason() not in _FOCUS_RESTORED:
            self._keyboard_focus = event.reason() in _KEYBOARD_FOCUS
        super().focusInEvent(event)

    @override
    def mousePressEvent(self, event: QMouseEvent) -> None:
        self._keyboard_focus = False
        self.update()
        super().mousePressEvent(event)

    @override
    def keyPressEvent(self, event: QKeyEvent) -> None:
        self._keyboard_focus = True
        self.update()
        if event.key() in (Qt.Key.Key_Return, Qt.Key.Key_Enter):
            # Segurar a tecla alternaria o card sem parar.
            if not event.isAutoRepeat():
                self.click()
        else:
            super().keyPressEvent(event)
