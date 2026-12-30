"""Completer, lista e delegate da busca do `DSSelectInput`."""

import re
from collections.abc import Callable
from typing import override

from PyQt6.QtCore import QModelIndex, QPointF, QRect, QRectF, QSize, Qt
from PyQt6.QtGui import QFont, QFontMetrics, QFontMetricsF, QPainter, QResizeEvent
from PyQt6.QtWidgets import (
    QWIDGETSIZE_MAX,
    QAbstractItemView,
    QCompleter,
    QLabel,
    QListView,
    QStyle,
    QStyledItemDelegate,
    QStyleOptionViewItem,
)

from mc_designsystem.tokens import TYPOGRAPHY, DSIconSize, DSPalette, qss_color

from ...icons._icon_paint import paint_icon
from ...images import DSImage

CODE_ROLE = Qt.ItemDataRole.UserRole + 1
SEARCH_ROLE = Qt.ItemDataRole.UserRole + 2
EMPTY_ROLE = Qt.ItemDataRole.UserRole + 3
ROW_ROLE = Qt.ItemDataRole.UserRole + 4
TRAILING_ROLE = Qt.ItemDataRole.UserRole + 5
CTA_ROLE = Qt.ItemDataRole.UserRole + 6
IMAGE_ROLE = Qt.ItemDataRole.UserRole + 7

_PADDING_V = 7
_PADDING_H = 10
_GAP = 8
# Folga que o QCompleter soma à altura das linhas.
_LIST_SLACK = 3


class _DSCompleter(QCompleter):
    def __init__(self, model, typed: Callable[[], str], parent=None) -> None:
        super().__init__(model, parent)
        self._typed = typed

    @override
    def pathFromIndex(self, index: QModelIndex) -> str:
        # Linhas que não são opção mantêm o que está no campo. O prefixo não serve: é vazio ao
        # navegar sem digitar.
        if index.data(ROW_ROLE) is None:
            return self._typed()
        return index.data(Qt.ItemDataRole.DisplayRole) or ""


class _DSSearchPopup(QListView):
    def __init__(self) -> None:
        super().__init__()
        # Mesma configuração da lista que o QCompleter cria sozinho.
        self.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.setSelectionMode(QAbstractItemView.SelectionMode.SingleSelection)
        self._footer = QLabel(self)
        self._footer.setFont(TYPOGRAPHY.caption.to_qfont())
        self._footer.setTextFormat(Qt.TextFormat.PlainText)
        self._footer.setWordWrap(True)
        self._footer.setIndent(0)
        self._footer.hide()
        self._footer_height = 0
        self.default_row: int | None = None

    def enter_index(self) -> QModelIndex:
        """Linha que o Enter aciona: a destacada ou, sem nenhuma, a de `default_row`."""
        current = self.currentIndex()
        if current.isValid() or self.default_row is None:
            return current
        return self.model().index(self.default_row, 0)

    @override
    def currentChanged(self, current: QModelIndex, previous: QModelIndex) -> None:
        super().currentChanged(current, previous)
        if self.default_row is not None:
            # O destaque também entra ou sai da linha padrão, que o Qt não sabe repintar.
            self.viewport().update()

    def set_palette(self, palette: DSPalette) -> None:
        self._footer.setStyleSheet(
            f"background: {qss_color(palette.surface)}; color: {qss_color(palette.text_muted)}; "
            f"border-top: 1px solid {qss_color(palette.border_subtle)}; "
            f"padding: {_PADDING_V}px {_PADDING_H}px;"
        )

    def set_footer(
        self,
        text: str | None,
        width: int,
        list_height: int,
        row_height: int,
        available_height: int,
    ) -> None:
        height = 0
        if text is not None:
            self._footer.setText(text)
            self._footer.ensurePolished()
            height = self._footer.heightForWidth(width - 2 * self.frameWidth())
        self._footer.setVisible(text is not None)
        if height != self._footer_height:
            self._footer_height = height
            self.setViewportMargins(0, 0, 0, height)
            self.verticalScrollBar().setStyleSheet(
                f"QScrollBar:vertical {{ margin-bottom: {height}px; }}"
                if height
                else ""
            )
        # O QCompleter só conta as linhas; altura fixa faz o setGeometry dele incluir o rodapé.
        if height:
            rows = list_height + _LIST_SLACK if list_height else 2 * self.frameWidth()
            # Falta de espaço na tela encolhe as linhas, que rolam, e nunca o rodapé.
            rows = min(rows, max(available_height - height, row_height + _LIST_SLACK))
            self.setFixedHeight(rows + height)
            self._place_footer()
        else:
            self.setMinimumHeight(0)
            self.setMaximumHeight(QWIDGETSIZE_MAX)

    @override
    def resizeEvent(self, event: QResizeEvent) -> None:
        super().resizeEvent(event)
        self._place_footer()

    def _place_footer(self) -> None:
        frame = self.frameWidth()
        self._footer.setGeometry(
            frame,
            self.height() - frame - self._footer_height,
            self.width() - 2 * frame,
            self._footer_height,
        )


