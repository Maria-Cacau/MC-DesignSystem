from PyQt6.QtCore import Qt
from PyQt6.QtGui import QColor
from PyQt6.QtWidgets import QLabel

from mc_designsystem.tokens import DSIcon, DSIconSize, qss_color

from ._icon_paint import glyph, icon_font

_OBJECT_NAME = "DSIconLabel"


class DSIconLabel(QLabel):
    """Glifo de ícone como texto, na família mc-icons. Se a fonte não carregar, mostra um glifo provisório."""

    def __init__(
        self, icon: DSIcon, size: DSIconSize, color: QColor, parent=None
    ) -> None:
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
        self.setStyleSheet(f"#{_OBJECT_NAME} {{ color: {qss_color(color)}; }}")
