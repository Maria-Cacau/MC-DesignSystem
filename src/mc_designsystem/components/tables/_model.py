"""Modelo de dados da tabela."""

from PyQt6.QtCore import QAbstractTableModel, QModelIndex, Qt

from mc_designsystem.tokens import DSPalette, DSStatusType

from ._metrics import ALIGN_V, HEADER_STYLE, cell_text, column_style, text_color
from .types import DSCellKind, DSTableColumn, DSTableRow


class _DSTableModel(QAbstractTableModel):
    def __init__(self, columns: list[DSTableColumn], palette: DSPalette) -> None:
        super().__init__()
        self._columns = columns
        self.palette = palette
        self._rows: list[list] = []
        self._highlights: list[DSStatusType | None] = []

    @property
    def rows(self) -> list[list]:
        return self._rows

    def set_rows(self, rows: list) -> None:
        self.beginResetModel()
        self._rows = [
            list(row.values if isinstance(row, DSTableRow) else row) for row in rows
        ]
        self._highlights = [
            row.highlight if isinstance(row, DSTableRow) else None for row in rows
        ]
        self.endResetModel()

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
        column = self._columns[index.column()]
        value = (
            self._rows[index.row()][index.column()]
            if index.column() < len(self._rows[index.row()])
            else None
        )
        match role:
            case Qt.ItemDataRole.DisplayRole:
                # Badge e widget são widgets de célula: o texto não pode ser pintado também pelo delegate.
                return (
                    ""
                    if column.kind in (DSCellKind.BADGE, DSCellKind.WIDGET)
                    else cell_text(value)
                )
            case Qt.ItemDataRole.TextAlignmentRole:
                return int(column.align | ALIGN_V)
            case Qt.ItemDataRole.FontRole:
                return column_style(column).text_style.token.to_qfont()
            case Qt.ItemDataRole.ForegroundRole:
                return text_color(self.palette, column_style(column).text_style)
            case Qt.ItemDataRole.BackgroundRole:
                status = self.highlight_at(index.row(), index.column())
                return None if status is None else status.background
        return None
