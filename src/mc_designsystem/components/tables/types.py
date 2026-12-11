from dataclasses import dataclass, field
from enum import Enum

from PyQt6.QtCore import Qt

from maria_cacau.design_system.v6.tokens import DSLabelStyle, DSStatusType

from ..badges import DSBadgeStyle
from ..palette import DSPalette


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
    """Valor de célula em coluna BADGE: o conteúdo (`style`) e as cores (`palette`) do badge."""

    style:   DSBadgeStyle = field(default_factory=DSBadgeStyle)
    palette: DSPalette = field(default_factory=DSPalette)

    @property
    def text(self) -> str:
        return self.style.text or ""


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
