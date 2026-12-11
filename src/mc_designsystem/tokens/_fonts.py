from dataclasses import dataclass
from enum import Enum

from PyQt6.QtGui import QFontDatabase

from maria_cacau import asset


@dataclass(frozen=True)
class DSFontFamilyToken:
    name: str
    file: str | None  # None se a fonte for do sistema


class DSFontFamily(Enum):
    SANS = DSFontFamilyToken("Segoe UI Variable", asset("fonts/SegoeUIVariable.ttf"))
    MONO = DSFontFamilyToken("Cascadia Code",      asset("fonts/CascadiaCode.ttf"))
    ICON = DSFontFamilyToken("mc-icons",           asset("fonts/mc-icons.ttf"))


def load_fonts() -> None:
    """Registra as fontes customizadas do DS na aplicação. Chamar uma vez no boot."""
    [QFontDatabase.addApplicationFont(f.value.file) for f in DSFontFamily if f.value.file]
