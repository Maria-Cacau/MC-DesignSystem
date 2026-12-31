"""Larguras das colunas, alturas das linhas e altura da view da tabela."""

from collections.abc import Iterable

from PyQt6.QtCore import QSize

from ...types import DSSizeMode
from ..types import DSCellKind, DSTableColumn
from .bands import _DSBand
from .cells import _DSTableCells
from .lazy_cells import _DSLazyCells
from .metrics import (
    CELL_EXTRA_V,
    CELL_PADDING_H,
    band_style,
    cell_text,
    header_font,
    header_height,
    pad_left,
    text_width,
)
from .model import _DSTableModel
from .painted_cells import DSCell, DSTextCell
from .sections import _DSLine
from .view import _DSTableView

_DEFAULT_FIXED_HEIGHT = 240


class _DSTableSizing:
    """Calcula e aplica larguras, alturas de linha e altura da view, e mantém as faixas e a fábrica em sincronia."""

    def __init__(
        self,
        columns: list[DSTableColumn],
        model: _DSTableModel,
        view: _DSTableView,
        cells: _DSTableCells,
        renderers: list[DSCell | None],
    ) -> None:
        self._columns = columns
        self._model = model
        self._view = view
        self._cells = cells
        self._renderers = renderers
        self.lazy: _DSLazyCells | None = None
        self.bands: list[_DSBand] = []
        self._available = -1
        self.show_header = True
        self.height_mode = DSSizeMode.FIT
        self.fixed_height = _DEFAULT_FIXED_HEIGHT
        self.content_widths = [0] * len(columns)

    def column_widths(self) -> list[int]:
        header = self._view.horizontalHeader()
        return [header.sectionSize(i) for i in range(len(self._columns))]

    def apply_height(self) -> None:
        self._view.enable_scroll(self.height_mode is DSSizeMode.FIXED)
        self.apply_widths()

    def follow_resize(self) -> None:
        """Reaplica as larguras se a view mudou de largura; só a altura não mexe nas colunas."""
        if self._view.viewport().width() != self._available:
            self.apply_widths()
        elif self.lazy is not None:
            self.lazy.sync()

    def apply_widths(self) -> None:
        self._available = self._view.viewport().width()
        header = self._view.horizontalHeader()
        for i, width in enumerate(self._compute_widths(self._available)):
            header.resizeSection(i, width)
        self._apply_row_heights()
        self._fit_view_height()
        self.sync_bands()
        if self.lazy is not None:
            self.lazy.sync()

    def sync_bands(self) -> None:
        if not self.bands:
            return
        widths = self.column_widths()
        for band in self.bands:
            band.set_widths(widths)

    def _fit_view_height(self) -> None:
        if self.height_mode is DSSizeMode.FIT:
            plain = self._model.lines is None
            header = header_height() if self.show_header and plain else 0
            self._view.setFixedHeight(header + self._view.verticalHeader().length())
        else:
            self._view.setFixedHeight(self.fixed_height)

    def apply_section_heights(self) -> None:
        """Altura dos cabeçalhos de seção, as linhas fora do padrão numa tabela com seções."""
        lines = self._model.lines
        if lines is None:
            return
        vertical = self._view.verticalHeader()
        vertical.setUpdatesEnabled(False)
        size = self._model.section_cell.size
        for block, section in enumerate(self._model.sections):
            row = lines.first[block]
            height = lines.header_height(block, size(section).height())
            vertical.resizeSection(row, height)
            if row < lines.last[block] and lines.kinds[row + 1] is _DSLine.TITLES:
                vertical.resizeSection(row + 1, header_height())
        vertical.setUpdatesEnabled(True)

    def _apply_row_heights(self, rows: Iterable[int] | None = None) -> None:
        """Altura das `rows`, ou de todas, quando ela depende do valor: a do widget ou a do texto quebrado."""
        widget_columns = [
            i for i, c in enumerate(self._columns) if c.kind is DSCellKind.WIDGET
        ]
        wrapped = [
            (i, cell)
            for i, cell in enumerate(self._renderers)
            if isinstance(cell, DSTextCell) and cell.wrap
        ]
        if not widget_columns and not wrapped:
            return
        vertical = self._view.verticalHeader()
        # Com as atualizações ligadas, o Qt recalcula a posição de todas as linhas a cada resizeSection.
        vertical.setUpdatesEnabled(False)
        widths = self.column_widths()
        base = vertical.defaultSectionSize()
        for r in self._model.items if rows is None else rows:
            height = base
            for i in widget_columns:
                hint = self._widget_hint(r, i)
                if hint is not None:
                    height = max(height, hint.height() + CELL_EXTRA_V)
            for i, cell in wrapped:
                value = self._model.value(r, i)
                if value is not None:
                    available = widths[i] - pad_left(i) - CELL_PADDING_H
                    content = cell.wrapped_height(value, available)
                    height = max(height, content + CELL_EXTRA_V)
            if vertical.sectionSize(r) != height:
                vertical.resizeSection(r, height)
        vertical.setUpdatesEnabled(True)

    def _widget_hint(self, row: int, position: int) -> QSize | None:
        if self.lazy is not None and position in self.lazy.factories:
            return self.lazy.hints.get(position)
        return self._cells.widget_hint(row, position)

    @staticmethod
    def _clamp(column: DSTableColumn, width: int) -> int:
        if column.min_width is not None:
            width = max(width, column.min_width)
        if column.max_width is not None:
            width = min(width, column.max_width)
        return width

    @property
    def _automatic(self) -> list[int]:
        """Colunas cuja largura acompanha o conteúdo; nas outras, o título é o piso."""
        return [
            i
            for i, (column, cell) in enumerate(
                zip(self._columns, self._renderers, strict=True)
            )
            if column.width is None
            and not column.stretch
            and not (isinstance(cell, DSTextCell) and cell.wrap)
        ]

    def _content_width(self, row: int, position: int) -> int:
        cell = self._renderers[position]
        if cell is None:
            hint = self._widget_hint(row, position)
            return 0 if hint is None else hint.width()
        value = self._model.value(row, position)
        return 0 if value is None else cell.size(value).width()

    def follow_row(self, row: int) -> bool:
        """Ajusta as medidas depois que os valores de uma linha mudaram; devolve se algo foi refeito."""
        wider = False
        for i in self._automatic:
            width = self._content_width(row, i)
            if width > self.content_widths[i]:
                self.content_widths[i] = width
                wider = True
        if wider:
            self.apply_widths()
        elif self._has_variable_height:
            self._apply_row_heights((row,))
            self._fit_view_height()
            if self.lazy is not None:
                self.lazy.sync()
        else:
            return False
        return True

    @property
    def _has_variable_height(self) -> bool:
        return any(
            cell is None or (isinstance(cell, DSTextCell) and cell.wrap)
            for cell in self._renderers
        )

    def refresh_content_widths(self) -> None:
        """Maior texto de cada coluna (linhas, rodapé e faixa), sem padding: piso para colunas automáticas."""
        widths = [0] * len(self._columns)
        for i in self._automatic:
            widths[i] = max(
                (self._content_width(r, i) for r in self._model.items),
                default=0,
            )
        self._widen_for_bands(widths)
        self.content_widths = widths

    def _widen_for_bands(self, widths: list[int]) -> None:
        """Estende `widths` com o texto das faixas de cabeçalho e rodapé."""
        for band in self.bands:
            for i, text in enumerate(cell_text(v) for v in (band.cells or ())):
                nxt = band.cells[i + 1] if i + 1 < len(band.cells) else "x"
                # Texto seguido de célula vazia se espalha por ela (colspan): não define a largura desta coluna.
                if text and cell_text(nxt):
                    style = band_style(self._columns[i], band.cells[i])
                    widths[i] = max(
                        widths[i],
                        text_width(
                            style.token.to_qfont(),
                            text.upper() if style.uppercase else text,
                        ),
                    )

    def _share_auto(
        self, auto, floor, header_floor, text_widths, free, widths, spread: bool
    ) -> int:
        """Divide `free` entre as colunas automáticas. Devolve o total ocupado por elas.

        Parte do piso do título; o que o conteúdo pede além disso é atendido (ou reduzido
        proporcionalmente se não couber) e, com `spread`, a sobra vai proporcional ao texto do título.
        """
        if not auto:
            return 0
        need = {i: floor[i] - header_floor[i] for i in auto}
        room = max(free - sum(header_floor[i] for i in auto), 0)
        total = sum(need.values())
        scale = min(1.0, room / total) if total else 1.0
        extra = room - int(total * scale) if spread else 0
        weight = sum(text_widths[i] for i in auto) or 1
        for i in auto:
            bonus = int(need[i] * scale) + extra * text_widths[i] // weight
            widths[i] = self._clamp(self._columns[i], header_floor[i] + bonus)
        if spread and free > sum(header_floor[i] for i in auto):
            # A sobra do arredondamento vai para a última coluna, para a tabela fechar na borda.
            last = auto[-1]
            widths[last] = self._clamp(
                self._columns[last], widths[last] + free - sum(widths[i] for i in auto)
            )
        return sum(widths[i] for i in auto)

    def _compute_widths(self, available: int) -> list[int]:
        text_widths = [
            text_width(header_font(), c.title.upper()) for c in self._columns
        ]
        padding = [pad_left(i) + CELL_PADDING_H for i in range(len(self._columns))]
        # Piso: título inteiro (e, nas automáticas, o maior conteúdo) mais o padding, para nada ser cortado à toa.
        header_floor = [
            text + pad for text, pad in zip(text_widths, padding, strict=False)
        ]
        floor = [
            max(h, content + pad)
            for h, content, pad in zip(
                header_floor, self.content_widths, padding, strict=False
            )
        ]

        widths: list[int | None] = [None] * len(self._columns)
        for i, column in enumerate(self._columns):
            if column.width is not None:
                widths[i] = self._clamp(column, max(column.width, header_floor[i]))
        auto = [
            i
            for i, c in enumerate(self._columns)
            if widths[i] is None and not c.stretch
        ]
        stretch = [
            i for i, c in enumerate(self._columns) if widths[i] is None and c.stretch
        ]
        free = available - sum(w for w in widths if w is not None)

        if stretch:
            used = self._share_auto(
                auto,
                floor,
                header_floor,
                text_widths,
                free - sum(header_floor[i] for i in stretch),
                widths,
                spread=False,
            )
            share = max(free - used, 0) // len(stretch)
            # Stretch elide em vez de empurrar as demais: só o título define o piso.
            for i in stretch:
                widths[i] = self._clamp(self._columns[i], max(share, header_floor[i]))
        elif auto:
            self._share_auto(
                auto, floor, header_floor, text_widths, free, widths, spread=True
            )
        return [w or 0 for w in widths]
