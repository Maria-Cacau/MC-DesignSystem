"""Scenarios of DSIcon (tokens/_icons.py):

- Codepoints are unique
- Codepoint is in private use area
- Name is upper snake case
- Icon glyph is supported by the raw font
- Raw font rejects unmapped codepoint
- Icon renders at least one visible pixel
"""

import pytest
from PyQt6.QtGui import QColor, QFont, QRawFont

from mc_designsystem.components import DSImage
from mc_designsystem.tokens import (
    DSIcon,
)
from tests.helpers.values import ICON_FONT

icons = pytest.mark.parametrize("icon", list(DSIcon), ids=lambda i: i.name)


class TestIcon:
    def test_codepoints_are_unique(self):
        # When
        codepoints = [ord(i.value) for i in DSIcon]
        # Then
        assert len(codepoints) == len(set(codepoints))

    @icons
    def test_codepoint_is_in_private_use_area(self, icon):
        # When / Then
        assert 0xE000 <= ord(icon.value) <= 0xF8FF

    @icons
    def test_name_is_upper_snake_case(self, icon):
        # When / Then
        assert icon.name == icon.name.upper()

    @icons
    def test_icon_glyph_is_supported_by_the_raw_font(self, icon):
        # When / Then
        assert QRawFont.fromFont(QFont(ICON_FONT)).supportsCharacter(ord(icon.value))

    def test_raw_font_rejects_unmapped_codepoint(self):
        # When / Then
        assert not QRawFont.fromFont(QFont(ICON_FONT)).supportsCharacter(0xE100)

    @icons
    def test_icon_renders_at_least_one_visible_pixel(self, icon):
        # Given
        image = DSImage.from_icon(icon).resolved(16, QColor("black")).image
        # When
        pixels = (
            image.pixelColor(x, y)
            for x in range(image.width())
            for y in range(image.height())
        )
        # Then
        assert any(pixel.alpha() > 0 for pixel in pixels)
