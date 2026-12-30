"""Tipos compartilhados entre os componentes."""

from collections.abc import Hashable
from dataclasses import dataclass, field
from enum import Enum


class DSSizeMode(Enum):
    """Regra de tamanho de um componente, na largura ou na altura.

    `FIT` ajusta ao conteúdo, `FILL` ocupa o espaço disponível e `FIXED` usa um tamanho fixo.
    """

    FIT = "fit"
    FILL = "fill"
    FIXED = "fixed"


@dataclass(frozen=True)
class DSOption:
    """Opção de um componente de seleção, identificada por `key`.

    Igualdade e hash usam apenas a `key`. `text` é o rótulo exibido e `enabled=False` bloqueia a
    escolha. Hoje só o select mostra `code`: junto ao texto, e ele também entra na busca. `trailing`
    aparece no fim da linha, só na lista de busca do select, e não entra na busca.
    """

    key: Hashable
    text: str = field(compare=False)
    enabled: bool = field(default=True, compare=False)
    code: str | None = field(default=None, compare=False)
    trailing: str | None = field(default=None, compare=False)
