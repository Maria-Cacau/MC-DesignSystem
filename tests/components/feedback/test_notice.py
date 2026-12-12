"""Scenarios of DSNotice (components/feedback/notice.py):

- Notice defaults
- Notice palette from status
- Notice palette from accent
- Notice status wins over accent
- Notice palette wins over accent and status
- Notice setters recompute palette
- Notice set text
- Notice set palette none returns to derived
- Notice status colors text with on tint
- Notice without image has no icon even with status
- Notice icon image becomes glyph text
- Notice pixmap image becomes pixmap
- Notice set image none removes icon
- Identifier names text and icon
- Icon added later is named
- Set identifier none clears the parts
- Icon removed later is no longer found
"""

import pytest
from PyQt6.QtWidgets import QLabel

from mc_designsystem.components import DSImage, DSNotice
from mc_designsystem.components.images._image_label import DSImageLabel
from mc_designsystem.tokens import DSIcon, DSPalette, DSStatusType, qss_color
from tests.support.values import BLUE


@pytest.fixture
def make_notice(qtbot):
    def build(*args, **kwargs):
        notice = DSNotice(*args, **kwargs)
        qtbot.addWidget(notice)
        return notice

    return build


class TestNotice:
    def test_notice_defaults(self, make_notice):
        # When
        notice = make_notice("msg")
        # Then
        assert notice.text == "msg"
        assert notice.status is None
        assert notice.accent is None
        assert notice.palette == DSPalette()

    def test_notice_palette_from_status(self, make_notice):
        # When
        notice = make_notice("x", status=DSStatusType.ERROR)
        # Then
        assert notice.palette == DSStatusType.ERROR.palette

    def test_notice_palette_from_accent(self, make_notice):
        # When / Then
        assert make_notice("x", accent=BLUE).palette == DSPalette.from_accent(BLUE)

    def test_notice_status_wins_over_accent(self, make_notice):
        # When
        notice = make_notice("x", status=DSStatusType.ERROR, accent=BLUE)
        # Then
        assert notice.palette == DSStatusType.ERROR.palette

    def test_notice_palette_wins_over_accent_and_status(self, make_notice):
        # Given
        custom = DSPalette(fill=BLUE)
        # When
        notice = make_notice(
            "x", status=DSStatusType.ERROR, accent=BLUE, palette=custom
        )
        # Then
        assert notice.palette is custom

    def test_notice_setters_recompute_palette(self, make_notice):
        # Given
        notice = make_notice("x")
        # When
        notice.set_accent(BLUE)
        # Then
        assert notice.palette == DSPalette.from_accent(BLUE)
        # When
        notice.set_status(DSStatusType.WARNING)
        # Then
        assert notice.palette == DSStatusType.WARNING.palette
        # When
        notice.set_status(None)
        # Then
        assert notice.palette == DSPalette.from_accent(BLUE)
        # When
        notice.set_accent(None)
        # Then
        assert notice.palette == DSPalette()

    def test_notice_set_text(self, make_notice):
        # Given
        notice = make_notice("x")
        # When
        notice.set_text("y")
        # Then
        assert notice.text == "y"

    def test_notice_set_palette_none_returns_to_derived(self, make_notice):
        # Given
        notice = make_notice(
            "x", status=DSStatusType.INFO, palette=DSPalette(fill=BLUE)
        )
        # When
        notice.set_palette(None)
        # Then
        assert notice.palette == DSStatusType.INFO.palette

    def test_notice_status_colors_text_with_on_tint(self, make_notice):
        # When
        notice = make_notice("x", status=DSStatusType.ERROR)
        # Then
        assert qss_color(notice.palette.on_tint) in notice.styleSheet()
        assert qss_color(notice.palette.tint) in notice.styleSheet()

    def test_notice_without_image_has_no_icon_even_with_status(self, make_notice):
        # When / Then
        assert make_notice("x", status=DSStatusType.ERROR)._icon_label is None

    def test_notice_icon_image_becomes_glyph_text(self, make_notice):
        # When
        notice = make_notice("x", DSImage.from_icon(DSIcon.CHECK))
        # Then
        assert notice._icon_label.text() == DSIcon.CHECK.value
        assert notice.image.icon_glyph is DSIcon.CHECK

    def test_notice_pixmap_image_becomes_pixmap(self, make_notice, image):
        # When
        notice = make_notice("x", image)
        # Then
        assert notice._icon_label.text() == ""
        assert not notice._icon_label.pixmap().isNull()

    def test_notice_set_image_none_removes_icon(self, make_notice):
        # Given
        notice = make_notice("x", DSImage.from_icon(DSIcon.CHECK))
        # When
        notice.set_image(None)
        # Then
        assert notice._icon_label is None


class TestNoticeIdentifier:
    def test_identifier_names_text_and_icon(self, add):
        # When
        notice = add(
            DSNotice("Saved", DSImage.from_icon(DSIcon.CHECK), identifier="saved")
        )
        # Then
        assert notice.objectName() == "saved"
        assert notice.findChild(QLabel, "saved.text").text() == "Saved"
        assert notice.findChild(DSImageLabel, "saved.icon") is not None

    def test_icon_added_later_is_named(self, add):
        # Given
        notice = add(DSNotice("Saved", identifier="saved"))
        # When
        notice.set_image(DSImage.from_icon(DSIcon.CHECK))
        # Then
        assert notice.findChild(DSImageLabel, "saved.icon") is not None

    def test_set_identifier_none_clears_the_parts(self, add):
        # Given
        notice = add(
            DSNotice("Saved", DSImage.from_icon(DSIcon.CHECK), identifier="saved")
        )
        # When
        notice.set_identifier(None)
        # Then
        assert notice.findChild(QLabel, "saved.text") is None
        assert notice.findChild(DSImageLabel, "saved.icon") is None

    def test_icon_removed_later_is_no_longer_found(self, add):
        # Given
        notice = add(
            DSNotice("Saved", DSImage.from_icon(DSIcon.CHECK), identifier="saved")
        )
        # When
        notice.set_image(None)
        # Then
        assert notice.findChild(DSImageLabel, "saved.icon") is None
