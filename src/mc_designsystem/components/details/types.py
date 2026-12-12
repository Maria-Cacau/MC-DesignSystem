"""Tipos que descrevem as linhas do `DSDetailList`."""

from dataclasses import dataclass

from mc_designsystem.tokens import DSStatusType


@dataclass(frozen=True)
class DSDetailRow:
    """Linha do `DSDetailList`: rótulo, valor e, opcionalmente, o status que a marca.

    `status` desenha um ícone antes do rótulo: `SUCCESS` um visto, `ERROR` um X, na cor do status;
    outros tipos não desenham ícone. `mono` mostra o valor na fonte monoespaçada e `muted` o
    atenua.
    """

    label: str
    value: str = ""
    status: DSStatusType | None = None
    mono: bool = False
    muted: bool = False
