from collections.abc import Hashable
from dataclasses import dataclass, field
from enum import Enum


class DSSizeMode(Enum):
    FIT   = "fit"
    FILL  = "fill"
    FIXED = "fixed"


@dataclass(frozen=True)
class DSOption:
    """Opção de um componente de seleção. Igualdade e hash usam apenas a `key`."""

    key:     Hashable
    text:    str = field(compare=False)
    enabled: bool = field(default=True, compare=False)
