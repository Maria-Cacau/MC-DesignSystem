"""Tabela do design system."""

from collections.abc import Callable, Container, Hashable, Iterator, Sequence
from dataclasses import replace
from typing import override

from PyQt6.QtCore import QModelIndex, QPoint, QRect, Qt
from PyQt6.QtGui import QPainter, QPaintEvent
from PyQt6.QtWidgets import QVBoxLayout, QWidget

from mc_designsystem.helpers import (
    DSIdentifierPart,
    ds_apply_part_name,
    ds_unique_segments,
)
from mc_designsystem.tokens import DSPalette, DSPaletteRole, DSShadows, DSStatusType

from ..containers import DSContainer, DSContainerStyle
from ..containers._internal.card_paint import ds_card_mask, ds_paint_card
from ..types import DSSizeMode
from ._internal.bands import _DSBand, _DSSlot
from ._internal.cells import _DSTableCells
from ._internal.column_cell import column_cell
from ._internal.lazy_cells import _DSLazyCells
from ._internal.metrics import (
    FOOTER_BORDER,
    HEADER_BORDER,
    cell_text,
    column_key,
    row_height,
)
from ._internal.model import _DSTableModel
from ._internal.painted_cells import DSSectionCell
from ._internal.sections import CARD_BORDER, _DSLine
from ._internal.sizing import _DSTableSizing
from ._internal.view import _DSRowDelegate, _DSTableView
from ._internal.view_cells import _DSLiveCell, _DSSectionViewPainter
from .types import (
    DSCellKind,
    DSTableBand,
    DSTableColumn,
    DSTableRow,
    DSTableSection,
    DSViewCell,
)


def _check_mode(mode: DSSizeMode) -> None:
    if mode is DSSizeMode.FILL:
        raise ValueError("DSTable does not support DSSizeMode.FILL; use FIT or FIXED")


