import warnings
from dataclasses import dataclass
from enum import Enum

from PyQt6.QtCore import QByteArray
from PyQt6.QtGui import QFontDatabase

from mc_designsystem._assets import read_asset


@dataclass(frozen=True)
class DSFontFamilyToken:
    name: str
    file: str | None  # None se a fonte for do sistema; senão, caminho dentro de assets/


class DSFontFamily(Enum):
    SANS = DSFontFamilyToken("Segoe UI Variable", None)
    MONO = DSFontFamilyToken("Cascadia Code", None)
    ICON = DSFontFamilyToken("mc-icons", "fonts/mc-icons.ttf")


def load_fonts() -> None:
    """Registra as fontes customizadas do DS na aplicação. Chamar uma vez no boot, depois de criar a QApplication."""
    for family in DSFontFamily:
        token = family.value
        if token.file is None:
            continue
        if (
            QFontDatabase.addApplicationFontFromData(QByteArray(read_asset(token.file)))
            == -1
        ):
            warnings.warn(
                f"Could not load font '{token.name}' ({token.file})",
                RuntimeWarning,
                stacklevel=2,
            )
