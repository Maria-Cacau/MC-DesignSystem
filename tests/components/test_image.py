import pytest
from PyQt6.QtCore import QBuffer, QIODevice, QSize
from PyQt6.QtGui import QColor, QIcon, QImage, QPixmap

from mc_designsystem.components import DSImage
from mc_designsystem.tokens import DSIcon

BLACK = QColor("black")
RED = QColor("#ff0000")
BLUE = QColor("#0000ff")


def ink(image: QImage) -> int:
    return sum(
        1
        for x in range(image.width())
        for y in range(image.height())
        if image.pixelColor(x, y).alpha() > 0
    )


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


def test_empty_image(qapp):
    empty = DSImage()
    assert not empty.has_image
    assert empty.pixmap is None
    assert empty.image is None
    assert isinstance(empty.icon, QIcon)
    assert empty.icon.isNull()


def test_from_icon_builds_high_dpi_pixmap_with_ink(search):
    pixmap = search.pixmap
    assert isinstance(pixmap, QPixmap)
    assert search.has_image
    assert pixmap.devicePixelRatio() == 2
    assert (pixmap.width(), pixmap.height()) == (32, 32)
    assert ink(search.image) > 0


def test_from_icon_exposes_icon_and_image(search):
    assert not search.icon.isNull()
    assert search.image.width() == 32


def test_different_icons_render_differently(search):
    assert DSImage.from_icon(DSIcon.CHECK, 16, BLACK).image != search.image


def test_offset_y_moves_the_glyph(search):
    shifted = DSImage.from_icon(DSIcon.SEARCH, 16, BLACK, 0.5)
    assert shifted.image != search.image


def test_icon_without_size_or_color_is_pending():
    bare = DSImage.from_icon(DSIcon.SEARCH)
    assert bare.is_icon
    assert bare.icon_glyph is DSIcon.SEARCH
    assert bare.icon_size is None
    assert bare.icon_color is None


def test_icon_without_size_or_color_cannot_build_pixmap():
    with pytest.raises(ValueError):
        _ = DSImage.from_icon(DSIcon.SEARCH).pixmap


def test_resolved_fills_missing_size_and_color():
    resolved = DSImage.from_icon(DSIcon.SEARCH).resolved(16, RED)
    assert resolved.icon_size == 16
    assert resolved.icon_color == RED
    assert resolved.pixmap is not None


def test_resolved_keeps_explicit_values():
    resolved = DSImage.from_icon(DSIcon.SEARCH, 24, BLUE).resolved(16, RED)
    assert resolved.icon_size == 24
    assert resolved.icon_color == BLUE


def test_resolved_on_non_icon_returns_same_instance(source):
    image = DSImage.from_pixmap(source)
    assert image.resolved(16, RED) is image


def test_non_icon_image_has_no_glyph(source):
    image = DSImage.from_pixmap(source)
    assert not image.is_icon
    assert image.icon_glyph is None
    assert image.icon_offset_y == 0.0


def test_tinted_returns_new_instance_with_only_tint_color(search):
    tinted = search.tinted(RED)
    image = tinted.image
    colors = {
        image.pixelColor(x, y).getRgb()[:3]
        for x in range(image.width())
        for y in range(image.height())
        if image.pixelColor(x, y).alpha() > 0
    }
    assert tinted is not search
    assert colors == {(255, 0, 0)}


def test_tinted_keeps_alpha_shape_and_original(search):
    original_image = search.image
    tinted = search.tinted(RED)
    assert ink(tinted.image) == ink(original_image)
    assert search.image == original_image


def test_from_file_loads_pixmap(png_path, source):
    image = DSImage.from_file(png_path)
    assert image.has_image
    assert image.image == source.toImage()


def test_from_file_missing_path_has_no_image(qapp):
    assert not DSImage.from_file("/nonexistent.png").has_image


def test_from_bytes_loads_png(source):
    buffer = QBuffer()
    buffer.open(QIODevice.OpenModeFlag.WriteOnly)
    source.save(buffer, "PNG")
    assert DSImage.from_bytes(bytes(buffer.data())).image == source.toImage()


def test_from_bytes_with_garbage_has_no_image(qapp):
    assert not DSImage.from_bytes(b"not an image").has_image


def test_from_pixmap_wraps_pixmap(source):
    assert DSImage.from_pixmap(source).pixmap.size() == QSize(40, 20)


def test_sized_keeps_aspect_ratio_in_double_density(source):
    pixmap = DSImage.from_pixmap(source).sized(20, 20).pixmap
    assert (pixmap.width(), pixmap.height()) == (40, 20)
    assert pixmap.devicePixelRatio() == 2


def test_sized_without_aspect_fills_the_box(source):
    pixmap = DSImage.from_pixmap(source).sized(20, 20, keep_aspect=False).pixmap
    assert (pixmap.width(), pixmap.height()) == (40, 40)
    assert pixmap.deviceIndependentSize().toSize() == QSize(20, 20)


def test_sized_file_loaded_at_one_x_comes_out_at_two_x(png_path):
    pixmap = DSImage.from_file(png_path).sized(20, 10).pixmap
    assert pixmap.devicePixelRatio() == 2


def test_sized_then_tinted_chain(source):
    assert DSImage.from_pixmap(source).sized(10, 10).tinted(BLACK).has_image


def test_pixmap_is_cached(search):
    first = search.pixmap
    assert search.pixmap is first


def test_sized_returns_new_instance_without_touching_cache(search):
    cached = search.pixmap
    resized = search.sized(8, 8)
    assert resized is not search
    assert resized.pixmap is not cached
    assert search.pixmap is cached


def test_clear_removes_image(search):
    search.clear()
    assert not search.has_image
    assert search.pixmap is None
    assert search.icon.isNull()