class DSTable(DSContainer):
    """Tabela genérica: cabeçalho de colunas, linhas, rodapé opcional e faixas livres acima e abaixo.

    `set_rows` recebe um valor por coluna (`str`, `DSTableBadge` em colunas BADGE, ou um `QWidget`
    ou `None` em colunas WIDGET);
    cada linha é uma tupla ou um `DSTableRow` (com `highlight`), misturáveis.
    Destaque: `set_row_highlight`/`set_column_highlight` pintam o fundo com o status; na
    interseção a linha vence, e o hover só vale para linhas sem destaque.
    Zebra: as linhas pares (a partir da segunda) usam `palette.canvas`; o hover vence a zebra.
    Larguras: `width` fixa; sem `width`, o espaço livre é dividido entre as colunas
    proporcionalmente ao texto do título; `stretch=True` leva o espaço restante.
    Nenhuma coluna fica menor que o próprio título; as automáticas também acompanham o
    maior conteúdo quando cabe. `min_width`/`max_width` limitam qualquer modo e a sobra
    de um `max_width` vai para a última coluna automática.
    Colunas com `wrap=True` quebram o texto e a linha cresce até caber (recalculada a
    cada mudança de largura); as demais elidem. Coluna `wrap` não impõe piso de conteúdo.
    `show_header`, `custom_header`, `header_row`, `footer_row`, `custom_footer`,
    `height_mode` e `fixed_height` podem ser alterados depois de criada.
    Em FIT a tabela cresce até mostrar todas as linhas (a página rola); em FIXED a
    altura trava em `fixed_height` e as linhas rolam dentro da tabela.
    As células de texto e de badge são desenhadas, e só nas linhas visíveis: o total de linhas quase
    não pesa. Para outra célula, entregue uma view sua com `DSViewCell` em
    `DSTableColumn.cell`; ela também só é desenhada nas linhas visíveis.
    `update_row` troca uma linha só.
    `set_sections` divide a tabela em seções, cada uma num cartão. Use quando a quantidade de grupos vem
    dos dados (pedidos, dias): uma tabela por grupo pesa a partir de algumas dezenas.
    Colunas WIDGET colocam o widget recebido em cada célula, alinhado por `align` e com o padding
    da célula: a tabela assume a posse dele e o descarta quando `set_rows` roda de novo. A coluna
    automática acompanha a largura do `sizeHint` do widget, e a linha cresce até o mais alto da
    linha, sem ficar menor que a altura padrão. `to_text` usa o `accessibleName` do widget.
    Com `set_widget_factory`, o widget de uma linha só existe enquanto ela está visível (a região
    visível da tabela, limitada pelo `QScrollArea` mais próximo), o que mantém tabelas grandes leves.

    Quando usar:
        - Para comparar registros com os mesmos campos.

    Quando evitar:
        - Para os dados de um registro só: use `DSDetailList`.
        - Para um número em destaque: use `DSStatCard`.

    Acessibilidade:
        - A tabela não recebe foco; só os widgets das células entram na ordem do Tab.
        - Dê `accessibleName` ao widget de uma célula: é o texto que `to_text` usa.

    Args:
        columns: Colunas, da esquerda para a direita.

    ```python
    table = DSTable([
        DSTableColumn("Pedido", DSCellKind.MONO),
        DSTableColumn("Cliente", stretch=True),
        DSTableColumn("Status", DSCellKind.BADGE),
    ])
    table.set_rows([("#1042", "Maria", DSTableBadge("Pago", DSStatusType.SUCCESS))])
    ```
    """

    _has_model = False

    _IDENTIFIER_PARTS = (
        DSIdentifierPart.TABLE,
        DSIdentifierPart.HEADER,
        DSIdentifierPart.HEADER_ROW,
        DSIdentifierPart.FOOTER_ROW,
        DSIdentifierPart.CUSTOM_HEADER,
        DSIdentifierPart.CUSTOM_FOOTER,
        DSIdentifierPart.CELL,
    )

    def __init__(
        self,
        columns: list[DSTableColumn],
        palette: DSPalette | None = None,
        parent=None,
        *,
        identifier: str | None = None,
    ) -> None:
        super().__init__(
            DSContainerStyle.PLAIN, shadow=True, palette=palette, parent=parent
        )
        explicit = [column.key for column in columns if column.key is not None]
        if len(set(explicit)) != len(explicit):
            raise ValueError(f"Duplicate column keys: {explicit!r}")
        if any(c.kind is DSCellKind.WIDGET and c.cell is not None for c in columns):
            raise ValueError("A WIDGET column does not take a cell")
        self._columns = [replace(column) for column in columns]

        self._renderers = [column_cell(column) for column in self._columns]
        renderers = self._renderers

        self._section_cell: DSViewCell | None = None
        self._model = _DSTableModel(self._columns, renderers)
        self._view = _DSTableView(
            self._model, self._columns, self.palette, row_height(renderers)
        )
        self._delegate = _DSRowDelegate(
            self._view, self._model, self._columns, renderers, self.palette
        )
        self._view.setItemDelegate(self._delegate)
        self._view.scrolled.connect(self._update_cards)
        # Antes do hover: esconder a view real faz o Qt avisar que o mouse saiu, o que apagaria o destaque.
        if any(column.cell is not None for column in self._columns):
            _DSLiveCell(
                self,
                self._view,
                self._model,
                self._delegate,
                self._columns,
                lambda: self.identifier,
            )
        self._view.entered.connect(self._on_hover)
        self._view.left.connect(lambda: self._on_hover(QModelIndex()))
        self._header_slot: _DSSlot | None = None
        self._header_band: _DSBand | None = None
        self._footer_band: _DSBand | None = None
        self._footer_slot: _DSSlot | None = None
        self._lazy: _DSLazyCells | None = None

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)
        layout.addWidget(self._view)

        self._cells = _DSTableCells(self._view, self._model, self._columns)
        self._sizing = _DSTableSizing(
            self._columns, self._model, self._view, self._cells, renderers
        )

        self._has_model = True
        self._view.resized.connect(self._sizing.follow_resize)
        self._view.resized.connect(self._update_cards)
        self._view.horizontalHeader().sectionResized.connect(self._sizing.sync_bands)
        self._sizing.apply_height()
        self._init_identifier(identifier)

    # ── API pública ──────────────────────────────────────────────────────────

    def set_rows(self, rows: list) -> None:
        """Substitui as linhas. Cada linha traz um valor por coluna."""
        self._model.set_rows(rows)
        self._refill()

    def set_sections(self, sections: Sequence[DSTableSection | DSTableBand]) -> None:
        """Troca o conteúdo por seções: um cartão por `DSTableSection`, com cabeçalho e linhas próprias.

        Com `show_header`, cada seção repete os títulos das colunas. As faixas, os slots e a fábrica de
        widgets não combinam com seções e levantam `ValueError`, assim como duas seções com a mesma `key`.
        `set_rows` volta à tabela comum.
        """
        if self._has_parts():
            raise ValueError("Sections do not support bands, slots or widget factories")
        self._model.set_sections(sections, self._sizing.show_header)
        self._refill()

    @property
    def sections(self) -> tuple[DSTableSection | DSTableBand, ...]:
        """Seções e faixas dadas em `set_sections`, sem as trocas de `update_row`; vazio numa tabela comum."""
        return self._model.sections

    @property
    def section_cell(self) -> DSViewCell | None:
        """View do app no lugar do cabeçalho das seções e das faixas; `None` é o cabeçalho do DS.

        `bind` recebe a própria `DSTableSection` ou `DSTableBand`. A view ocupa o cabeçalho inteiro, sem
        padding, e a altura dela vale para todos. Ela só é desenhada: um botão ali não recebe clique.
        """
        return self._section_cell

    @section_cell.setter
    def section_cell(self, cell: DSViewCell | None) -> None:
        self._section_cell = cell
        self._model.section_cell = (
            DSSectionCell() if cell is None else _DSSectionViewPainter(cell)
        )
        if self._is_sectioned:
            self._sizing.apply_section_heights()
            self._sizing.apply_height()
            self._update_cards()

    def section_rect(self, key: Hashable) -> QRect:
        """Retângulo do cartão da seção ou faixa de chave `key`, nas coordenadas do viewport da view."""
        for block, section in enumerate(self.sections):
            if section.key == key:
                return self._model.lines.card(self._view, block)
        raise ValueError(f"Unknown section: {key!r}")

    def _refill(self) -> None:
        self._set_sectioned(self._model.lines is not None)
        self._delegate.hover_row = -1
        self._cells.reset()
        if self._lazy is not None:
            self._lazy.measure_hints()
        self._cells.fill(self._factories)
        self._cells.name_widget_cells(self._identifier)
        self._sizing.refresh_content_widths()
        self._sizing.apply_section_heights()
        self._sizing.apply_height()

    def update_row(self, key: Hashable, row: tuple | list | DSTableRow) -> None:
        """Troca os valores de uma linha e redesenha só ela.

        `key` é a `DSTableRow.key` dada em `set_rows`; sem ela, a posição. Um `DSTableRow` troca também o
        destaque; uma tupla o mantém. Uma coluna automática alarga para o novo valor, mas só volta a
        estreitar no próximo `set_rows`. Chave desconhecida levanta `ValueError`.
        """
        position = self._model.row_of(key)
        self._model.update_row(position, row)
        self._cells.update_row(position, self._factories)
        self._cells.name_widget_cells(self._identifier)
        if self._sizing.follow_row(position):
            self._update_cards()

    def set_widget_factory(
        self, column: Hashable, factory: Callable[[int], QWidget] | None
    ) -> None:
        """Cria o widget das células de uma coluna WIDGET sob demanda: `factory(linha)` roda só quando a linha fica visível e o widget é descartado ao sair da região visível (com uma folga de linhas). A largura e a altura da coluna seguem o widget da primeira linha. `None` remove a fábrica; os widgets dessa coluna só voltam num novo `set_rows`."""
        position = self._column_position(column)
        if self._columns[position].kind is not DSCellKind.WIDGET:
            raise ValueError(f"Column {column!r} is not a WIDGET column")
        self._check_plain()
        if self._lazy is None:
            self._lazy = _DSLazyCells(
                self, self._view, self._model, self._cells, lambda: self.identifier
            )
            self._sizing.lazy = self._lazy
        self._cells.drop_column(position)
        self._lazy.set_factory(position, factory)
        self._lazy.measure_hints()
        self._sizing.refresh_content_widths()
        self._sizing.apply_widths()

    def cell_index(self, row: int, column: Hashable) -> QModelIndex:
        """Índice da célula na `row` (posição, a partir de 0) e na coluna de `column` (a `key` da coluna; sem `key`, a posição).

        Coluna desconhecida ou linha fora da tabela levanta `ValueError`.
        """
        items = self._model.items
        if not 0 <= row < len(items):
            raise ValueError(f"Unknown row: {row!r}")
        return self._model.index(items[row], self._column_position(column))

    def cell_rect(self, row: int, column: Hashable) -> QRect:
        """Retângulo da célula nas coordenadas do viewport da view, para clicar nela em testes.

        A view é `findChild(QTableView)`; o clique vai em `view.viewport()`. Coluna desconhecida ou
        linha fora da tabela levanta `ValueError`.
        """
        return self._view.visualRect(self.cell_index(row, column))

    def header_rect(self, column: Hashable) -> QRect:
        """Retângulo do cabeçalho da coluna de `column` (a `key` da coluna; sem `key`, a posição), nas coordenadas do viewport do cabeçalho.

        O cabeçalho é `view.horizontalHeader()`; o clique vai em `header.viewport()`. Com o cabeçalho
        oculto devolve um retângulo vazio; coluna desconhecida levanta `ValueError`.
        """
        position = self._column_position(column)
        if not self._sizing.show_header or self._is_sectioned:
            return QRect()
        header = self._view.horizontalHeader()
        return QRect(
            header.sectionViewportPosition(position),
            0,
            header.sectionSize(position),
            header.height(),
        )

    def set_row_highlight(self, index: int, status: DSStatusType | None) -> None:
        """Destaca (ou, com None, limpa) o fundo de uma linha."""
        self._model.set_row_highlight(self._model.items[index], status)

    def set_column_highlight(self, index: int, status: DSStatusType | None) -> None:
        """Destaca (ou, com None, limpa) o fundo do corpo de uma coluna."""
        self._columns[index].highlight = status
        self._view.viewport().update()

    def set_column_width(self, index: int, width: int) -> None:
        """Fixa a largura da coluna e redistribui as demais."""
        self._columns[index].width = width
        self._sizing.apply_widths()
        self._update_cards()

    @property
    def show_header(self) -> bool:
        """Se o cabeçalho de colunas é exibido."""
        return self._sizing.show_header

    @show_header.setter
    def show_header(self, show: bool) -> None:
        self._sizing.show_header = show
        if self._is_sectioned:
            self._cells.release()
            self._model.set_titles(show)
            self._refill()
            return
        self._view.horizontalHeader().setVisible(show)
        self._sizing.apply_height()

    @property
    def custom_header(self) -> QWidget | None:
        """Widget livre no topo da tabela, acima da faixa `header_row`, ou `None`.

        Ao trocar ou remover, o widget anterior é solto da tabela mas não é destruído: quem o criou continua dono dele.
        """
        return None if self._header_slot is None else self._header_slot.widget

    @custom_header.setter
    def custom_header(self, widget: QWidget | None) -> None:
        if widget is not None:
            self._check_plain()
        if self._header_slot is None:
            if widget is None:
                return
            self._header_slot = _DSSlot(True, self.palette)
            self._insert_part(self._header_slot, 0, DSIdentifierPart.CUSTOM_HEADER)
        self._header_slot.set_widget(widget)

    @property
    def header_row(self) -> tuple | None:
        """Faixa de células acima do cabeçalho de colunas, ou `None`."""
        return None if self._header_band is None else self._header_band.cells

    @header_row.setter
    def header_row(self, cells: tuple | None) -> None:
        if cells is not None:
            self._check_plain()
        if self._header_band is None:
            if cells is None:
                return
            self._header_band = self._new_band(
                0, HEADER_BORDER, DSPaletteRole.BORDER_SUBTLE
            )
            position = self.layout().indexOf(self._view)
            self._insert_part(self._header_band, position, DSIdentifierPart.HEADER_ROW)
        self._header_band.set_cells(cells)
        self._sizing.refresh_content_widths()
        self._sizing.apply_widths()

    @property
    def footer_row(self) -> tuple | None:
        """Faixa de células de rodapé abaixo das linhas, ou `None`."""
        return None if self._footer_band is None else self._footer_band.cells

    @footer_row.setter
    def footer_row(self, cells: tuple | None) -> None:
        if cells is not None:
            self._check_plain()
        if self._footer_band is None:
            if cells is None:
                return
            self._footer_band = self._new_band(FOOTER_BORDER, 0, DSPaletteRole.BORDER)
            position = self.layout().indexOf(self._view) + 1
            self._insert_part(self._footer_band, position, DSIdentifierPart.FOOTER_ROW)
        self._footer_band.set_cells(cells)
        self._sizing.refresh_content_widths()
        self._sizing.apply_widths()

    @property
    def custom_footer(self) -> QWidget | None:
        """Widget livre abaixo do rodapé, ou `None`.

        Ao trocar ou remover, o widget anterior é solto da tabela mas não é destruído: quem o criou continua dono dele.
        """
        return None if self._footer_slot is None else self._footer_slot.widget

    @custom_footer.setter
    def custom_footer(self, widget: QWidget | None) -> None:
        if widget is not None:
            self._check_plain()
        if self._footer_slot is None:
            if widget is None:
                return
            self._footer_slot = _DSSlot(False, self.palette)
            self._insert_part(self._footer_slot, -1, DSIdentifierPart.CUSTOM_FOOTER)
        self._footer_slot.set_widget(widget)

    @property
    def height_mode(self) -> DSSizeMode:
        """Regra de altura: `FIT` mostra todas as linhas, `FIXED` trava em `fixed_height`. `FILL` levanta `ValueError`."""
        return self._sizing.height_mode

    @height_mode.setter
    def height_mode(self, mode: DSSizeMode) -> None:
        _check_mode(mode)
        self._sizing.height_mode = mode
        self._sizing.apply_height()
        self._attach_backdrop()

    @property
    def fixed_height(self) -> int:
        """Altura da tabela, em pixels, no modo `FIXED`."""
        return self._sizing.fixed_height

    @fixed_height.setter
    def fixed_height(self, height: int) -> None:
        self._sizing.fixed_height = height
        self._sizing.apply_height()

    def column_widths(self) -> list[int]:
        """Largura atual de cada coluna, em pixels."""
        return self._sizing.column_widths()

    def to_text(self) -> str:
        """Exporta como TSV: títulos, cabeçalhos de seção, linhas e rodapé. Badge vira o texto do badge; widget, o `accessibleName`."""
        lines = ["\t".join(column.title for column in self._columns)]
        lines += [
            self._row_text(row)
            for row in range(self._model.rowCount())
            if not self._model.is_titles(row)
        ]
        if self.footer_row is not None:
            lines.append("\t".join(cell_text(value) for value in self.footer_row))
        return "\n".join(lines)

    # ── Identificador ────────────────────────────────────────────────────────

    def _column_key(self, position: int) -> Hashable:
        return column_key(self._columns[position], position)

    def _column_position(self, column: Hashable) -> int:
        for position in range(len(self._columns)):
            if self._column_key(position) == column:
                return position
        raise ValueError(f"Unknown column: {column!r}")

    def _apply_identifier(self, identifier: str | None) -> None:
        super()._apply_identifier(identifier)
        if identifier is not None:
            ds_unique_segments([self._column_key(i) for i in range(len(self._columns))])
        for part, widget in (
            (DSIdentifierPart.TABLE, self._view),
            (DSIdentifierPart.HEADER, self._view.horizontalHeader()),
            (DSIdentifierPart.HEADER_ROW, self._header_band),
            (DSIdentifierPart.FOOTER_ROW, self._footer_band),
            (DSIdentifierPart.CUSTOM_HEADER, self._header_slot),
            (DSIdentifierPart.CUSTOM_FOOTER, self._footer_slot),
        ):
            if widget is not None:
                ds_apply_part_name(widget, identifier, part)
        self._cells.name_widget_cells(identifier)

    # ── Interno ──────────────────────────────────────────────────────────────

    @property
    def _factories(self) -> Container[int]:
        return () if self._lazy is None else self._lazy.factories

    def _row_text(self, row: int) -> str:
        if not self._model.is_item(row):
            return self._model.section_cell.text(self._model.section_at(row))
        return "\t".join(
            self._value_text(position, value)
            for position, value in enumerate(self._model.values(row))
        )

    def _value_text(self, position: int, value) -> str:
        column = self._columns[position] if position < len(self._columns) else None
        if column is None or column.cell is None or value is None:
            return cell_text(value)
        return self._renderers[position].text(value)

    # ── Seções ───────────────────────────────────────────────────────────────

    @property
    def _is_sectioned(self) -> bool:
        return self._model.lines is not None

    def _has_parts(self) -> bool:
        return bool(self._factories) or any(
            part is not None
            for part in (
                self.header_row,
                self.footer_row,
                self.custom_header,
                self.custom_footer,
            )
        )

    def _check_plain(self) -> None:
        if self._is_sectioned:
            raise ValueError("Sections do not support bands, slots or widget factories")

    def _set_sectioned(self, sectioned: bool) -> None:
        if self._view.sectioned is not sectioned:
            self._view.set_sectioned(sectioned)
            self._reserve_border()
        self._view.horizontalHeader().setVisible(
            self._sizing.show_header and not sectioned
        )
        self._update_mask()
        self._attach_backdrop()
        self.update()

    def _update_cards(self) -> None:
        if self._is_sectioned:
            self.update()
            self._view.viewport().update()
            if self._backdrop is not None:
                self._backdrop.update()

    def _origin(self) -> QPoint:
        return self._view.viewport().mapTo(self, QPoint(0, 0))

    def _shadow_cards(self, exposed: QRect) -> Iterator[QRect]:
        offset = self.geometry().topLeft() - self._backdrop.geometry().topLeft()
        origin = self._origin() + offset
        extent = DSShadows.sm.extent
        top = exposed.top() - origin.y() - extent
        bottom = exposed.bottom() - origin.y() + extent
        for _, kind, card in self._model.lines.cards(self._view, top, bottom):
            if kind is _DSLine.SECTION:
                yield card.translated(origin)

    @override
    def paintEvent(self, event: QPaintEvent) -> None:
        if not self._is_sectioned:
            super().paintEvent(event)
            return
        painter = QPainter(self)
        origin = self._origin()
        exposed = event.rect().translated(-origin)
        for _, kind, card in self._model.lines.cards(
            self._view, exposed.top(), exposed.bottom()
        ):
            place = card.translated(origin)
            section = kind is _DSLine.SECTION
            painter.setClipRegion(event.region())
            if section:
                painter.setClipRegion(
                    ds_card_mask(place.size()).translated(place.topLeft()),
                    Qt.ClipOperation.IntersectClip,
                )
            background = (
                self.palette.surface if section else self.palette.surface_subtle
            )
            ds_paint_card(painter, place, background, self.palette.border_subtle)

    @override
    def _reserve_border(self) -> None:
        super()._reserve_border()
        if self._has_model and self._is_sectioned:
            self.setContentsMargins(CARD_BORDER, 0, CARD_BORDER, CARD_BORDER)

    @override
    def _update_mask(self) -> None:
        if self._has_model and self._is_sectioned:
            self.clearMask()
        else:
            super()._update_mask()

    @override
    def _attach_backdrop(self) -> None:
        super()._attach_backdrop()
        if self._backdrop is not None and self._has_model:
            self._backdrop.cards = self._shadow_cards if self._is_sectioned else None
            fixed = self._sizing.height_mode is DSSizeMode.FIXED
            self._backdrop.clips_vertically = self._is_sectioned and fixed
            self._backdrop.update()

    def _new_band(self, top: int, bottom: int, role: DSPaletteRole) -> _DSBand:
        band = _DSBand(self._columns, self.palette, top, bottom, role)
        self._sizing.bands.append(band)
        return band

    def _insert_part(
        self, part: QWidget, position: int, name: DSIdentifierPart
    ) -> None:
        ds_apply_part_name(part, self.identifier, name)
        self.layout().insertWidget(position, part)

    def _apply_palette(self) -> None:
        super()._apply_palette()
        palette = self.palette
        self._delegate.palette = palette
        self._view.apply_palette(palette)
        for part in (
            self._header_slot,
            self._header_band,
            self._footer_band,
            self._footer_slot,
        ):
            if part is not None:
                part.palette = palette
                part.update()

    def _on_hover(self, index: QModelIndex) -> None:
        row = index.row() if index.isValid() else -1
        if row >= 0 and not self._model.is_item(row):
            row = -1
        previous = self._delegate.hover_row
        if row != previous:
            self._delegate.hover_row = row
            for changed in (previous, row):
                if changed >= 0:
                    self._view.update_row(changed)
