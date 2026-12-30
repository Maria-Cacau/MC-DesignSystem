"""View, cabeçalho e delegate de linha da tabela."""

from typing import override

from PyQt6.QtCore import QAbstractItemModel, QModelIndex, QRect, Qt, pyqtSignal
from PyQt6.QtGui import QPainter, QPaintEvent, QRegion, QResizeEvent
from PyQt6.QtWidgets import (
    QFrame,
    QHeaderView,
    QSizePolicy,
    QStyledItemDelegate,
    QTableView,
)

from mc_designsystem.components.scroll.scroll_bar import (
    DSScrollBar,
    ds_scrollbar_style,
)
from mc_designsystem.tokens import DSPalette

from ...containers._internal.card_paint import ds_card_mask
from ..types import DSTableColumn
from .metrics import (
    ROW_BORDER,
    cell_content_rect,
    header_height,
    paint_column_title,
)
from .model import _DSTableModel
from .painted_cells import DSCell, DSCellOption
from .sections import CARD_BORDER, _DSLine


class _DSRowDelegate(QStyledItemDelegate):
    """Pinta o fundo da linha (destaque, hover ou zebra), o separador e chama a célula da coluna."""

    def __init__(
        self,
        view: QTableView,
        model: _DSTableModel,
        columns: list[DSTableColumn],
        cells: list[DSCell | None],
        palette: DSPalette,
    ) -> None:
        super().__init__(view)
        self._view = view
        self.hover_row = -1
        self.live_cell: tuple[int, int] | None = None
        self.palette = palette
        self._model = model
        self._columns = columns
        self._cells = cells

    def updateEditorGeometry(self, editor, option, index) -> None:  # noqa: ARG002, N802  # assinatura do Qt
        # O padrão encolhe o editor pela margem de texto do estilo (6px no Windows); o padding da
        # célula já está no layout do container, e o piso da coluna conta com a largura inteira.
        editor.setGeometry(option.rect)

    def paint(self, painter: QPainter, option, index: QModelIndex) -> None:
        row, column = index.row(), index.column()
        painter.save()
        if self._model.is_item(row):
            self._paint_item(painter, option.rect, row, column)
        elif self._model.is_titles(row):
            if self._model.lines.is_last(row):
                self._clip_to_card(painter, option.rect, row)
            paint_column_title(
                painter, option.rect, column, self._columns[column], self.palette
            )
        painter.restore()

    def _paint_item(
        self, painter: QPainter, rect: QRect, row: int, column: int
    ) -> None:
        lines = self._model.lines
        hovered = row == self.hover_row
        if lines is None:
            last, zebra = row == self._model.rowCount() - 1, row % 2
        else:
            last, zebra = lines.is_last(row), lines.order[row] % 2
            if last:
                self._clip_to_card(painter, rect, row)
                painter.fillRect(rect, self.palette.surface)
        highlight = self._model.highlight_at(row, column)
        if highlight is not None:
            painter.fillRect(rect, highlight.background)
        elif hovered:
            painter.fillRect(rect, self.palette.surface_hover)
        elif zebra:
            painter.fillRect(rect, self.palette.canvas)
        if not last:
            painter.fillRect(
                QRect(rect.left(), rect.bottom(), rect.width(), ROW_BORDER),
                self.palette.border_subtle,
            )
        cell = self._cells[column]
        value = self._model.value(row, column)
        covered = (row, column) == self.live_cell
        if cell is not None and value is not None and not covered:
            cell.paint(
                painter,
                cell_content_rect(rect, column),
                value,
                DSCellOption(self.palette, self._columns[column].align, hovered),
            )

    def _clip_to_card(self, painter: QPainter, rect: QRect, row: int) -> None:
        card = self._model.lines.card(self._view, self._model.lines.block[row])
        mask = ds_card_mask(card.size()).translated(card.topLeft())
        painter.setClipRegion(
            mask.intersected(QRegion(rect)), Qt.ClipOperation.IntersectClip
        )

    def paint_section_headers(self, painter: QPainter, exposed: QRect) -> None:
        """Pinta os cabeçalhos de seção e de faixa que cruzam `exposed`, na largura toda da view."""
        lines, view = self._model.lines, self._view
        option = DSCellOption(self.palette, Qt.AlignmentFlag.AlignLeft)
        width = view.viewport().width()
        for block, kind, card in lines.cards(view, exposed.top(), exposed.bottom()):
            row = lines.first[block]
            bottom = view.rowViewportPosition(row) + view.rowHeight(row)
            if kind is _DSLine.SECTION:
                self._fill_titles(painter, row + 1)
            painter.save()
            if kind is _DSLine.SECTION:
                top = card.top() + CARD_BORDER
                box = QRect(0, top, width, bottom - CARD_BORDER - top)
                self._clip_to_card(painter, QRect(0, top, width, bottom - top), row)
                painter.fillRect(box, self.palette.surface_subtle)
                painter.fillRect(
                    QRect(0, bottom - CARD_BORDER, width, CARD_BORDER),
                    self.palette.border_subtle,
                )
            else:
                # O fundo da faixa é o cartão, que a tabela já pintou.
                box = card
                painter.setClipRect(card)
            self._model.section_cell.paint(
                painter, box, self._model.sections[block], option
            )
            painter.restore()

    def _fill_titles(self, painter: QPainter, row: int) -> None:
        """Completa o fundo dos títulos à direita da última coluna, como no cabeçalho da tabela comum."""
        view = self._view
        left = view.horizontalHeader().length()
        rest = view.viewport().width() - left
        if rest <= 0 or row >= self._model.rowCount() or not self._model.is_titles(row):
            return
        box = QRect(left, view.rowViewportPosition(row), rest, view.rowHeight(row))
        painter.save()
        self._clip_to_card(painter, box, row)
        painter.fillRect(box, self.palette.surface_subtle)
        painter.restore()


