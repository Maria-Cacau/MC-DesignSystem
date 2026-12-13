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
- Notice has no trailing by default
- Notice trailing is placed right of the text and centered
- Notice set trailing replaces and deletes the previous one
- Notice set trailing none removes
- Notice takes ownership of trailing
- Identifier names trailing slot
- Identifier names text and icon
- Icon added later is named
- Set identifier none clears the parts
- Icon removed later is no longer found
- Icon and trailing slot stay on the tint under an opaque ancestor
"""

import pytest
from PyQt6.QtGui import QColor
from PyQt6.QtWidgets import QLabel, QPushButton, QVBoxLayout, QWidget

from mc_designsystem.components import DSButton, DSImage, DSNotice
from mc_designsystem.components.buttons.types import DSButtonType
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


class TestNoticeTrailing:
    def test_notice_has_no_trailing_by_default(self, make_notice):
        # When
        notice = make_notice("msg")
        # Then
        assert notice.trailing is None

    def test_notice_trailing_is_placed_right_of_the_text_and_centered(
        self, make_notice
    ):
        # Given
        button = QPushButton("Rename")
        notice = make_notice("msg", trailing=button)
        notice.resize(400, 80)
        notice.show()
        text = notice.findChildren(QLabel)[0]
        # Then
        assert notice.trailing is button
        assert (
            button.mapTo(notice, button.rect().topLeft()).x() >= text.geometry().right()
        )
        assert button.mapTo(notice, button.rect().center()).y() == pytest.approx(
            notice.height() / 2, abs=1
        )

    def test_notice_set_trailing_replaces_and_deletes_the_previous_one(
        self, make_notice, qtbot
    ):
        # Given
        first = QPushButton("A")
        second = QPushButton("B")
        notice = make_notice("msg", trailing=first)
        destroyed = []
        first.destroyed.connect(lambda: destroyed.append(True))
        # When
        notice.set_trailing(second)
        # Then
        assert notice.trailing is second
        assert first.parent() is None
        qtbot.waitUntil(lambda: bool(destroyed), timeout=1000)

    def test_notice_set_trailing_none_removes(self, make_notice):
        # Given
        notice = make_notice("msg", trailing=QPushButton("A"))
        # When
        notice.set_trailing(None)
        # Then
        assert notice.trailing is None
        assert notice.findChildren(QPushButton) == []

    def test_notice_takes_ownership_of_trailing(self, make_notice):
        # Given
        button = QPushButton("A")
        # When
        notice = make_notice("msg", trailing=button)
        # Then
        assert isinstance(button.parent(), QWidget)
        assert notice.isAncestorOf(button)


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

    def test_identifier_names_trailing_slot(self, add):
        # Given
        button = QPushButton("Rename")
        # When
        notice = add(DSNotice("Saved", trailing=button, identifier="saved"))
        # Then
        slot = notice.findChild(QWidget, "saved.trailing")
        assert slot is not None
        assert slot.isAncestorOf(button)


class TestNoticeBackground:
    @staticmethod
    def _closest(color, options):
        return min(
            options,
            key=lambda name: sum(
                (a - b) ** 2
                for a, b in zip(
                    color.getRgb()[:3], options[name].getRgb()[:3], strict=True
                )
            ),
        )

    @pytest.mark.parametrize("status", [DSStatusType.WARNING, DSStatusType.ERROR])
    def test_icon_and_trailing_slot_stay_on_the_tint_under_an_opaque_ancestor(
        self, qtbot, status
    ):
        # Given
        host = QWidget()
        host.setStyleSheet("background: white")
        layout = QVBoxLayout(host)
        notice = DSNotice(
            "msg",
            image=DSImage.from_icon(DSIcon.WARNING),
            status=status,
            trailing=DSButton("Rename", DSButtonType.SECONDARY),
        )
        layout.addWidget(notice)
        qtbot.addWidget(host)
        host.setFixedWidth(500)
        host.show()
        image = notice.grab().toImage()
        icon = notice._icon_label.geometry()
        slot = notice._trailing_slot.geometry()
        options = {"tint": notice.palette.tint, "white": QColor("white")}
        # When
        behind_icon = image.pixelColor(icon.left(), icon.top())
        around_button = image.pixelColor(slot.left(), slot.top())
        # Then
        assert self._closest(behind_icon, options) == "tint"
        assert self._closest(around_button, options) == "tint"
