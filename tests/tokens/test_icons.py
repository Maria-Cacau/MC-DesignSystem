import warnings

import pytest
from PyQt6.QtGui import QColor, QFont, QFontDatabase, QFontMetrics, QRawFont

from mc_designsystem._assets import read_asset
from mc_designsystem.components import DSImage
from mc_designsystem.tokens import (
    DSFontFamily,
    DSIcon,
    DSIconSize,
    _fonts,
    load_fonts,
)

ICON_FONT = DSFontFamily.ICON.value.name
icons = pytest.mark.parametrize("icon", list(DSIcon), ids=lambda i: i.name)


def test_load_fonts_registers_icon_font():
    load_fonts()
    assert ICON_FONT in QFontDatabase.families()


def test_load_fonts_is_idempotent():
    with warnings.catch_warnings():
        warnings.simplefilter("error")
        load_fonts()
        load_fonts()
    assert ICON_FONT in QFontDatabase.families()


def test_load_fonts_warns_with_font_name_on_failure(monkeypatch):
    class FailingDatabase:
        @staticmethod
        def addApplicationFontFromData(_data):
            return -1

    monkeypatch.setattr(_fonts, "QFontDatabase", FailingDatabase)
    with pytest.warns(RuntimeWarning, match=ICON_FONT):
        load_fonts()


def test_load_fonts_skips_system_fonts(monkeypatch):
    requested = []

    def spy(path):
        requested.append(path)
        return read_asset(path)

    monkeypatch.setattr(_fonts, "read_asset", spy)
    load_fonts()
    assert requested == [DSFontFamily.ICON.value.file]


def test_system_fonts_have_no_file():
    assert DSFontFamily.SANS.value.file is None
    assert DSFontFamily.MONO.value.file is None


def test_icon_font_file_ships_with_the_package():
    assert len(read_asset(DSFontFamily.ICON.value.file)) > 0


def test_codepoints_are_unique():
    codepoints = [ord(i.value) for i in DSIcon]
    assert len(codepoints) == len(set(codepoints))


@icons
def test_codepoint_is_in_private_use_area(icon):
    assert 0xE000 <= ord(icon.value) <= 0xF8FF


@icons
def test_name_is_upper_snake_case(icon):
    assert icon.name == icon.name.upper()


@icons
def test_icon_is_in_the_font_metrics(icon):
    assert QFontMetrics(QFont(ICON_FONT)).inFontUcs4(ord(icon.value))


@icons
def test_icon_glyph_is_supported_by_the_raw_font(icon):
    assert QRawFont.fromFont(QFont(ICON_FONT)).supportsCharacter(ord(icon.value))


def test_raw_font_rejects_unmapped_codepoint():
    assert not QRawFont.fromFont(QFont(ICON_FONT)).supportsCharacter(0xE100)


@icons
def test_icon_renders_at_least_one_visible_pixel(icon):
    image = DSImage.from_icon(icon).resolved(16, QColor("black")).image
    pixels = (
        image.pixelColor(x, y)
        for x in range(image.width())
        for y in range(image.height())
    )
    assert any(pixel.alpha() > 0 for pixel in pixels)


def test_icon_sizes():
    assert [s.value for s in DSIconSize] == [13, 15, 36]
    assert [s.name for s in DSIconSize] == ["SM", "MD", "LG"]