class _DSHeader(QHeaderView):
    def __init__(
        self, columns: list[DSTableColumn], palette: DSPalette, parent=None
    ) -> None:
        super().__init__(Qt.Orientation.Horizontal, parent)
        self.palette = palette
        self._columns = columns
        self.setSectionsClickable(False)
        self.setHighlightSections(False)
        self.setStretchLastSection(False)
        self.setSectionResizeMode(QHeaderView.ResizeMode.Fixed)
        self.setFixedHeight(header_height())
        self.viewport().setAutoFillBackground(False)

    def apply_palette(self, palette: DSPalette) -> None:
        self.palette = palette
        self.viewport().update()

    @override
    def paintEvent(self, event: QPaintEvent) -> None:
        super().paintEvent(event)
        # A área à direita da última coluna (quando um max_width deixa sobra) não passa por paintSection.
        viewport = self.viewport()
        rest = viewport.width() - self.length()
        if rest > 0:
            QPainter(viewport).fillRect(
                QRect(self.length(), 0, rest, viewport.height()),
                self.palette.surface_subtle,
            )

    def paintSection(self, painter: QPainter, rect: QRect, logical_index: int) -> None:
        painter.save()
        paint_column_title(
            painter, rect, logical_index, self._columns[logical_index], self.palette
        )
        painter.restore()


class _DSTableView(QTableView):
    """`QTableView` nativa, que pinta o próprio fundo no lugar de uma folha de estilo."""

    resized = pyqtSignal()
    left = pyqtSignal()
    scrolled = pyqtSignal()

    def __init__(
        self,
        model: QAbstractItemModel,
        columns: list[DSTableColumn],
        palette: DSPalette,
        row_height: int,
    ) -> None:
        super().__init__()
        self.palette = palette
        self.sectioned = False
        self.setFrameShape(QFrame.Shape.NoFrame)
        self.viewport().setAutoFillBackground(False)
        self.viewport().setAttribute(Qt.WidgetAttribute.WA_OpaquePaintEvent, True)
        # Visível, o cabeçalho vertical mede até 200 linhas já no setModel.
        self.verticalHeader().hide()
        self.setModel(model)
        self.setHorizontalHeader(_DSHeader(columns, palette, self))
        self.verticalHeader().setMinimumSectionSize(1)
        self.verticalHeader().setDefaultSectionSize(row_height)
        self.verticalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Fixed)
        self.setShowGrid(False)
        self.setSelectionMode(QTableView.SelectionMode.NoSelection)
        self.setEditTriggers(QTableView.EditTrigger.NoEditTriggers)
        self.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.setVerticalScrollMode(QTableView.ScrollMode.ScrollPerPixel)
        self.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        self.setMouseTracking(True)

    def apply_palette(self, palette: DSPalette) -> None:
        self.palette = palette
        self.horizontalHeader().apply_palette(palette)
        self.viewport().update()
        if isinstance(self.verticalScrollBar(), DSScrollBar):
            self._style_scroll_bar()

    def set_sectioned(self, sectioned: bool) -> None:
        """Com seções, a view fica transparente: o cartão de cada uma é pintado pela tabela, atrás."""
        self.sectioned = sectioned
        self.viewport().setAttribute(
            Qt.WidgetAttribute.WA_OpaquePaintEvent, not sectioned
        )
        self.viewport().update()

    def enable_scroll(self, enabled: bool) -> None:
        """Liga a rolagem vertical; a barra do DS só é criada na primeira vez."""
        if not enabled:
            self.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
            return
        if not isinstance(self.verticalScrollBar(), DSScrollBar):
            self.setVerticalScrollBar(DSScrollBar(Qt.Orientation.Vertical))
            self._style_scroll_bar()
        self.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAsNeeded)

    def _style_scroll_bar(self) -> None:
        self.verticalScrollBar().setStyleSheet(ds_scrollbar_style(self.palette))

    def update_row(self, row: int) -> None:
        """Redesenha só a linha."""
        self.viewport().update(
            0,
            self.rowViewportPosition(row),
            self.viewport().width(),
            self.rowHeight(row),
        )

    @override
    def paintEvent(self, event: QPaintEvent) -> None:
        if not self.sectioned:
            painter = QPainter(self.viewport())
            painter.fillRect(event.rect(), self.palette.surface)
            painter.end()
        super().paintEvent(event)
        if self.sectioned:
            painter = QPainter(self.viewport())
            try:
                painter.setClipRegion(event.region())
                self.itemDelegate().paint_section_headers(painter, event.rect())
            finally:
                # Se a célula do app falhar, o traceback segura o painter, e o Qt derruba o processo.
                painter.end()

    @override
    def scrollContentsBy(self, dx: int, dy: int) -> None:
        super().scrollContentsBy(dx, dy)
        self.scrolled.emit()

    def resizeEvent(self, event: QResizeEvent) -> None:
        super().resizeEvent(event)
        self.resized.emit()

    def leaveEvent(self, event) -> None:
        super().leaveEvent(event)
        self.left.emit()
