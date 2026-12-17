"""Níveis de arredondamento dos cantos."""

from enum import Enum

from ._layout import LAYOUT


class DSCorner(Enum):
    """Arredondamento dos cantos de um componente.

    `SQUARE` é reto, `ROUNDED` suave e `PILL` arredonda as pontas inteiras, qualquer que seja a
    altura. Para outro valor, o componente oferece `set_radius`.
    """

    SQUARE = "square"
    ROUNDED = "rounded"
    PILL = "pill"

    @property
    def radius(self) -> int:
        """Raio em px."""
        match self:
            case DSCorner.SQUARE:
                return 0
            case DSCorner.ROUNDED:
                return LAYOUT.radius4
            case _:
                return LAYOUT.radiusPill
