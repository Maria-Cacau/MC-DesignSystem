"""Tipos dos componentes de feedback."""

from collections.abc import Hashable
from dataclasses import dataclass, field


@dataclass(frozen=True)
class DSNoticeLink:
    """Link de um `DSNotice`, identificado por `key`.

    Igualdade e hash usam apenas a `key`, emitida no clique; `text` é o nome exibido.
    """

    key: Hashable
    text: str = field(compare=False)
