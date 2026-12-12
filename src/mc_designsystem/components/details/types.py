"""Tipos que descrevem as linhas do `DSDetailList`."""

from dataclasses import dataclass

from mc_designsystem.tokens import DSLabelStyle, DSStatusType


@dataclass(frozen=True)
class DSDetailRow:
    """Linha do `DSDetailList`: rótulo, valor e, opcionalmente, o status que a marca.

    `status` desenha um ícone antes do rótulo: `SUCCESS` um visto, `ERROR` um X, na cor do status;
    outros tipos não desenham ícone. `value_style` define a fonte e a cor do valor (por exemplo,
    `DSLabelStyle.mono` para números e `DSLabelStyle.body_muted` para valores atenuados).
    """

    label: str
    value: str = ""
    status: DSStatusType | None = None
    value_style: DSLabelStyle = DSLabelStyle.body
