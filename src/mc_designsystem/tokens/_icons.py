from dataclasses import dataclass
from enum import IntEnum, StrEnum

from PyQt6.QtGui import QColor


class DSIcon(StrEnum):
    """
    Catálogo de glifos da fonte mc-icons. Os valores são codepoints reservados
    (área privada) para a mc-icons.ttf futura; até a fonte existir, o DSIconLabel
    exibe um glifo provisório no lugar.
    """

    PRODUCTS     = "\ue000"   # grid 4 quadrados — nav Produtos
    DELIVERY     = "\ue001"   # caminhão        — nav Entregas
    SEARCH       = "\ue002"   # lupa            — botão Consultar
    SAVE         = "\ue003"   # disquete        — botão Salvar
    MONITOR      = "\ue004"   # tela            — empty state
    CHECK        = "\ue005"   # checkmark       — notice / sucesso
    CHECK_CIRCLE = "\ue006"   # check em círculo — banner de sucesso do formulário
    ALERT_CIRCLE = "\ue007"   # exclamação em círculo — banner de erro
    WARNING      = "\ue008"   # triângulo de alerta
    INFO         = "\ue009"   # informação
    CALENDAR     = "\ue00a"   # calendário      — date picker (filter bar)


class DSIconSize(IntEnum):
    SM = 13   # botões
    MD = 15   # nav items, notice, status
    LG = 36   # empty state


@dataclass(frozen=True)
class DSIconStyle:
    size:  int
    color: QColor | None = None   # None = herda cor do contexto (texto adjacente)
