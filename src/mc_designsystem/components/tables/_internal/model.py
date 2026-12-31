"""Modelo de dados da tabela."""

from collections.abc import Hashable, Sequence

from PyQt6.QtCore import QAbstractTableModel, QModelIndex, Qt

from mc_designsystem.tokens import DSStatusType

from ..types import DSTableBand, DSTableColumn, DSTableRow, DSTableSection
from .metrics import ALIGN_V, HEADER_STYLE
from .painted_cells import DSCell, DSSectionCell
from .sections import _DSLine, _DSSectionLines


class _DSTableModel(QAbstractTableModel):
    def __init__(
        self, columns: list[DSTableColumn], cells: list[DSCell | None]
    ) -> None:
        super().__init__()
        self._columns = columns
        self._cells = cells
        self._rows: list[list] = []
        self._keys: list[Hashable | None] = []
        self._positions: dict[Hashable, int] = {}
        self._highlights: list[DSStatusType | None] = []
        self._sections: tuple[DSTableSection | DSTableBand, ...] = ()
        self.section_cell: DSCell = DSSectionCell()
        self.lines: _DSSectionLines | None = None

    @property
    def sections(self) -> tuple[DSTableSection | DSTableBand, ...]:
        return self._sections

    @property
    def items(self) -> Sequence[int]:
        """Linhas da view que mostram dados; as outras são cabeçalhos de seção."""
        return range(len(self._rows)) if self.lines is None else self.lines.items

    def is_item(self, row: int) -> bool:
        return self.lines is None or self.lines.is_item(row)

    def is_titles(self, row: int) -> bool:
        """Se a linha repete os títulos das colunas dentro de uma seção."""
        return self.lines is not None and self.lines.kinds[row] is _DSLine.TITLES

    def item_position(self, row: int) -> int:
        """Posição da linha entre as de dados."""
        return row if self.lines is None else self.lines.position_of(row)

    @property
    def rows(self) -> list[list]:
        """Valores das linhas de dados."""
        return [self._rows[row] for row in self.items]

    def value(self, row: int, column: int):
        """Valor da célula; devolve `None` num cabeçalho e onde a linha tem menos valores que colunas."""
        values = self._rows[row]
        return values[column] if column < len(values) else None

    def values(self, row: int) -> list:
        """Valores da linha; vazio num cabeçalho."""
        return self._rows[row]

    def section_at(self, row: int) -> DSTableSection | DSTableBand:
        """Seção ou faixa a que a linha pertence."""
        return self._sections[self.lines.block[row]]

    def set_rows(self, rows: list) -> None:
        """Troca o conteúdo por linhas, sem seções."""
        self._reset(rows, (), None)

    def set_sections(
        self, sections: Sequence[DSTableSection | DSTableBand], titles: bool
    ) -> None:
        """Troca o conteúdo por seções; com `titles`, cada uma repete os títulos das colunas."""
        rows = [row for section in sections for row in getattr(section, "rows", ())]
        self._reset(rows, tuple(sections), _DSSectionLines(sections, titles))

    def set_titles(self, titles: bool) -> None:
        """Liga ou desliga os títulos das colunas nas seções, com os valores e destaques atuais."""
        rows = [
            DSTableRow(self._rows[row], self._highlights[row], key)
            for row, key in zip(self.items, self._keys, strict=True)
        ]
        self._reset(rows, self._sections, _DSSectionLines(self._sections, titles))

    def _reset(
        self,
        rows: Sequence,
        sections: tuple[DSTableSection | DSTableBand, ...],
        lines: _DSSectionLines | None,
    ) -> None:
        values = [
            list(row.values if isinstance(row, DSTableRow) else row) for row in rows
        ]
        keys = [row.key if isinstance(row, DSTableRow) else None for row in rows]
        positions = {key: i for i, key in enumerate(keys) if key is not None}
        if len(positions) != len(keys) - keys.count(None):
            raise ValueError("Duplicate row keys")
        if len({section.key for section in sections}) != len(sections):
            raise ValueError("Duplicate section keys")
        if self.lines is not None or lines is not None:
            # O cabeçalho vertical guarda a altura de cada linha entre resets; sem linhas, ele esquece.
            self.beginResetModel()
            self.lines, self._rows = None, []
            self.endResetModel()
        self.beginResetModel()
        self._keys = keys
        self._positions = positions
        self._sections = sections
        self.lines = lines
        count = len(rows) if lines is None else len(lines.kinds)
        self._rows = [[]] * count
        self._highlights = [None] * count
        for position, row, cells in zip(self.items, rows, values, strict=True):
            self._rows[position] = cells
            if isinstance(row, DSTableRow):
                self._highlights[position] = row.highlight
        self.endResetModel()

    def row_of(self, key: Hashable) -> int:
        """Linha da view de chave `key`; a linha sem chave é achada pela posição entre as de dados."""
        if key in self._positions:
            return self.items[self._positions[key]]
        is_position = isinstance(key, int) and 0 <= key < len(self._keys)
        if is_position and self._keys[key] is None:
            return self.items[key]
        raise ValueError(f"Unknown row: {key!r}")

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
        row, column = index.row(), index.column()
        if not self.is_item(row):
            return self._header_text(row, column)
        cell = self._cells[column]
        value = self.value(row, column)
        return "" if cell is None or value is None else cell.text(value)

    def _header_text(self, row: int, column: int) -> str:
        if self.is_titles(row):
            return self.headerData(column, Qt.Orientation.Horizontal)
        return self.section_cell.text(self.section_at(row)) if column == 0 else ""
