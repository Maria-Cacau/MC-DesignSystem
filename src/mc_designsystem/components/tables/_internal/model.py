"""Modelo de dados da tabela."""

from collections.abc import Hashable

from PyQt6.QtCore import QAbstractTableModel, QModelIndex, Qt

from mc_designsystem.tokens import DSStatusType

from ..cell import DSCell
from ..types import DSTableColumn, DSTableRow
from .metrics import ALIGN_V, HEADER_STYLE


class _DSTableModel(QAbstractTableModel):
    def __init__(
        self, columns: list[DSTableColumn], cells: list[DSCell | None]
    ) -> None:
        super().__init__()
        self._columns = columns
        self._cells = cells
        self._rows: list[list] = []
        self._positions: dict[Hashable, int] = {}
        self._highlights: list[DSStatusType | None] = []

    @property
    def rows(self) -> list[list]:
        return self._rows

    def value(self, row: int, column: int):
        """Valor da célula; uma linha com menos valores que colunas devolve `None`."""
        values = self._rows[row]
        return values[column] if column < len(values) else None

    def set_rows(self, rows: list) -> None:
        keys = [row.key if isinstance(row, DSTableRow) else None for row in rows]
        positions = {
            position if key is None else key: position
            for position, key in enumerate(keys)
        }
        if len(positions) != len(rows):
            raise ValueError("Duplicate row keys")
        self.beginResetModel()
        self._positions = positions
        self._rows = [
            list(row.values if isinstance(row, DSTableRow) else row) for row in rows
        ]
        self._highlights = [
            row.highlight if isinstance(row, DSTableRow) else None for row in rows
        ]
        self.endResetModel()

    def position_of(self, key: Hashable) -> int:
        """Posição da linha de chave `key`."""
        if key not in self._positions:
            raise ValueError(f"Unknown row: {key!r}")
        return self._positions[key]

    def update_row(self, position: int, row: tuple | list | DSTableRow) -> None:
        """Troca os valores da linha; só um `DSTableRow` troca também o destaque."""
        if isinstance(row, DSTableRow):
            self._highlights[position] = row.highlight
            row = row.values
        self._rows[position] = list(row)
        self.dataChanged.emit(
            self.index(position, 0), self.index(position, self.columnCount() - 1)
        )

    def set_row_highlight(self, row: int, status: DSStatusType | None) -> None:
        self._highlights[row] = status
        self.dataChanged.emit(
            self.index(row, 0),
            self.index(row, self.columnCount() - 1),
            [Qt.ItemDataRole.BackgroundRole],
        )

    def highlight_at(self, row: int, column: int) -> DSStatusType | None:
        # Linha vence a coluna na interseção.
        return self._highlights[row] or self._columns[column].highlight

    def rowCount(self, parent=QModelIndex()) -> int:  # noqa: B008
        return 0 if parent.isValid() else len(self._rows)

    def columnCount(self, parent=QModelIndex()) -> int:  # noqa: B008
        return 0 if parent.isValid() else len(self._columns)

    def headerData(
        self,
        section: int,
        orientation,  # noqa: ARG002  # assinatura do Qt
        role: int = Qt.ItemDataRole.DisplayRole,
    ):
        column = self._columns[section]
        if role == Qt.ItemDataRole.DisplayRole:
            return column.title.upper() if HEADER_STYLE.uppercase else column.title
        if role == Qt.ItemDataRole.TextAlignmentRole:
            return int(column.align | ALIGN_V)
        return None

    def data(self, index: QModelIndex, role: int = Qt.ItemDataRole.DisplayRole):
        # A pintura não passa por aqui: o texto serve ao leitor de tela e à automação.
        if role != Qt.ItemDataRole.DisplayRole:
            return None
        cell = self._cells[index.column()]
        return (
            "" if cell is None else cell.text(self.value(index.row(), index.column()))
        )
