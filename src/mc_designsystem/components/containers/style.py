from enum import Enum


class DSContainerStyle(Enum):
    """Variante de fundo do container; a cor sai da `DSPalette` do componente."""

    PLAIN = "plain"
    SOFT  = "soft"
    TRANSPARENT = "transparent"
