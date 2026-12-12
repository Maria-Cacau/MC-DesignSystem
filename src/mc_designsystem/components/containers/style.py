"""Variantes de fundo do `DSContainer`."""

from enum import Enum


class DSContainerStyle(Enum):
    """Variante de fundo do container; a cor sai da `DSPalette` do componente.

    `PLAIN` usa a superfície, `SOFT` a superfície sutil e `TRANSPARENT` não pinta fundo.
    """

    PLAIN = "plain"
    SOFT = "soft"
    TRANSPARENT = "transparent"
