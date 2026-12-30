"""Scenarios of DSImageLabel (components/images/_image_label.py):

- Image label draws icon image as text
- Image label draws pixmap image as pixmap
- Image label explicit icon size and color win over defaults
- Image label explicit color survives set color
- Image label default color follows set color without explicit one
"""

from PyQt6.QtGui import QPixmap

from mc_designsystem.components import DSImage
from mc_designsystem.components.images._image_label import DSImageLabel
from mc_designsystem.tokens import COLORS, DSIcon, DSIconSize
from tests.support.text_color import text_color
from tests.support.values import ICON_FONT, RED


class TestImageLabel:
    def test_image_label_draws_icon_image_as_text(self, qtbot):
        # Given
        label = DSImageLabel(
            DSImage.from_icon(DSIcon.CHECK), DSIconSize.MD, COLORS.fg_default
        )
        qtbot.addWidget(label)
        # When / Then
        assert label.text() == DSIcon.CHECK.value
        assert label.font().family() == ICON_FONT

    def test_image_label_draws_pixmap_image_as_pixmap(self, qtbot):
        # Given
        pixmap = QPixmap(20, 20)
        # When
        pixmap.fill(RED)
        # Given
        label = DSImageLabel(
            DSImage.from_pixmap(pixmap), DSIconSize.MD, COLORS.fg_default
        )
        # When
        qtbot.addWidget(label)
        # Then
        assert label.text() == ""
        assert not label.pixmap().isNull()

    def test_image_label_explicit_icon_size_and_color_win_over_defaults(self, qtbot):
        # Given
        label = DSImageLabel(
            DSImage.from_icon(DSIcon.CHECK, 24, RED), DSIconSize.MD, COLORS.fg_default
        )
        qtbot.addWidget(label)
        # When / Then
        assert label.width() == 24
        assert text_color(label) == RED

    def test_image_label_explicit_color_survives_set_color(self, qtbot):
        # Given
        label = DSImageLabel(
            DSImage.from_icon(DSIcon.CHECK, 24, RED), DSIconSize.MD, COLORS.fg_default
        )
        qtbot.addWidget(label)
        # When
        label.set_color(COLORS.fg_muted)
        # Then
        assert text_color(label) == RED

    def test_image_label_default_color_follows_set_color_without_explicit_one(
        self, qtbot
    ):
        # Given
        label = DSImageLabel(
            DSImage.from_icon(DSIcon.CHECK), DSIconSize.MD, COLORS.fg_default
        )
        qtbot.addWidget(label)
        # When
        label.set_color(RED)
        # Then
        assert text_color(label) == RED
