"""Tokens de layout: escala de espaçamento e raios de borda."""

from dataclasses import dataclass


@dataclass(frozen=True)
class DSLayoutTokens:
    """Escala de espaçamento (`space*`) e raios de borda (`radius*`), em px.

    O número no nome é o valor; `radiusPill` arredonda as pontas por inteiro, qualquer que seja a
    altura. `LAYOUT` é a instância única.
    """

    # ── Espaçamento ──────────────────────────────────────────────────────────
    space4: int = 4
    space8: int = 8
    space10: int = 10
    space12: int = 12
    space14: int = 14
    space16: int = 16
    space20: int = 20
    space24: int = 24
    space32: int = 32

    # ── Border radius ────────────────────────────────────────────────────────
    radius4: int = 4  # inputs, buttons, tags de modal
    radius6: int = 6  # nav items
    radius8: int = 8  # cards, tables, filter bar, tabs, notice, empty state
    radius12: int = 12  # window chrome
    radiusPill: int = 9999  # noqa: N815  # nome público do token; badges


LAYOUT = DSLayoutTokens()
