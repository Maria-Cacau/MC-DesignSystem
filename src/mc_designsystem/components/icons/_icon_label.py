from PyQt6.QtCore import Qt
from PyQt6.QtGui import QColor, QFont, QFontDatabase
from PyQt6.QtWidgets import QLabel

from maria_cacau.design_system.v6.tokens import DSIcon, DSIconSize

_OBJECT_NAME = "DSIconLabel"
_FONT_FAMILY = "mc-icons"
_PLACEHOLDER_GLYPH = "⊠"


def _glyph(icon: DSIcon) -> str:
    # Sem a icon font carregada, os codepoints reservados não renderizam: mostra o placeholder.
    if _FONT_FAMILY in QFontDatabase.families():
        return icon.value
    return _PLACEHOLDER_GLYPH


class DSIconLabel(QLabel):
    """Glifo de ícone como texto. Único ponto a mudar quando a icon font existir (família da fonte)."""

    def __init__(self, icon: DSIcon, size: DSIconSize, color: QColor, parent=None) -> None:
        super().__init__(_glyph(icon), parent)
        self.setObjectName(_OBJECT_NAME)
        self.setAlignment(Qt.AlignmentFlag.AlignCenter)

        font = QFont(_FONT_FAMILY)
        font.setPixelSize(int(size))
        self.setFont(font)
        self.set_color(color)

    def set_icon(self, icon: DSIcon) -> None:
        self.setText(_glyph(icon))

    def set_color(self, color: QColor) -> None:
        # Escopo por objectName: QLabel herda de QFrame e o seletor de tipo cascateia.
        self.setStyleSheet(f"#{_OBJECT_NAME} {{ color: {color.name()}; }}")
