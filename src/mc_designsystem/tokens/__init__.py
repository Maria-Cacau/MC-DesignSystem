"""Tokens de design: cores, tipografia, ícones, layout, sombras e paleta por papel."""

from ._colors import COLORS, DSColorTokens, qss_color, with_alpha
from ._corner import DSCorner
from ._fonts import DSFontFamily, DSFontFamilyToken, load_fonts
from ._icons import DSIcon, DSIconSize, DSIconStyle
from ._layout import LAYOUT, DSLayoutTokens
from ._palette import DSPalette, DSPaletteRole
from ._shadows import DSShadowConfig, DSShadows
from ._status import DSStatusType
from ._text_styles import DSLabelStyle, DSTextStyle
from ._typography import TYPOGRAPHY, DSTypographyToken, DSTypographyTokens

__all__ = [
    "COLORS",
    "LAYOUT",
    "TYPOGRAPHY",
    "DSColorTokens",
    "DSCorner",
    "DSFontFamily",
    "DSFontFamilyToken",
    "DSIcon",
    "DSIconSize",
    "DSIconStyle",
    "DSLabelStyle",
    "DSLayoutTokens",
    "DSPalette",
    "DSPaletteRole",
    "DSShadowConfig",
    "DSShadows",
    "DSStatusType",
    "DSTextStyle",
    "DSTypographyToken",
    "DSTypographyTokens",
    "load_fonts",
    "qss_color",
    "with_alpha",
]
