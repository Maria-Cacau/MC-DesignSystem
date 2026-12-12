"""Scenarios of _assets.py:

- Loading the fonts registers the icon font family
- Reading a packaged asset returns its bytes
- Reading a missing asset raises
"""

import pytest
from PyQt6.QtGui import QFontDatabase

from mc_designsystem._assets import read_asset
from mc_designsystem.tokens import DSFontFamily, load_fonts


class TestAssets:
    def test_load_fonts_registers_icon_font(self, qapp):
        # When
        load_fonts()
        # Then
        assert DSFontFamily.ICON.value.name in QFontDatabase.families()

    def test_read_asset_returns_packaged_bytes(self):
        # When
        data = read_asset(DSFontFamily.ICON.value.file)
        # Then
        assert isinstance(data, bytes)
        assert data

    def test_read_asset_missing_file_raises(self):
        # When / Then
        with pytest.raises(FileNotFoundError):
            read_asset("missing.bin")
