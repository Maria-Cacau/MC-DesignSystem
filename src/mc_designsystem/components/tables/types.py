"""Tipos que descrevem colunas, linhas e células do `DSTable`."""

from __future__ import annotations

from collections.abc import Hashable, Sequence
from dataclasses import dataclass
from enum import Enum
from typing import TYPE_CHECKING

from PyQt6.QtCore import Qt
from PyQt6.QtGui import QColor

from mc_designsystem.tokens import DSCorner, DSLabelStyle, DSStatusType

if TYPE_CHECKING:
    from .cell import DSCell


class DSCellKind(Enum):
    """Tipo de conteúdo de uma coluna do `DSTable`, que define a fonte das células.

    `TEXT` usa a fonte do corpo; `MONO` e `NUMBER` usam a monoespaçada (`NUMBER` em negrito);
    `BADGE` desenha um badge por célula e espera `DSTableBadge` como valor; `WIDGET` mostra um
    `QWidget` por célula (botões de ação, por exemplo) e espera o próprio widget, ou `None` para
    uma célula vazia, como valor.
    """

    TEXT = "text"
    MONO = "mono"
    NUMBER = "number"
    BADGE = "badge"
    WIDGET = "widget"

    @property
    def label_style(self) -> DSLabelStyle:
        """Estilo de texto das células deste tipo."""
        match self:
            case DSCellKind.MONO:
                return DSLabelStyle.mono
            case DSCellKind.NUMBER:
                return DSLabelStyle.mono_strong
            case _:
                return DSLabelStyle.body


@dataclass(frozen=True)
class DSTableCell:
    """Célula de faixa (header_row/footer_row) com estilo próprio; sem `style`, vale o da coluna."""

    text: str
    style: DSLabelStyle | None = None


@dataclass(frozen=True)
class DSTableBadge:
    """Valor de célula em coluna BADGE: os mesmos parâmetros de conteúdo, cor e cantos do `DSBadge`."""

    text: str
    status: DSStatusType | None = None
    accent: QColor | None = None
    dot: bool = True
    corner: DSCorner = DSCorner.PILL


@dataclass(frozen=True)
class DSTableRow:
    """Linha com destaque opcional: o fundo da linha inteira vira o `background` do status.

    `key` identifica a linha em `DSTable.update_row`; sem ela vale a posição.
    """

    values: tuple | list
    highlight: DSStatusType | None = None
    key: Hashable | None = None


@dataclass(frozen=True)
class DSTableSection:
    """Seção do `DSTable`: um cartão com cabeçalho e as próprias linhas.

    `subtitle` aceita um texto ou um `DSTableBadge`; `trailing` fica à direita do cabeçalho.
    """

    key: Hashable
    title: str
    rows: Sequence[tuple | list | DSTableRow]
    subtitle: str | DSTableBadge | None = None
    trailing: str | None = None


@dataclass(frozen=True)
class DSTableBand:
    """Faixa entre seções do `DSTable`: o mesmo cabeçalho, sem linhas e sem sombra."""

    key: Hashable
    title: str
    subtitle: str | DSTableBadge | None = None
    trailing: str | None = None


@dataclass
class DSTableColumn:
    """Descrição de uma coluna. Sem `width` e sem `stretch` a largura é automática.

    `min_width` e `max_width` limitam a largura em qualquer modo; `align` vale para o texto, o badge e o widget.

    `style` troca o estilo de texto do `kind` nas células do corpo (fonte, medida de largura e de altura
    quebrada); as faixas usam o `style` da coluna quando a célula da faixa não define o seu.

    `wrap=True` quebra o texto em várias linhas e a linha da tabela cresce; o padrão elide com "…".
    `highlight` pinta o fundo das células do corpo da coluna (cabeçalho e faixas não mudam).

    `key` identifica a coluna para localizar células (`DSTable.cell_rect`) e nomeá-las no identificador
    da tabela; sem ela vale a posição da coluna, que muda se as colunas forem reordenadas.

    `cell` troca o desenho das células do corpo por um `DSCell` do app; com ela, `kind`, `style` e `wrap`
    não valem para o corpo.
    """

    title: str
    kind: DSCellKind = DSCellKind.TEXT
    align: Qt.AlignmentFlag = Qt.AlignmentFlag.AlignLeft
    width: int | None = None
    min_width: int | None = None
    max_width: int | None = None
    stretch: bool = False
    wrap: bool = False
    highlight: DSStatusType | None = None
    key: Hashable | None = None
    style: DSLabelStyle | None = None
    cell: DSCell | None = None
