"""Seções da tabela: como elas viram linhas da view e onde fica o cartão de cada uma."""

from bisect import bisect_left
from collections.abc import Iterator, Sequence
from enum import Enum, auto

from PyQt6.QtCore import QRect
from PyQt6.QtWidgets import QTableView

from mc_designsystem.tokens import LAYOUT

from ..types import DSTableBand, DSTableSection

CARD_BORDER = 1
SECTION_GAP = LAYOUT.space16


class _DSLine(Enum):
    """O que uma linha da view mostra numa tabela com seções."""

    ITEM = auto()
    SECTION = auto()
    BAND = auto()
    TITLES = auto()


class _DSSectionLines:
    """Seções achatadas em linhas da view.

    Cada bloco (seção ou faixa) começa numa linha de cabeçalho. `first` e `last` são as linhas das pontas
    de cada bloco; `block` e `order` dizem, por linha, o bloco dela e a posição entre os itens dele.
    """

    def __init__(
        self, sections: Sequence[DSTableSection | DSTableBand], titles: bool
    ) -> None:
        self.kinds: list[_DSLine] = []
        self.block: list[int] = []
        self.order: list[int] = []
        self.first: list[int] = []
        self.last: list[int] = []
        self.items: list[int] = []
        for block, section in enumerate(sections):
            start = len(self.kinds)
            self.first.append(start)
            if isinstance(section, DSTableBand):
                lines = [_DSLine.BAND]
                count = 0
            else:
                lines = [_DSLine.SECTION, *([_DSLine.TITLES] if titles else [])]
                count = len(section.rows)
            self.order += [-1] * len(lines) + list(range(count))
            self.items += range(start + len(lines), start + len(lines) + count)
            self.kinds += lines + [_DSLine.ITEM] * count
            self.block += [block] * (len(self.kinds) - start)
            self.last.append(len(self.kinds) - 1)

    def is_item(self, row: int) -> bool:
        return self.kinds[row] is _DSLine.ITEM

    def is_last(self, row: int) -> bool:
        """Se é a última linha do cartão dela."""
        return self.last[self.block[row]] == row

    def lead(self, block: int) -> int:
        """Espaço no topo do cabeçalho do bloco: a borda do cartão de cima e o vão até ele."""
        return CARD_BORDER + SECTION_GAP if block else 0

    def header_height(self, block: int, content: int) -> int:
        """Altura da linha de cabeçalho do bloco, com o espaço, a borda do cartão e o separador."""
        band = self.kinds[self.first[block]] is _DSLine.BAND
        return self.lead(block) + content + (-CARD_BORDER if band else 2 * CARD_BORDER)

    def card(self, view: QTableView, block: int) -> QRect:
        """Retângulo do cartão do bloco no viewport; as bordas laterais ficam 1px para fora dele."""
        top = view.rowViewportPosition(self.first[block]) + self.lead(block)
        last = self.last[block]
        bottom = view.rowViewportPosition(last) + view.rowHeight(last)
        width = view.viewport().width() + 2 * CARD_BORDER
        return QRect(-CARD_BORDER, top, width, bottom + CARD_BORDER - top)

    def cards(
        self, view: QTableView, top: int, bottom: int
    ) -> Iterator[tuple[int, _DSLine, QRect]]:
        """Posição, tipo e cartão dos blocos que cruzam a faixa de `top` a `bottom` do viewport."""
        if not self.kinds:
            return
        vertical = view.verticalHeader()
        offset = vertical.offset()
        row = vertical.logicalIndexAt(max(top - CARD_BORDER, -offset))
        block = len(self.first) - 1 if row < 0 else self.block[row]
        # O fim do cartão de cima fica dentro da linha de cabeçalho do bloco seguinte.
        for position in range(max(block - 1, 0), len(self.first)):
            card = self.card(view, position)
            if card.top() > bottom:
                return
            yield position, self.kinds[self.first[position]], card

    def position_of(self, row: int) -> int:
        """Posição da linha entre os itens de todas as seções."""
        return bisect_left(self.items, row)
