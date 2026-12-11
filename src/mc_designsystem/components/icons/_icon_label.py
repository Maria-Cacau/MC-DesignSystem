from PyQt6.QtCore import Qt
from PyQt6.QtGui import QColor
from PyQt6.QtWidgets import QLabel

from maria_cacau.design_system.v6.tokens import DSIcon, DSIconSize

from ._icon_paint import glyph, icon_font

_OBJECT_NAME = "DSIconLabel"


class DSIconLabel(QLabel):
    """Glifo de ícone como texto, na família mc-icons. Se a fonte não carregar, mostra um glifo provisório."""

    def __init__(self, icon: DSIcon, size: DSIconSize, color: QColor, parent=None) -> None:
        super().__init__(glyph(icon), parent)
        self.setObjectName(_OBJECT_NAME)
        self.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.setFont(icon_font(size))
        self.setFixedSize(int(size), int(size))
        self.setContentsMargins(0, 0, 0, 0)
        self.set_color(color)

    def set_icon(self, icon: DSIcon) -> None:
        self.setText(glyph(icon))

    def set_color(self, color: QColor) -> None:
        # Escopo por objectName: QLabel herda de QFrame e o seletor de tipo cascateia.
        self.setStyleSheet(f"#{_OBJECT_NAME} {{ color: {color.name()}; }}")
