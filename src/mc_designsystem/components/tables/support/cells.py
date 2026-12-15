"""Células com badge e widget que vivem dentro da view da tabela."""

from collections.abc import Container

from PyQt6.QtCore import QSize, Qt
from PyQt6.QtWidgets import QHBoxLayout, QTableView, QWidget

from mc_designsystem.helpers import DSIdentifierPart, ds_apply_part_name, ds_part_name

from ...badges import DSBadge
from ..types import DSCellKind, DSTableBadge, DSTableColumn
from .metrics import (
    ALIGN_V,
    CELL_PADDING_H,
    CELL_PADDING_V,
    ROW_BORDER,
    as_badge,
    column_key,
    pad_left,
)
from .model import _DSTableModel


class _DSTableCells:
    """Dona dos badges e dos widgets de célula postos na view, indexados por (linha, posição)."""

    def __init__(
        self, view: QTableView, model: _DSTableModel, columns: list[DSTableColumn]
    ) -> None:
        self._view = view
        self._model = model
        self._columns = columns
        self.badges: dict[tuple[int, int], DSBadge] = {}
        self.widgets: dict[tuple[int, int], QWidget] = {}

    def reset(self) -> None:
        self.badges = {}
        self.widgets = {}

    def fill(self, rows: list[list], skip_columns: Container[int]) -> None:
        """Cria os badges e os widgets das linhas, exceto nas colunas com fábrica."""
        for r, row in enumerate(rows):
            for c, column in enumerate(self._columns):
                if column.kind is DSCellKind.WIDGET:
                    if c in skip_columns:
                        continue
                    widget = row[c] if c < len(row) else None
                    if widget is not None:
                        self.add_widget(r, c, widget)
                    continue
                badge = (
                    as_badge(row[c])
                    if column.kind is DSCellKind.BADGE and c < len(row)
                    else None
                )
                if badge is not None:
                    cell = self._badge_cell(badge, c, column)
                    self.badges[(r, c)] = cell.findChild(DSBadge)
                    self._view.setIndexWidget(self._model.index(r, c), cell)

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

    def name_badge_cells(self, identifier: str | None) -> None:
        for (row, position), badge in self.badges.items():
            badge.set_identifier(
                ds_part_name(
                    identifier,
                    DSIdentifierPart.CELL,
                    row,
                    column_key(self._columns[position], position),
                )
            )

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
            row,
            column_key(self._columns[position], position),
        )

    def _badge_cell(
        self, badge: DSTableBadge, column_index: int, column: DSTableColumn
    ) -> QWidget:
        cell = QWidget()
        layout = QHBoxLayout(cell)
        layout.setContentsMargins(pad_left(column_index), 0, CELL_PADDING_H, ROW_BORDER)
        layout.addWidget(
            DSBadge(badge.text, badge.status, badge.accent, badge.dot),
            0,
            column.align | ALIGN_V,
        )
        # O hover da linha depende do mouse chegar à view; o widget da célula o interceptaria.
        cell.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents, True)
        return cell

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
