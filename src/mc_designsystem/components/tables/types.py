from dataclasses import dataclass
from enum import Enum

from PyQt6.QtCore import Qt

from maria_cacau.design_system.v6.tokens import LabelStyle


class DSCellKind(Enum):
    TEXT   = "text"
    MONO   = "mono"
    NUMBER = "number"
    BADGE  = "badge"

    @property
    def label_style(self) -> LabelStyle:
        match self:
            case DSCellKind.MONO:
                return LabelStyle.mono
            case DSCellKind.NUMBER:
                return LabelStyle.mono_strong
            case _:
                return LabelStyle.body


class DSTableHeight(Enum):
    FIT   = "fit"
    FIXED = "fixed"


@dataclass
class DSTableColumn:
    """Descrição de uma coluna. Sem `width` e sem `stretch` a largura é automática.

    `wrap=True` quebra o texto em várias linhas e a linha da tabela cresce; o padrão elide com "…".
    """

    title:     str
    kind:      DSCellKind = DSCellKind.TEXT
    align:     Qt.AlignmentFlag = Qt.AlignmentFlag.AlignLeft
    width:     int | None = None
    min_width: int | None = None
    max_width: int | None = None
    stretch:   bool = False
    wrap:      bool = False
