"""Larguras das colunas, alturas das linhas e altura da view da tabela."""

from PyQt6.QtCore import QSize, Qt
from PyQt6.QtWidgets import QTableView

from ..badges import DSBadge
from ..types import DSSizeMode
from ._bands import _DSBand
from ._cells import _DSTableCells
from ._lazy_cells import _DSLazyCells
from ._metrics import (
    CELL_PADDING_H,
    CELL_PADDING_V,
    ROW_BORDER,
    as_badge,
    band_style,
    cell_text,
    column_style,
    header_font,
    header_height,
    pad_left,
    row_height,
    text_width,
    wrapped_height,
)
from ._model import _DSTableModel
from .types import DSCellKind, DSTableColumn

_DEFAULT_FIXED_HEIGHT = 240


class _DSTableSizing:
    """Calcula e aplica larguras, alturas de linha e altura da view, e mantém as faixas e a fábrica em sincronia."""

    def __init__(
        self,
        columns: list[DSTableColumn],
        model: _DSTableModel,
        view: QTableView,
        cells: _DSTableCells,
        lazy: _DSLazyCells,
        bands: tuple[_DSBand, ...],
    ) -> None:
        self._columns = columns
        self._model = model
        self._view = view
        self._cells = cells
        self._lazy = lazy
        self._bands = bands
        self.show_header = True
        self.height_mode = DSSizeMode.FIT
        self.fixed_height = _DEFAULT_FIXED_HEIGHT
        self.content_widths = [0] * len(columns)

    def column_widths(self) -> list[int]:
        header = self._view.horizontalHeader()
        return [header.sectionSize(i) for i in range(len(self._columns))]

    def apply_height(self) -> None:
        policy = (
            Qt.ScrollBarPolicy.ScrollBarAlwaysOff
            if self.height_mode is DSSizeMode.FIT
            else Qt.ScrollBarPolicy.ScrollBarAsNeeded
        )
        self._view.setVerticalScrollBarPolicy(policy)
        self.apply_widths()

    def apply_widths(self) -> None:
        available = self._view.viewport().width()
        header = self._view.horizontalHeader()
        for i, width in enumerate(self._compute_widths(available)):
            header.resizeSection(i, width)
        self._apply_row_heights()
        self._fit_view_height()
        self.sync_bands()
        self._lazy.sync()

    def sync_bands(self) -> None:
        widths = self.column_widths()
        for band in self._bands:
            band.set_widths(widths)

    def _fit_view_height(self) -> None:
        if self.height_mode is DSSizeMode.FIT:
            header = header_height() if self.show_header else 0
            vertical = self._view.verticalHeader()
            self._view.setFixedHeight(
                header
                + sum(vertical.sectionSize(r) for r in range(self._model.rowCount()))
            )
        else:
            self._view.setFixedHeight(self.fixed_height)

    def _apply_row_heights(self) -> None:
        """Altura de cada linha: a base, ou a do maior texto quebrado entre as colunas `wrap`."""
        widget_columns = [
            i for i, c in enumerate(self._columns) if c.kind is DSCellKind.WIDGET
        ]
        wrapped = [
            (i, column_style(c).text_style.token.to_qfont())
            for i, c in enumerate(self._columns)
            if c.wrap
        ]
        vertical = self._view.verticalHeader()
        widths = self.column_widths()
        base = row_height()
        extra = 2 * CELL_PADDING_V + ROW_BORDER
        for r, row in enumerate(self._model.rows):
            height = base
            for i in widget_columns:
                hint = self._widget_hint(r, i)
                if hint is not None:
                    height = max(height, hint.height() + extra)
            for i, font in wrapped:
                text = cell_text(row[i]) if i < len(row) else ""
                if text:
                    available = widths[i] - pad_left(i) - CELL_PADDING_H
                    height = max(height, wrapped_height(font, text, available) + extra)
            if vertical.sectionSize(r) != height:
                vertical.resizeSection(r, height)

    def _widget_hint(self, row: int, position: int) -> QSize | None:
        if position in self._lazy.factories:
            return self._lazy.hints.get(position)
        return self._cells.widget_hint(row, position)

    @staticmethod
    def _clamp(column: DSTableColumn, width: int) -> int:
        if column.min_width is not None:
            width = max(width, column.min_width)
        if column.max_width is not None:
            width = min(width, column.max_width)
        return width

    def refresh_content_widths(self) -> None:
        """Maior texto de cada coluna (linhas, rodapé e faixa), sem padding: piso para colunas automáticas."""
        badge_widths: dict[tuple[str, bool], int] = {}
        widths = [0] * len(self._columns)
        for i, column in enumerate(self._columns):
            if column.wrap:
                # Quebra de linha dispensa o piso do conteúdo: só o título limita o encolhimento.
                continue
            font = column_style(column).text_style.token.to_qfont()
            for r, row in enumerate(self._model.rows):
                value = row[i] if i < len(row) else None
                if column.kind is DSCellKind.WIDGET:
                    hint = self._widget_hint(r, i)
                    if hint is not None:
                        widths[i] = max(widths[i], hint.width())
                    continue
                badge = as_badge(value) if column.kind is DSCellKind.BADGE else None
                if badge is not None:
                    if (badge.text, badge.dot) not in badge_widths:
                        badge_widths[(badge.text, badge.dot)] = (
                            DSBadge(badge.text, dot=badge.dot).sizeHint().width()
                        )
                    widths[i] = max(widths[i], badge_widths[(badge.text, badge.dot)])
                else:
                    widths[i] = max(widths[i], text_width(font, cell_text(value)))
        self._widen_for_bands(widths)
        self.content_widths = widths

    def _widen_for_bands(self, widths: list[int]) -> None:
        """Estende `widths` com o texto das faixas de cabeçalho e rodapé."""
        for band in self._bands:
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
