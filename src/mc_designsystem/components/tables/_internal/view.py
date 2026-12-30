"""View, cabeçalho e delegate de linha da tabela."""

from typing import override

from PyQt6.QtCore import QAbstractItemModel, QModelIndex, QRect, Qt, pyqtSignal
from PyQt6.QtGui import QFontMetrics, QPainter, QPaintEvent, QResizeEvent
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

from ..types import DSTableColumn
from .metrics import (
    CELL_PADDING_H,
    HEADER_BORDER,
    HEADER_STYLE,
    ROW_BORDER,
    cell_content_rect,
    header_font,
    header_height,
    pad_left,
    text_color,
)
from .model import _DSTableModel
from .painted_cells import DSCell, DSCellOption


class _DSRowDelegate(QStyledItemDelegate):
    """Pinta o fundo da linha (destaque, hover ou zebra), o separador e chama a célula da coluna."""

    def __init__(
        self,
        model: _DSTableModel,
        columns: list[DSTableColumn],
        cells: list[DSCell | None],
        palette: DSPalette,
    ) -> None:
        super().__init__()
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
        rect = option.rect
        row, column = index.row(), index.column()
        hovered = row == self.hover_row
        painter.save()
        highlight = self._model.highlight_at(row, column)
        if highlight is not None:
            painter.fillRect(rect, highlight.background)
        elif hovered:
            painter.fillRect(rect, self.palette.surface_hover)
        elif row % 2:
            painter.fillRect(rect, self.palette.canvas)
        if row < self._model.rowCount() - 1:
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
        painter.restore()


class _DSHeader(QHeaderView):
    def __init__(self, palette: DSPalette, parent=None) -> None:
        super().__init__(Qt.Orientation.Horizontal, parent)
        self.palette = palette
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
        painter.fillRect(rect, self.palette.surface_subtle)
        painter.fillRect(
            QRect(
                rect.left(),
                rect.bottom() - HEADER_BORDER + 1,
                rect.width(),
                HEADER_BORDER,
            ),
            self.palette.border,
        )
        model = self.model()
        title = model.headerData(
            logical_index, Qt.Orientation.Horizontal, Qt.ItemDataRole.DisplayRole
        )
        align = model.headerData(
            logical_index, Qt.Orientation.Horizontal, Qt.ItemDataRole.TextAlignmentRole
        )
        text_rect = rect.adjusted(
            pad_left(logical_index), 0, -CELL_PADDING_H, -HEADER_BORDER
        )
        font = header_font()
        painter.setFont(font)
        painter.setPen(text_color(self.palette, HEADER_STYLE))
        painter.drawText(
            text_rect,
            align,
            QFontMetrics(font).elidedText(
                title, Qt.TextElideMode.ElideRight, text_rect.width()
            ),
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
        delegate: QStyledItemDelegate,
        palette: DSPalette,
        row_height: int,
    ) -> None:
        super().__init__()
        self.palette = palette
        self.setFrameShape(QFrame.Shape.NoFrame)
        self.viewport().setAutoFillBackground(False)
        self.viewport().setAttribute(Qt.WidgetAttribute.WA_OpaquePaintEvent, True)
        # Visível, o cabeçalho vertical mede até 200 linhas já no setModel.
        self.verticalHeader().hide()
        self.setModel(model)
        self.setHorizontalHeader(_DSHeader(palette, self))
        self.setItemDelegate(delegate)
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
