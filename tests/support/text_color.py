"""Color a label paints its text with."""

from PyQt6.QtGui import QColor

from mc_designsystem.shared import DSTextColorable


def text_color(label: DSTextColorable) -> QColor:
    return label._text_color
