"""Peças usadas por mais de um componente."""

from .read_only import DSReadOnly
from .roundable import DSRoundable
from .text_color import DSColoredLabel, DSTextColorable

__all__ = ["DSColoredLabel", "DSReadOnly", "DSRoundable", "DSTextColorable"]
