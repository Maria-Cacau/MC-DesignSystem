"""Scenarios of DSFontFamily and load_fonts (tokens/_fonts.py):

TestLoadFonts:
- Load fonts is idempotent
- Load fonts warns with font name on failure
- Load fonts skips system fonts

TestFontFamily:
- System fonts have no file
- Icon font file ships with the package
"""

import warnings

import pytest
from PyQt6.QtGui import QFontDatabase

from mc_designsystem._assets import read_asset
from mc_designsystem.tokens import (
    DSFontFamily,
    _fonts,
    load_fonts,
)
from tests.mocks import FontDatabaseMock, ReadAssetSpy
from tests.support.snapshot import warm_up_icon_font
from tests.support.values import ICON_FONT


@pytest.fixture(autouse=True)
def _rewarm_icon_font():
    """Registering the fonts again replaces the font engine; rasterize the glyphs again for later snapshots."""
    yield
    warm_up_icon_font()


class TestLoadFonts:
    def test_load_fonts_is_idempotent(self):
        # When
        with warnings.catch_warnings():
            warnings.simplefilter("error")
            load_fonts()
            load_fonts()
        # Then
        assert ICON_FONT in QFontDatabase.families()

    def test_load_fonts_warns_with_font_name_on_failure(self, monkeypatch):
        # Given
        monkeypatch.setattr(_fonts, "QFontDatabase", FontDatabaseMock)
        # When / Then
        with pytest.warns(RuntimeWarning, match=ICON_FONT):
            load_fonts()

    def test_load_fonts_skips_system_fonts(self, monkeypatch):
        # Given
        spy = ReadAssetSpy()
        monkeypatch.setattr(_fonts, "read_asset", spy)
        # When
        load_fonts()
        # Then
        assert spy.requested == [DSFontFamily.ICON.value.file]


class TestFontFamily:
    def test_system_fonts_have_no_file(self):
        # When / Then
        assert DSFontFamily.SANS.value.file is None
        assert DSFontFamily.MONO.value.file is None

    def test_icon_font_file_ships_with_the_package(self):
        # When / Then
        assert len(read_asset(DSFontFamily.ICON.value.file)) > 0
