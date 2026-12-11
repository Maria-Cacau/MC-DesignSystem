from dataclasses import dataclass
from enum import IntEnum, StrEnum

from PyQt6.QtGui import QColor


class DSIcon(StrEnum):
    """
    Catálogo de glifos da fonte mc-icons (assets/fonts/mc-icons.ttf). Os valores são codepoints
    da área privada (U+E000 em diante), nunca renumerados. Arquivo gerado: não editar à mão,
    adicionar ícones pelo manifesto e script de build da fonte.
    """

    PRODUCTS      = "\ue000"
    DELIVERY      = "\ue001"
    SEARCH        = "\ue002"
    SAVE          = "\ue003"
    MONITOR       = "\ue004"
    CHECK         = "\ue005"
    CHECK_CIRCLE  = "\ue006"
    ALERT_CIRCLE  = "\ue007"
    WARNING       = "\ue008"
    INFO          = "\ue009"
    CALENDAR      = "\ue00a"
    NEW_ORDER     = "\ue00b"
    ID_CARD       = "\ue00c"
    MAP_PIN       = "\ue00d"
    DOCUMENT      = "\ue00e"
    X_CIRCLE      = "\ue00f"
    CHEVRON_DOWN  = "\ue010"
    TRASH         = "\ue011"
    COPY          = "\ue012"
    ARROW_RIGHT   = "\ue013"
    MENU          = "\ue014"
    PLUS          = "\ue015"
    CLOSE         = "\ue016"
    CHEVRON_UP    = "\ue017"
    CHEVRON_LEFT  = "\ue018"
    CHEVRON_RIGHT = "\ue019"


class DSIconSize(IntEnum):
    SM = 13   # botões
    MD = 15   # nav items, notice, status
    LG = 36   # empty state


@dataclass(frozen=True)
class DSIconStyle:
    size:  int
    color: QColor | None = None   # None = herda cor do contexto (texto adjacente)
