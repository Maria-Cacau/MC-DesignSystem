"""Scenarios of DSImage (components/images/image.py):

TestImageBuild:
- Empty image
- From icon builds high dpi pixmap with ink
- From icon exposes icon and image
- Different icons render differently
- Offset y moves the glyph

TestImageResolved:
- Icon without size or color is pending
- Icon without size or color cannot build pixmap
- Resolved fills missing size and color
- Resolved keeps explicit values
- Resolved on non icon returns same instance
- Non icon image has no glyph

TestImageTinted:
- Tinted returns new instance with only tint color
- Tinted keeps alpha shape and original

TestImageSources:
- From file loads pixmap
- From file missing path has no image
- From bytes loads png
- From bytes with garbage has no image
- From pixmap wraps pixmap

TestImageSized:
- Sized keeps aspect ratio in double density
- Sized without aspect fills the box
- Sized file loaded at one x comes out at two x
- Sized then tinted chain

TestImagePadded:
- Padded adds transparent space on the right
- Padded scales the space by the pixel ratio
- Padded returns new instance keeping the source
- Padded zero keeps the pixmap size

TestImageBlank:
- Blank is a transparent pixmap of the given size
- Blank exposes an icon

TestImageCache:
- Pixmap is cached
- Sized returns new instance without touching cache
- Clear removes image
"""

import pytest
from PyQt6.QtCore import QBuffer, QIODevice, QSize
from PyQt6.QtGui import QColor, QIcon, QPixmap

from mc_designsystem.components import DSImage
from mc_designsystem.tokens import DSIcon
from tests.support.pixels import ink
from tests.support.values import RED

BLACK = QColor("black")


PURE_BLUE = QColor("#0000ff")


@pytest.fixture
def source():
    pixmap = QPixmap(40, 20)
    pixmap.fill(RED)
    return pixmap


@pytest.fixture
def search():
    return DSImage.from_icon(DSIcon.SEARCH, 16, BLACK)


@pytest.fixture
def png_path(tmp_path, source):
    path = tmp_path / "source.png"
    source.save(str(path), "PNG")
    return str(path)


class TestImageBuild:
    def test_empty_image(self, qapp):
        # Given
        empty = DSImage()
        # When / Then
        assert not empty.has_image
        assert empty.pixmap is None
        assert empty.image is None
        assert isinstance(empty.icon, QIcon)
        assert empty.icon.isNull()

    def test_from_icon_builds_high_dpi_pixmap_with_ink(self, search):
        # Given
        pixmap = search.pixmap
        # When / Then
        assert isinstance(pixmap, QPixmap)
        assert search.has_image
        assert pixmap.devicePixelRatio() == 2
        assert (pixmap.width(), pixmap.height()) == (32, 32)
        assert ink(search.image) > 0

    def test_from_icon_exposes_icon_and_image(self, search):
        # When / Then
        assert not search.icon.isNull()
        assert search.image.width() == 32

    def test_different_icons_render_differently(self, search):
        # When / Then
        assert DSImage.from_icon(DSIcon.CHECK, 16, BLACK).image != search.image

    def test_offset_y_moves_the_glyph(self, search):
        # When
        shifted = DSImage.from_icon(DSIcon.SEARCH, 16, BLACK, 0.5)
        # Then
        assert shifted.image != search.image


class TestImageResolved:
    def test_icon_without_size_or_color_is_pending(self):
        # When
        bare = DSImage.from_icon(DSIcon.SEARCH)
        # Then
        assert bare.is_icon
        assert bare.icon_glyph is DSIcon.SEARCH
        assert bare.icon_size is None
        assert bare.icon_color is None

    def test_icon_without_size_or_color_cannot_build_pixmap(self):
        # When / Then
        with pytest.raises(ValueError):
            _ = DSImage.from_icon(DSIcon.SEARCH).pixmap

    def test_resolved_fills_missing_size_and_color(self):
        # When
        resolved = DSImage.from_icon(DSIcon.SEARCH).resolved(16, RED)
        # Then
        assert resolved.icon_size == 16
        assert resolved.icon_color == RED
        assert resolved.pixmap is not None

    def test_resolved_keeps_explicit_values(self):
        # When
        resolved = DSImage.from_icon(DSIcon.SEARCH, 24, PURE_BLUE).resolved(16, RED)
        # Then
        assert resolved.icon_size == 24
        assert resolved.icon_color == PURE_BLUE

    def test_resolved_on_non_icon_returns_same_instance(self, source):
        # When
        image = DSImage.from_pixmap(source)
        # Then
        assert image.resolved(16, RED) is image

    def test_non_icon_image_has_no_glyph(self, source):
        # When
        image = DSImage.from_pixmap(source)
        # Then
        assert not image.is_icon
        assert image.icon_glyph is None
        assert image.icon_offset_y == 0.0


