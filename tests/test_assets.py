import pytest
from PyQt6.QtGui import QFontDatabase

from mc_designsystem._assets import read_asset
from mc_designsystem.components import DSImage, DSImageAsset
from mc_designsystem.tokens import DSFontFamily, load_fonts


def test_load_fonts_registers_icon_font(qapp):
    load_fonts()
    assert DSFontFamily.ICON.value.name in QFontDatabase.families()


@pytest.mark.parametrize("asset", list(DSImageAsset))
def test_image_assets_ship_in_package(asset):
    assert read_asset(asset.value)


def test_image_from_asset(qapp):
    image = DSImage.from_asset(DSImageAsset.LOGO)
    assert image.has_image and image.pixmap.width() > 0
