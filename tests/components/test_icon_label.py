from PyQt6.QtGui import QColor, QPixmap

from mc_designsystem.components import DSIconLabel, DSImage
from mc_designsystem.components.images._image_label import DSImageLabel
from mc_designsystem.tokens import COLORS, DSFontFamily, DSIcon, DSIconSize, qss_color

ICON_FONT = DSFontFamily.ICON.value.name
RED = QColor("#ff0000")


def test_icon_label_shows_real_glyph_in_icon_font(qtbot):
    label = DSIconLabel(DSIcon.SEARCH, DSIconSize.SM, COLORS.fg_default)
    qtbot.addWidget(label)
    assert label.text() == DSIcon.SEARCH.value
    assert label.font().family() == ICON_FONT


def test_icon_label_is_fixed_to_the_icon_size(qtbot):
    label = DSIconLabel(DSIcon.SEARCH, DSIconSize.MD, COLORS.fg_default)
    qtbot.addWidget(label)
    assert (label.width(), label.height()) == (DSIconSize.MD, DSIconSize.MD)


def test_set_icon_swaps_glyph(qtbot):
    label = DSIconLabel(DSIcon.SEARCH, DSIconSize.SM, COLORS.fg_default)
    qtbot.addWidget(label)
    label.set_icon(DSIcon.SAVE)
    assert label.text() == DSIcon.SAVE.value


def test_set_color_updates_stylesheet(qtbot):
    label = DSIconLabel(DSIcon.SEARCH, DSIconSize.SM, COLORS.fg_default)
    qtbot.addWidget(label)
    label.set_color(RED)
    assert qss_color(RED) in label.styleSheet()


def test_image_label_draws_icon_image_as_text(qtbot):
    label = DSImageLabel(
        DSImage.from_icon(DSIcon.CHECK), DSIconSize.MD, COLORS.fg_default
    )
    qtbot.addWidget(label)
    assert label.text() == DSIcon.CHECK.value
    assert label.font().family() == ICON_FONT


def test_image_label_draws_pixmap_image_as_pixmap(qtbot):
    pixmap = QPixmap(20, 20)
    pixmap.fill(RED)
    label = DSImageLabel(DSImage.from_pixmap(pixmap), DSIconSize.MD, COLORS.fg_default)
    qtbot.addWidget(label)
    assert label.text() == ""
    assert not label.pixmap().isNull()


def test_image_label_explicit_icon_size_and_color_win_over_defaults(qtbot):
    label = DSImageLabel(
        DSImage.from_icon(DSIcon.CHECK, 24, RED), DSIconSize.MD, COLORS.fg_default
    )
    qtbot.addWidget(label)
    assert label.width() == 24
    assert qss_color(RED) in label.styleSheet()


def test_image_label_explicit_color_survives_set_color(qtbot):
    label = DSImageLabel(
        DSImage.from_icon(DSIcon.CHECK, 24, RED), DSIconSize.MD, COLORS.fg_default
    )
    qtbot.addWidget(label)
    label.set_color(COLORS.fg_muted)
    assert qss_color(RED) in label.styleSheet()


def test_image_label_default_color_follows_set_color_without_explicit_one(qtbot):
    label = DSImageLabel(
        DSImage.from_icon(DSIcon.CHECK), DSIconSize.MD, COLORS.fg_default
    )
    qtbot.addWidget(label)
    label.set_color(RED)
    assert qss_color(RED) in label.styleSheet()
