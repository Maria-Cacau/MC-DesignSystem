from dataclasses import dataclass, field
from enum import Enum

from PyQt6.QtCore import Qt
from PyQt6.QtGui import QColor

from maria_cacau.design_system.v6.tokens import (DSLabelStyle, DSPalette,
                                                 DSStatusType)


class DSCellKind(Enum):
    TEXT   = "text"
    MONO   = "mono"
    NUMBER = "number"
    BADGE  = "badge"

    @property
    def label_style(self) -> DSLabelStyle:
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

    text:  str
    style: DSLabelStyle | None = None


@dataclass(frozen=True)
class DSTableBadge:
    """Valor de célula em coluna BADGE: os mesmos parâmetros de conteúdo e cor do `DSBadge`."""

    text:   str
    status: DSStatusType | None = None
    accent: QColor | None = None
    dot:    bool = True


@dataclass(frozen=True)
class DSTableRow:
    """Linha com destaque opcional: o fundo da linha inteira vira o `background` do status."""

    values:    tuple | list
    highlight: DSStatusType | None = None


@dataclass
class DSTableColumn:
    """Descrição de uma coluna. Sem `width` e sem `stretch` a largura é automática.

    `wrap=True` quebra o texto em várias linhas e a linha da tabela cresce; o padrão elide com "…".
    `highlight` pinta o fundo das células do corpo da coluna (cabeçalho e faixas não mudam).
    """

    title:     str
    kind:      DSCellKind = DSCellKind.TEXT
    align:     Qt.AlignmentFlag = Qt.AlignmentFlag.AlignLeft
    width:     int | None = None
    min_width: int | None = None
    max_width: int | None = None
    stretch:   bool = False
    wrap:      bool = False
    highlight: DSStatusType | None = None
