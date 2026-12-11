from dataclasses import dataclass


@dataclass(frozen=True)
class DSLayoutTokens:
    # ── Espaçamento (px) — escala 4pt ────────────────────────────────────────
    space4:  int = 4
    space8:  int = 8
    space10: int = 10
    space12: int = 12
    space14: int = 14
    space16: int = 16
    space20: int = 20
    space24: int = 24
    space32: int = 32

    # ── Border radius (px) ───────────────────────────────────────────────────
    radius4:    int = 4     # inputs, buttons, tags de modal
    radius6:    int = 6     # nav items
    radius8:    int = 8     # cards, tables, filter bar, tabs, notice, empty state
    radius12:   int = 12    # window chrome
    radiusPill: int = 9999  # badges — pill visual independente do tamanho


LAYOUT = DSLayoutTokens()
