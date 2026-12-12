"""Botão de uma opção do controle segmentado."""

from typing import override

from PyQt6.QtCore import QEvent, QRectF, QSize, Qt, pyqtSignal
from PyQt6.QtGui import (
    QEnterEvent,
    QFocusEvent,
    QFontMetricsF,
    QKeyEvent,
    QPainter,
    QPaintEvent,
)
from PyQt6.QtWidgets import QAbstractButton, QSizePolicy

from mc_designsystem.tokens import TYPOGRAPHY, DSPalette

from ..palette import DSPaletteable


class _DSSegmentButton(DSPaletteable, QAbstractButton):
    hover_changed = pyqtSignal()

    def __init__(self, text: str, palette: DSPalette | None = None, parent=None):
        self._setup_palette(palette)
        self._font = TYPOGRAPHY.label.to_qfont()
        self._filled = False
        self._focus_hover = False
        super().__init__(parent)
        self.setText(text)
        self.setCheckable(True)
        self.setFocusPolicy(Qt.FocusPolicy.StrongFocus)
        self.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)

    def set_filled(self, filled: bool) -> None:
        if filled != self._filled:
            self._filled = filled
            self.update()
            self.hover_changed.emit()

    def set_focus_hover(self, focus_hover: bool) -> None:
        self._focus_hover = focus_hover
        self.hover_changed.emit()

    @property
    def shows_hover(self) -> bool:
        return (
            self.isEnabled()
            and not self._filled
            and (self.underMouse() or (self._focus_hover and self.hasFocus()))
        )

    @override
    def enterEvent(self, event: QEnterEvent) -> None:
        super().enterEvent(event)
        self.hover_changed.emit()

    @override
    def leaveEvent(self, event: QEvent) -> None:
        super().leaveEvent(event)
        self.hover_changed.emit()

    @override
    def focusInEvent(self, event: QFocusEvent) -> None:
        super().focusInEvent(event)
        self.hover_changed.emit()

    @override
    def focusOutEvent(self, event: QFocusEvent) -> None:
        super().focusOutEvent(event)
        self.hover_changed.emit()

    def _apply_palette(self) -> None:
        self.update()

    @override
    def sizeHint(self) -> QSize:
        return QSize(int(QFontMetricsF(self._font).horizontalAdvance(self.text())), 0)

    @override
    def minimumSizeHint(self) -> QSize:
        return QSize(0, 0)

    @override
    def keyPressEvent(self, event: QKeyEvent) -> None:
        if event.key() in (Qt.Key.Key_Return, Qt.Key.Key_Enter):
            self.click()
        else:
            super().keyPressEvent(event)

    @override
    def paintEvent(self, event: QPaintEvent) -> None:
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        painter.setRenderHint(QPainter.RenderHint.TextAntialiasing)
        if not self.isEnabled():
            color = self.palette.text_disabled
        elif self._filled:
            color = self.palette.on_fill
        else:
            color = self.palette.text_muted
        painter.setFont(self._font)
        painter.setPen(color)
        painter.drawText(QRectF(self.rect()), Qt.AlignmentFlag.AlignCenter, self.text())
