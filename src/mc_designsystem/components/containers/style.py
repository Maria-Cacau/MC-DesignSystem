from enum import Enum

from PyQt6.QtCore import Qt
from PyQt6.QtGui import QColor

from maria_cacau.design_system.v6.tokens import COLORS


class DSContainerStyle(Enum):
    PLAIN = "plain"
    SOFT  = "soft"
    TRANSPARENT = "transparent"

    @property
    def background(self) -> QColor:
        match self:
            case DSContainerStyle.PLAIN:
                return COLORS.bg_surface
            case DSContainerStyle.SOFT:
                return COLORS.bg_surface_subtle
            case DSContainerStyle.TRANSPARENT:
                return QColor(Qt.GlobalColor.transparent)
