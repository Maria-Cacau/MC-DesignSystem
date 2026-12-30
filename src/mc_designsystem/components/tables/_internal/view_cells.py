"""Células feitas com uma view do consumidor: a que é desenhada em cada linha e a real, sob o mouse."""

from collections.abc import Callable
from typing import override

from PyQt6.QtCore import QModelIndex, QObject, QPoint, QRect, QSize
from PyQt6.QtGui import QPainter, QRegion
from PyQt6.QtWidgets import QWidget

from mc_designsystem.helpers import DSIdentifierPart, ds_apply_part_name

from ..types import DSTableColumn, DSViewCell
from .metrics import cell_content_rect, column_key
from .model import _DSTableModel
from .painted_cells import DSCell, DSCellOption, DSSectionCell
from .view import _DSRowDelegate, _DSTableView


class _DSViewPainter(DSCell):
    """Desenha a mesma view em cada linha visível, preenchida com o valor da linha."""

    def __init__(self, cell: DSViewCell) -> None:
        self.cell = cell
        self._view: QWidget | None = None

    @property
    def view(self) -> QWidget:
        """View que serve de molde; nunca aparece na tela."""
        if self._view is None:
            self._view = self.cell.view()
        return self._view

    @property
    @override
    def height(self) -> int:
        return self.view.sizeHint().height()

    @override
    def text(self, value) -> str:
        return super().text(value) if self.cell.text is None else self.cell.text(value)

    @override
    def size(self, value) -> QSize:
        self.cell.bind(self.view, value)
        return self.view.sizeHint()

    @override
    def paint(self, painter: QPainter, box: QRect, value, option: DSCellOption) -> None:
        view = self.view
        self.cell.bind(view, value)
        view.resize(box.size())
        painter.translate(box.topLeft())
        view.render(
            painter,
            QPoint(),
            QRegion(QRect(QPoint(), box.size())),
            QWidget.RenderFlag.DrawChildren,
        )


class _DSSectionViewPainter(_DSViewPainter):
    """Desenha a view do app no cabeçalho de cada seção."""

    def __init__(self, cell: DSViewCell) -> None:
        super().__init__(cell)
        # Medida uma vez: a tabela pergunta a altura de todas as seções, não só das visíveis.
        self._size = QSize(0, self.view.sizeHint().height())
        self._default = DSSectionCell()

    @override
    def text(self, value) -> str:
        return super().text(value) if self.cell.text else self._default.text(value)

    @override
    def size(self, value) -> QSize:  # assinatura da DSCell
        return self._size


class _DSLiveCell(QObject):
    """Põe a view real sobre a célula sob o mouse, para ela receber clique, hover e tooltip.

    Há uma view real por coluna, criada na primeira vez e levada de uma linha a outra.
    """

    def __init__(
        self,
        table: QWidget,
        view: _DSTableView,
        model: _DSTableModel,
        delegate: _DSRowDelegate,
        columns: list[DSTableColumn],
        identifier: Callable[[], str | None],
    ) -> None:
        super().__init__(table)
        self._view = view
        self._model = model
        self._delegate = delegate
        self._columns = columns
        self._identifier = identifier
        self._views: dict[int, QWidget] = {}
        view.entered.connect(self._land)
        view.left.connect(self._lift)
        view.scrolled.connect(self._lift)
        view.resized.connect(self._lift)
        view.horizontalHeader().sectionResized.connect(self._lift)
        model.modelReset.connect(self._lift)
        model.dataChanged.connect(self._refresh)

    def _land(self, index: QModelIndex) -> None:
        cell = (index.row(), index.column())
        if cell == self._delegate.live_cell:
            return
        self._lift()
        column = self._columns[index.column()]
        value = self._model.value(*cell)
        if column.cell is None or value is None:
            return
        view = self._views.get(index.column())
        if view is None:
            view = column.cell.view()
            view.setParent(self._view.viewport())
            self._views[index.column()] = view
        column.cell.bind(view, value)
        view.setGeometry(
            cell_content_rect(self._view.visualRect(index), index.column())
        )
        ds_apply_part_name(
            view,
            self._identifier(),
            DSIdentifierPart.CELL,
            index.row(),
            column_key(column, index.column()),
        )
        # A célula sob a view real não é pintada: as bordas suaves do texto dobrariam.
        self._delegate.live_cell = cell
        self._view.update(index)
        view.show()

    def _lift(self) -> None:
        cell = self._delegate.live_cell
        if cell is None:
            return
        self._delegate.live_cell = None
        self._views[cell[1]].hide()
        self._view.update(self._model.index(*cell))

    def _refresh(self, first: QModelIndex, last: QModelIndex) -> None:
        cell = self._delegate.live_cell
        if cell is None or not first.row() <= cell[0] <= last.row():
            return
        value = self._model.value(*cell)
        if value is None:
            self._lift()
        else:
            self._columns[cell[1]].cell.bind(self._views[cell[1]], value)
