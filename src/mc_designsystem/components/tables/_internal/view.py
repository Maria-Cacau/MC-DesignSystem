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

from ...containers._card_paint import ds_card_mask

from ..cell import DSCell, DSCellOption
from ..types import DSTableColumn
from .metrics import (
    CELL_PADDING_H,
    ROW_BORDER,
    header_height,
    pad_left,
    paint_column_title,
)
from .model import _DSTableModel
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
        self.palette = palette
        self._model = model
        self._columns = columns
        self._cells = cells

    def updateEditorGeometry(self, editor, option, index) -> None:  # noqa: ARG002, N802  # assinatura do Qt
        # O padrão encolhe o editor pela margem de texto do estilo (6px no Windows); o padding da
        # célula já está no layout do container, e o piso da coluna conta com a largura inteira.
        editor.setGeometry(option.rect)

    def paint(self, painter: QPainter, option, index: QModelIndex) -> None:
        rect = option.rect
        row, column = index.row(), index.column()
        lines = self._model.lines
        painter.save()
        if lines is None:
            last, zebra = row == self._model.rowCount() - 1, row % 2
        elif lines.is_item(row):
            last, zebra = lines.is_last(row), lines.order[row] % 2
        else:
            self._paint_section_header(painter, rect, row, column)
            painter.restore()
            return
        hovered = row == self.hover_row
        highlight = self._model.highlight_at(row, column)
        if lines is not None and last:
            self._clip_to_card(painter, rect, row)
            painter.fillRect(rect, self.palette.surface)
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
        if cell is not None and value is not None:
            cell.paint(
                painter,
                rect.adjusted(pad_left(column), 0, -CELL_PADDING_H, -ROW_BORDER),
                value,
                DSCellOption(self.palette, self._columns[column].align, hovered),
            )
        painter.restore()

    def _clip_to_card(self, painter: QPainter, rect: QRect, row: int) -> None:
        card = self._model.lines.card(self._view, self._model.lines.block[row])
        mask = ds_card_mask(card.size()).translated(card.topLeft())
        painter.setClipRegion(
            mask.intersected(QRegion(rect)), Qt.ClipOperation.IntersectClip
        )

    def _paint_section_header(
        self, painter: QPainter, rect: QRect, row: int, column: int
    ) -> None:
        """Pinta a parte do cabeçalho que cabe à coluna: ele ocupa a largura toda, recortado célula a célula."""
        lines = self._model.lines
        kind = lines.kinds[row]
        if kind is _DSLine.TITLES:
            paint_column_title(
                painter, rect, column, self._columns[column], self.palette
            )
            return
        block = lines.block[row]
        top = rect.top() + lines.lead(block)
        width = self._view.viewport().width()
        if kind is _DSLine.SECTION:
            box = QRect(0, top + CARD_BORDER, width, rect.bottom() - top - CARD_BORDER)
            visible = QRect(rect.left(), box.top(), rect.width(), box.height() + 1)
            self._clip_to_card(painter, visible, row)
            painter.fillRect(box, self.palette.surface_subtle)
            painter.fillRect(
                QRect(0, rect.bottom(), width, CARD_BORDER), self.palette.border_subtle
            )
        else:
            # A faixa é só o cartão, que a tabela já pintou; aqui entra o conteúdo, centrado com a borda.
            height = rect.bottom() + 1 - top + CARD_BORDER
            box = QRect(-CARD_BORDER, top, width + 2 * CARD_BORDER, height)
            painter.setClipRect(rect)
        self._model.section_cell.paint(
            painter,
            box,
            self._model.section_at(row),
            DSCellOption(self.palette, Qt.AlignmentFlag.AlignLeft),
        )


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
        self._sectioned = False
        self.setFrameShape(QFrame.Shape.NoFrame)
        self.viewport().setAutoFillBackground(False)
        self.viewport().setAttribute(Qt.WidgetAttribute.WA_OpaquePaintEvent, True)
        # Visível, o cabeçalho vertical mede até 200 linhas já no setModel.
        self.verticalHeader().hide()
        self.setModel(model)
        self.setHorizontalHeader(_DSHeader(columns, palette, self))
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
        self._sectioned = sectioned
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
        if not self._sectioned:
            painter = QPainter(self.viewport())
            painter.fillRect(event.rect(), self.palette.surface)
            painter.end()
        super().paintEvent(event)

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
