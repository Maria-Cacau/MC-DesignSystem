"""Completer e delegate da lista de busca do `DSSelectInput`."""

from PyQt6.QtCore import QModelIndex, QRect, QSize, Qt
from PyQt6.QtGui import QFontMetrics, QPainter
from PyQt6.QtWidgets import (
    QCompleter,
    QStyle,
    QStyledItemDelegate,
    QStyleOptionViewItem,
)

from mc_designsystem.tokens import TYPOGRAPHY, DSPalette

CODE_ROLE = Qt.ItemDataRole.UserRole + 1
SEARCH_ROLE = Qt.ItemDataRole.UserRole + 2
EMPTY_ROLE = Qt.ItemDataRole.UserRole + 3
ROW_ROLE = Qt.ItemDataRole.UserRole + 4

_PADDING_V = 7
_PADDING_H = 10
_GAP = 8


class _DSCompleter(QCompleter):
    def pathFromIndex(self, index: QModelIndex) -> str:
        return index.data(Qt.ItemDataRole.DisplayRole) or ""


class _DSSearchDelegate(QStyledItemDelegate):
    def __init__(self, palette: DSPalette, parent=None) -> None:
        super().__init__(parent)
        self._palette = palette
        self._code_font = TYPOGRAPHY.mono_muted.to_qfont()
        self._name_font = TYPOGRAPHY.caption.to_qfont()

    def set_palette(self, palette: DSPalette) -> None:
        self._palette = palette

    def sizeHint(self, option: QStyleOptionViewItem, index: QModelIndex) -> QSize:  # noqa: ARG002  # assinatura do Qt
        height = QFontMetrics(self._name_font).height() + 2 * _PADDING_V + 1
        return QSize(option.rect.width(), height)

    def paint(
        self, painter: QPainter, option: QStyleOptionViewItem, index: QModelIndex
    ) -> None:
        rect = option.rect
        message = index.data(EMPTY_ROLE)
        empty = bool(message)
        hovered = option.state & (
            QStyle.StateFlag.State_MouseOver | QStyle.StateFlag.State_Selected
        )
        painter.save()
        painter.fillRect(
            rect,
            self._palette.surface_subtle
            if hovered and not empty
            else self._palette.surface,
        )
        if index.row() < index.model().rowCount() - 1:
            painter.setPen(self._palette.border_subtle)
            painter.drawLine(rect.bottomLeft(), rect.bottomRight())

        inner = rect.adjusted(_PADDING_H, 0, -_PADDING_H, -1)
        if empty:
            painter.setFont(self._name_font)
            painter.setPen(self._palette.text_subtle)
            painter.drawText(inner, Qt.AlignmentFlag.AlignCenter, message)
            painter.restore()
            return

        enabled = bool(option.state & QStyle.StateFlag.State_Enabled)
        code = index.data(CODE_ROLE)
        x = inner.left()
        if code:
            painter.setFont(self._code_font)
            painter.setPen(self._palette.text_subtle)
            width = QFontMetrics(self._code_font).horizontalAdvance(code)
            painter.drawText(
                QRect(x, inner.top(), width, inner.height()),
                Qt.AlignmentFlag.AlignVCenter,
                code,
            )
            x += width + _GAP
        painter.setFont(self._name_font)
        painter.setPen(self._palette.text if enabled else self._palette.text_subtle)
        painter.drawText(
            QRect(x, inner.top(), inner.right() - x, inner.height()),
            Qt.AlignmentFlag.AlignVCenter,
            index.data(Qt.ItemDataRole.DisplayRole),
        )
        painter.restore()
