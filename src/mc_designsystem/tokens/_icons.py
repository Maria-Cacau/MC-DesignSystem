"""Ícones do design system: catálogo de glifos, tamanhos e estilo."""

from dataclasses import dataclass
from enum import IntEnum, StrEnum

from PyQt6.QtGui import QColor


class DSIcon(StrEnum):
    """Catálogo de glifos da fonte `mc-icons`, desenhados como texto.

    Os valores são codepoints da área privada (U+E000 em diante), nunca renumerados. Arquivo
    gerado: não editar à mão, adicionar ícones pelo manifesto e script de build da fonte.
    """

    PRODUCTS = "\ue000"
    DELIVERY = "\ue001"
    SEARCH = "\ue002"
    SAVE = "\ue003"
    MONITOR = "\ue004"
    CHECK = "\ue005"
    CHECK_CIRCLE = "\ue006"
    ALERT_CIRCLE = "\ue007"
    WARNING = "\ue008"
    INFO = "\ue009"
    CALENDAR = "\ue00a"
    NEW_ORDER = "\ue00b"
    ID_CARD = "\ue00c"
    MAP_PIN = "\ue00d"
    DOCUMENT = "\ue00e"
    X_CIRCLE = "\ue00f"
    CHEVRON_DOWN = "\ue010"
    TRASH = "\ue011"
    COPY = "\ue012"
    ARROW_RIGHT = "\ue013"
    MENU = "\ue014"
    PLUS = "\ue015"
    CLOSE = "\ue016"
    CHEVRON_UP = "\ue017"
    CHEVRON_LEFT = "\ue018"
    CHEVRON_RIGHT = "\ue019"
    META = "\ue01a"
    SETTINGS = "\ue01b"
    ALERT_CIRCLE_DASHED = "\ue01c"
    CHECK_CIRCLE_DASHED = "\ue01d"
    INFO_DASHED = "\ue01e"
    REPEAT = "\ue01f"
    WARNING_DASHED = "\ue020"
    X_CIRCLE_DASHED = "\ue021"


class DSIconSize(IntEnum):
    """Tamanho do ícone em pixels, por contexto de uso.

    `SM` é o dos botões; `MD`, o de itens de navegação, notice e status; `LG`, o do estado vazio.
    """

    SM = 13
    MD = 15
    LG = 36


@dataclass(frozen=True)
class DSIconStyle:
    """Tamanho e cor de um ícone; sem `color`, o ícone herda a cor do texto ao redor."""

    size: int
    color: QColor | None = None
