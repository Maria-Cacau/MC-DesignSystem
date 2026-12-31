"""Widgets postos nas células da tabela."""

from collections.abc import Container

from PyQt6.QtCore import QSize
from PyQt6.QtWidgets import QHBoxLayout, QTableView, QWidget

from mc_designsystem.helpers import DSIdentifierPart, ds_apply_part_name

from ..types import DSCellKind, DSTableColumn
from .metrics import (
    ALIGN_V,
    CELL_PADDING_H,
    CELL_PADDING_V,
    ROW_BORDER,
    column_key,
    pad_left,
)
from .model import _DSTableModel


class _DSTableCells:
    """Dona dos widgets de célula postos na view, indexados por (linha, posição)."""

    def __init__(
        self, view: QTableView, model: _DSTableModel, columns: list[DSTableColumn]
    ) -> None:
        self._view = view
        self._model = model
        self._columns = columns
        self.widgets: dict[tuple[int, int], QWidget] = {}

    def reset(self) -> None:
        self.widgets = {}

    def release(self) -> None:
        """Solta os widgets das células, para uma troca de linhas não os destruir."""
        for widget in self.widgets.values():
            widget.setParent(None)

    def fill(self, skip_columns: Container[int]) -> None:
        """Põe os widgets das linhas, exceto nas colunas com fábrica."""
        for position, column in enumerate(self._columns):
            if column.kind is not DSCellKind.WIDGET or position in skip_columns:
                continue
            for r in self._model.items:
                widget = self._model.value(r, position)
                if widget is not None:
                    self.add_widget(r, position, widget)

    def update_row(self, row: int, skip_columns: Container[int]) -> None:
        """Troca os widgets da linha pelos dos novos valores; o que não mudou fica como está."""
        for position, column in enumerate(self._columns):
            if column.kind is not DSCellKind.WIDGET or position in skip_columns:
                continue
            widget = self._model.value(row, position)
            current = self.widgets.get((row, position))
            if widget is current:
                continue
            if current is not None:
                self.discard_widget(row, position)
            if widget is not None:
                self.add_widget(row, position, widget)

    def add_widget(self, row: int, position: int, widget: QWidget) -> None:
        cell = self._widget_cell(widget, position, self._columns[position])
        self.widgets[(row, position)] = widget
        self._view.setIndexWidget(self._model.index(row, position), cell)

    def discard_widget(self, row: int, position: int) -> None:
        del self.widgets[(row, position)]
        index = self._model.index(row, position)
        self._view.setIndexWidget(index, None)

    def drop_column(self, position: int) -> None:
        for r in range(self._model.rowCount()):
            if (r, position) in self.widgets:
                self.discard_widget(r, position)

    def widget_hint(self, row: int, position: int) -> QSize | None:
        widget = self.widgets.get((row, position))
        return None if widget is None else widget.sizeHint()

    def name_widget_cells(self, identifier: str | None) -> None:
        for (row, position), widget in self.widgets.items():
            self.name_widget_cell(identifier, row, position, widget)

    def name_widget_cell(
        self, identifier: str | None, row: int, position: int, widget: QWidget
    ) -> None:
        ds_apply_part_name(
            widget.parentWidget(),
            identifier,
            DSIdentifierPart.CELL,
            self._model.item_position(row),
            column_key(self._columns[position], position),
        )

    def _widget_cell(
        self, widget: QWidget, column_index: int, column: DSTableColumn
    ) -> QWidget:
        cell = QWidget()
        layout = QHBoxLayout(cell)
        layout.setContentsMargins(
            pad_left(column_index),
            CELL_PADDING_V,
            CELL_PADDING_H,
            CELL_PADDING_V + ROW_BORDER,
        )
        layout.addWidget(widget, 0, column.align | ALIGN_V)
        return cell