class TestImageTinted:
    def test_tinted_returns_new_instance_with_only_tint_color(self, search):
        # Given
        tinted = search.tinted(RED)
        image = tinted.image
        # When
        colors = {
            image.pixelColor(x, y).getRgb()[:3]
            for x in range(image.width())
            for y in range(image.height())
            if image.pixelColor(x, y).alpha() > 0
        }
        # Then
        assert tinted is not search
        assert colors == {(255, 0, 0)}

    def test_tinted_keeps_alpha_shape_and_original(self, search):
        # Given
        original_image = search.image
        # When
        tinted = search.tinted(RED)
        # Then
        assert ink(tinted.image) == ink(original_image)
        assert search.image == original_image


class TestImageSources:
    def test_from_file_loads_pixmap(self, png_path, source):
        # When
        image = DSImage.from_file(png_path)
        # Then
        assert image.has_image
        assert image.image == source.toImage()

    def test_from_file_missing_path_has_no_image(self, qapp):
        # When / Then
        assert not DSImage.from_file("/nonexistent.png").has_image

    def test_from_bytes_loads_png(self, source):
        # Given
        buffer = QBuffer()
        buffer.open(QIODevice.OpenModeFlag.WriteOnly)
        source.save(buffer, "PNG")
        # When
        image = DSImage.from_bytes(bytes(buffer.data()))
        # Then
        assert image.image == source.toImage()

    def test_from_bytes_with_garbage_has_no_image(self, qapp):
        # When / Then
        assert not DSImage.from_bytes(b"not an image").has_image

    def test_from_pixmap_wraps_pixmap(self, source):
        # When / Then
        assert DSImage.from_pixmap(source).pixmap.size() == QSize(40, 20)


class TestImageSized:
    def test_sized_keeps_aspect_ratio_in_double_density(self, source):
        # When
        pixmap = DSImage.from_pixmap(source).sized(20, 20).pixmap
        # Then
        assert (pixmap.width(), pixmap.height()) == (40, 20)
        assert pixmap.devicePixelRatio() == 2

    def test_sized_without_aspect_fills_the_box(self, source):
        # When
        pixmap = DSImage.from_pixmap(source).sized(20, 20, keep_aspect=False).pixmap
        # Then
        assert (pixmap.width(), pixmap.height()) == (40, 40)
        assert pixmap.deviceIndependentSize().toSize() == QSize(20, 20)

    def test_sized_file_loaded_at_one_x_comes_out_at_two_x(self, png_path):
        # When
        pixmap = DSImage.from_file(png_path).sized(20, 10).pixmap
        # Then
        assert pixmap.devicePixelRatio() == 2

    def test_sized_then_tinted_chain(self, source):
        # When / Then
        assert DSImage.from_pixmap(source).sized(10, 10).tinted(BLACK).has_image


class TestImagePadded:
    def test_padded_adds_transparent_space_on_the_right(self, source):
        # When
        pixmap = DSImage.from_pixmap(source).padded(right=10).pixmap
        # Then
        assert pixmap.width() == 50
        assert pixmap.toImage().pixelColor(45, 5).alpha() == 0
        assert pixmap.toImage().pixelColor(5, 5) == RED

    def test_padded_scales_the_space_by_the_pixel_ratio(self, source):
        # When
        pixmap = DSImage.from_pixmap(source).sized(20, 10).padded(right=4).pixmap
        # Then
        assert pixmap.devicePixelRatio() == 2
        assert pixmap.width() == 40 + 8

    def test_padded_returns_new_instance_keeping_the_source(self, source):
        # Given
        image = DSImage.from_pixmap(source)
        # When
        padded = image.padded(right=10)
        # Then
        assert padded is not image
        assert image.pixmap.width() == 40

    def test_padded_zero_keeps_the_pixmap_size(self, source):
        # When
        pixmap = DSImage.from_pixmap(source).padded().pixmap
        # Then
        assert pixmap.width() == 40


class TestImageBlank:
    def test_blank_is_a_transparent_pixmap_of_the_given_size(self):
        # When
        pixmap = DSImage.blank(12, 8).pixmap
        # Then
        assert (pixmap.width(), pixmap.height()) == (12, 8)
        assert pixmap.toImage().pixelColor(3, 3).alpha() == 0

    def test_blank_exposes_an_icon(self):
        # When / Then
        assert not DSImage.blank(12, 8).icon.isNull()


class TestImageCache:
    def test_pixmap_is_cached(self, search):
        # Given
        first = search.pixmap
        # When / Then
        assert search.pixmap is first

    def test_sized_returns_new_instance_without_touching_cache(self, search):
        # Given
        cached = search.pixmap
        # When
        resized = search.sized(8, 8)
        # Then
        assert resized is not search
        assert resized.pixmap is not cached
        assert search.pixmap is cached

    def test_clear_removes_image(self, search):
        # When
        search.clear()
        # Then
        assert not search.has_image
        assert search.pixmap is None
        assert search.icon.isNull()
