from PyQt6.QtGui import QFontDatabase

from mc_designsystem.tokens import DSFontFamily, load_fonts


def test_load_fonts_registers_icon_font(qapp):
    load_fonts()
    assert DSFontFamily.ICON.value.name in QFontDatabase.families()