class _DSSearchDelegate(QStyledItemDelegate):
    def __init__(self, palette: DSPalette, completer: QCompleter) -> None:
        self._popup: _DSSearchPopup = completer.popup()
        super().__init__(self._popup)
        self._palette = palette
        self._completer = completer
        self._code_font = TYPOGRAPHY.mono_muted.to_qfont()
        self._name_font = TYPOGRAPHY.caption.to_qfont()
        self._match_font = QFont(self._name_font)
        self._match_font.setWeight(QFont.Weight.Bold)

    def set_palette(self, palette: DSPalette) -> None:
        self._palette = palette

    @property
    def row_height(self) -> int:
        return QFontMetrics(self._name_font).height() + 2 * _PADDING_V + 1

    @override
    def sizeHint(self, option: QStyleOptionViewItem, index: QModelIndex) -> QSize:
        # Mensagem vazia é a linha que só mantém a lista aberta para o rodapé.
        height = 0 if index.data(EMPTY_ROLE) == "" else self.row_height
        return QSize(option.rect.width(), height)

    @override
    def paint(
        self, painter: QPainter, option: QStyleOptionViewItem, index: QModelIndex
    ) -> None:
        rect = option.rect
        message = index.data(EMPTY_ROLE)
        cta = index.data(CTA_ROLE) is not None
        hovered = (message is None or cta) and (
            option.state
            & (QStyle.StateFlag.State_MouseOver | QStyle.StateFlag.State_Selected)
            or (cta and index == self._popup.enter_index())
        )
        painter.save()
        painter.fillRect(
            rect, self._palette.surface_subtle if hovered else self._palette.surface
        )
        if index.row() < index.model().rowCount() - 1:
            painter.setPen(self._palette.border_subtle)
            painter.drawLine(rect.bottomLeft(), rect.bottomRight())

        inner = rect.adjusted(_PADDING_H, 0, -_PADDING_H, -1)
        if cta:
            self._paint_cta(painter, inner, message, index.data(IMAGE_ROLE))
        elif message is not None:
            painter.setFont(self._name_font)
            painter.setPen(self._palette.text_subtle)
            painter.drawText(inner, Qt.AlignmentFlag.AlignCenter, message)
        else:
            enabled = bool(option.state & QStyle.StateFlag.State_Enabled)
            self._paint_option(painter, inner, index, enabled)
        painter.restore()

    def _paint_cta(
        self, painter: QPainter, inner: QRect, label: str, image: DSImage | None
    ) -> None:
        x = inner.left()
        if image is not None:
            size = DSIconSize.MD
            self._paint_image(
                painter,
                image,
                QRectF(x, inner.top() + (inner.height() - size) / 2, size, size),
            )
            x += size + _GAP
        painter.setFont(self._name_font)
        painter.setPen(self._palette.text)
        width = inner.x() + inner.width() - x
        painter.drawText(
            QRect(x, inner.top(), width, inner.height()),
            Qt.AlignmentFlag.AlignVCenter,
            QFontMetrics(self._name_font).elidedText(
                label, Qt.TextElideMode.ElideRight, width
            ),
        )

    def _paint_image(self, painter: QPainter, image: DSImage, rect: QRectF) -> None:
        if image.is_icon:
            color = image.icon_color or self._palette.text_muted
            paint_icon(painter, rect, image.icon_glyph, DSIconSize.MD, color)
            return
        pixmap = image.pixmap
        if pixmap is not None:
            half = pixmap.deviceIndependentSize() / 2
            painter.drawPixmap(
                rect.center() - QPointF(half.width(), half.height()), pixmap
            )

    def _paint_option(
        self, painter: QPainter, inner: QRect, index: QModelIndex, enabled: bool
    ) -> None:
        name = index.data(Qt.ItemDataRole.DisplayRole)
        code = index.data(CODE_ROLE)
        trailing = index.data(TRAILING_ROLE)
        match = self._find_match(name)
        area = QRect(inner)
        if code:
            area.setLeft(self._paint_code(painter, inner, code) + _GAP)
        if trailing:
            left = self._paint_trailing(painter, inner, trailing, enabled)
            area.setWidth(left - _GAP - area.left())
            name, match = self._fit_name(name, match, area.width())
        else:
            area.setWidth(area.width() - 1)
        painter.setPen(self._palette.text if enabled else self._palette.text_subtle)
        self._paint_name(painter, area, name, match)

    def _paint_code(self, painter: QPainter, inner: QRect, code: str) -> int:
        """Pinta o código no começo da linha e devolve onde ele termina."""
        width = QFontMetrics(self._code_font).horizontalAdvance(code)
        painter.setFont(self._code_font)
        painter.setPen(self._palette.text_subtle)
        painter.drawText(
            QRect(inner.left(), inner.top(), width, inner.height()),
            Qt.AlignmentFlag.AlignVCenter,
            code,
        )
        return inner.left() + width

    def _paint_trailing(
        self, painter: QPainter, inner: QRect, text: str, enabled: bool
    ) -> int:
        """Pinta o texto do fim da linha, em até metade dela, e devolve onde ele começa."""
        metrics = QFontMetrics(self._name_font)
        text = metrics.elidedText(text, Qt.TextElideMode.ElideRight, inner.width() // 2)
        width = metrics.horizontalAdvance(text)
        left = inner.left() + inner.width() - width
        painter.setFont(self._name_font)
        painter.setPen(
            self._palette.text_muted if enabled else self._palette.text_subtle
        )
        painter.drawText(
            QRect(left, inner.top(), width, inner.height()),
            Qt.AlignmentFlag.AlignVCenter,
            text,
        )
        return left

    def _find_match(self, name: str) -> tuple[int, int]:
        """Início e fim do trecho que casa com a busca; iguais quando nada casa."""
        needle = self._completer.completionPrefix()
        # Busca no próprio nome: `lower()` pode mudar o tamanho do texto e deslocar o trecho.
        found = re.search(re.escape(needle), name, re.IGNORECASE)
        return found.span() if found else (0, 0)

    def _fit_name(
        self, name: str, match: tuple[int, int], width: int
    ) -> tuple[str, tuple[int, int]]:
        """Corta o nome na largura e ajusta o trecho em negrito ao que sobrou."""
        start, end = match
        bold = name[start:end]
        metrics = QFontMetrics(self._name_font)
        # O trecho em negrito é mais largo: desconta a diferença antes de cortar o nome.
        extra = QFontMetrics(self._match_font).horizontalAdvance(
            bold
        ) - metrics.horizontalAdvance(bold)
        elided = metrics.elidedText(name, Qt.TextElideMode.ElideRight, width - extra)
        if elided == name:
            return name, match
        visible = len(elided) - 1
        return elided, (min(start, visible), min(end, visible))

    def _paint_name(
        self, painter: QPainter, area: QRect, name: str, match: tuple[int, int]
    ) -> None:
        start, end = match
        left = float(area.left())
        right = area.left() + area.width()
        for text, font in (
            (name[:start], self._name_font),
            (name[start:end], self._match_font),
            (name[end:], self._name_font),
        ):
            if not text:
                continue
            painter.setFont(font)
            painter.drawText(
                QRectF(left, area.top(), right - left, area.height()),
                Qt.AlignmentFlag.AlignVCenter,
                text,
            )
            left += QFontMetricsF(font).horizontalAdvance(text)
