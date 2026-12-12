"""Botão de uma opção do controle segmentado."""

from typing import override

from PyQt6.QtCore import QRectF, QSize, Qt, pyqtSignal
from PyQt6.QtGui import (
    QColor,
    QFocusEvent,
    QFontMetricsF,
    QKeyEvent,
    QPainter,
    QPaintEvent,
)
from PyQt6.QtWidgets import QAbstractButton, QSizePolicy

from mc_designsystem.tokens import TYPOGRAPHY, DSPalette

from ..buttons.base import DSButtonBase
from ..buttons.states import DSButtonVisualState


class _DSSegmentButton(DSButtonBase, QAbstractButton):
    hover_changed = pyqtSignal()

    def __init__(self, text: str, palette: DSPalette | None = None, parent=None):
        self._init_button_base(TYPOGRAPHY.label, palette)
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
            and (self.is_hovered or (self._focus_hover and self.hasFocus()))
        )

    @override
    def _on_hover_changed(self) -> None:
        self.hover_changed.emit()

    @override
    def _is_visually_checked(self) -> bool:
        return self._filled

    @override
    def _content_color(self, state: DSButtonVisualState) -> QColor:
        match state:
            case DSButtonVisualState.DISABLED:
                return self.palette.text_disabled
            case DSButtonVisualState.CHECKED:
                return self.palette.on_fill
            case _:
                return self.palette.text_muted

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
        return QSize(
            int(QFontMetricsF(self._content_font).horizontalAdvance(self.text())), 0
        )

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
        self._paint_content(painter, QRectF(self.rect()))
