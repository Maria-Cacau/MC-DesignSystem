"""Famílias de fonte do design system e o registro das fontes empacotadas."""

import warnings
from dataclasses import dataclass
from enum import Enum

from PyQt6.QtCore import QByteArray
from PyQt6.QtGui import QFontDatabase

from mc_designsystem._assets import read_asset


@dataclass(frozen=True)
class DSFontFamilyToken:
    """Nome de uma família de fonte e, se for empacotada, o arquivo dentro de `assets/`."""

    name: str
    file: str | None


class DSFontFamily(Enum):
    """Famílias de fonte do DS: `SANS` e `MONO` vêm do sistema; `ICON` é a fonte de glifos `mc-icons`."""

    SANS = DSFontFamilyToken("Segoe UI Variable", None)
    MONO = DSFontFamilyToken("Cascadia Code", None)
    ICON = DSFontFamilyToken("mc-icons", "fonts/mc-icons.ttf")


def load_fonts() -> None:
    """Registra as fontes empacotadas do DS na aplicação.

    Chamar uma vez no boot, depois de criar a `QApplication`. Emite `RuntimeWarning` para a fonte que
    não carregar.
    """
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
