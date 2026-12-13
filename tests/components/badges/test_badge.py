"""Scenarios of DSBadge (components/badges/badge.py):

- Defaults
- Palette from status
- Palette from accent
- Status wins over accent
- Palette wins over status
- Set status recomputes palette
- Clearing status falls back to accent
- Set accent recomputes palette
- Custom palette is not overwritten by set status
- Set palette none returns to derived palette
- Dot flag
- Dot and text use on tint
- Background uses tint
- Neutral background is surface with a subtle border
- Neutral stands out from surface subtle
- Status accent and custom palette keep tint without border
- Set status leaves and returns to neutral
- Set text
- Size tokens
- Size is applied to layout and dot
- Pill radius is half of the height
- Small badge is shorter than medium
- Width grows with text
- Identifier names the root
- Set identifier none clears the name
- Border can be forced on or off
- Border follows the palette border color
- Set border none returns to the default rule
"""

import re

import pytest
from PyQt6.QtWidgets import QWidget

from mc_designsystem.components import DSBadge, DSBadgeSize
from mc_designsystem.tokens import (
    TYPOGRAPHY,
    DSPalette,
    DSStatusType,
    qss_color,
)
from tests.support.values import BLUE


@pytest.fixture
def make(qtbot):
    def build(*args, **kwargs):
        badge = DSBadge(*args, **kwargs)
        qtbot.addWidget(badge)
        return badge

    return build


class TestBadge:
    def test_defaults(self, make):
        # When
        badge = make("Novo")
        # Then
        assert badge.text == "Novo"
        assert badge.status is None
        assert badge.accent is None
        assert badge.dot is True
        assert badge.size is DSBadgeSize.MD
        assert badge.palette == DSPalette()

    def test_palette_from_status(self, make):
        # When / Then
        assert (
            make("x", status=DSStatusType.ERROR).palette == DSStatusType.ERROR.palette
        )

    def test_palette_from_accent(self, make):
        # When / Then
        assert make("x", accent=BLUE).palette == DSPalette.from_accent(BLUE)

    def test_status_wins_over_accent(self, make):
        # When
        badge = make("x", status=DSStatusType.ERROR, accent=BLUE)
        # Then
        assert badge.palette == DSStatusType.ERROR.palette

    def test_palette_wins_over_status(self, make):
        # Given
        custom = DSPalette(fill=BLUE)
        # When
        badge = make("x", status=DSStatusType.ERROR, palette=custom)
        # Then
        assert badge.palette is custom

    def test_set_status_recomputes_palette(self, make):
        # Given
        badge = make("x", status=DSStatusType.ERROR)
        # When
        badge.set_status(DSStatusType.WARNING)
        # Then
        assert badge.palette == DSStatusType.WARNING.palette
        # When
        badge.set_status(None)
        # Then
        assert badge.palette == DSPalette()

    def test_clearing_status_falls_back_to_accent(self, make):
        # Given
        badge = make("x", status=DSStatusType.ERROR, accent=BLUE)
        # When
        badge.set_status(None)
        # Then
        assert badge.palette == DSPalette.from_accent(BLUE)

    def test_set_accent_recomputes_palette(self, make):
        # Given
        badge = make("x")
        # When
        badge.set_accent(BLUE)
        # Then
        assert badge.palette == DSPalette.from_accent(BLUE)

    def test_custom_palette_is_not_overwritten_by_set_status(self, make):
        # Given
        custom = DSPalette(fill=BLUE)
        badge = make("x", palette=custom)
        # When
        badge.set_status(DSStatusType.ERROR)
        # Then
        assert badge.palette is custom
        assert badge.status is DSStatusType.ERROR

    def test_set_palette_none_returns_to_derived_palette(self, make):
        # Given
        badge = make("x", status=DSStatusType.ERROR, palette=DSPalette(fill=BLUE))
        # When
        badge.set_palette(None)
        # Then
        assert badge.palette == DSStatusType.ERROR.palette

    def test_dot_flag(self, make):
        # When
        badge = make("x", dot=False)
        # Then
        assert badge.dot is False
        # When
        badge.set_dot(True)
        # Then
        assert badge.dot is True

    def test_dot_and_text_use_on_tint(self, make):
        # Given
        badge = make("x", status=DSStatusType.ERROR)
        palette = badge.palette
        # When / Then
        assert badge._dot.color == palette.on_tint
        assert qss_color(palette.on_tint) in badge._label.styleSheet()

    def test_background_uses_tint(self, make):
        # When
        badge = make("x", status=DSStatusType.ERROR)
        # Then
        assert qss_color(badge.palette.tint) in badge.styleSheet()

    def test_neutral_background_is_surface_with_subtle_border(self, make):
        # When
        badge = make("x")
        # Then
        style = badge.styleSheet()
        assert f"background-color: {qss_color(badge.palette.surface)}" in style
        assert f"border: 1px solid {qss_color(badge.palette.border_subtle)}" in style

    def test_neutral_stands_out_from_surface_subtle(self, make):
        # When
        palette = make("x").palette
        # Then
        assert palette.surface != palette.surface_subtle

    @pytest.mark.parametrize(
        "kwargs",
        [
            {"status": DSStatusType.ERROR},
            {"accent": BLUE},
            {"palette": DSPalette()},
        ],
    )
    def test_non_neutral_keeps_tint_without_border(self, make, kwargs):
        # When
        badge = make("x", **kwargs)
        # Then
        style = badge.styleSheet()
        assert f"background-color: {qss_color(badge.palette.tint)}" in style
        assert "border: none" in style

    def test_set_status_leaves_and_returns_to_neutral(self, make):
        # Given
        badge = make("x")
        # When
        badge.set_status(DSStatusType.ERROR)
        # Then
        assert "border: none" in badge.styleSheet()
        # When
        badge.set_status(None)
        # Then
        assert "1px solid" in badge.styleSheet()

    def test_set_text(self, make):
        # Given
        badge = make("x")
        # When
        badge.set_text("Pago")
        # Then
        assert badge.text == "Pago"

    @pytest.mark.parametrize(
        ("size", "font", "padding_h", "padding_v", "dot"),
        [
            (DSBadgeSize.MD, (11, 500), 8, 2, 6),
            (DSBadgeSize.SM, (TYPOGRAPHY.nav_group.size_pt, 700), 4, 0, 4),
        ],
        ids=["md", "sm"],
    )
    def test_size_tokens(self, size, font, padding_h, padding_v, dot):
        # When / Then
        assert (size.font.size_pt, int(size.font.weight)) == font
        assert size.padding_h == padding_h
        assert size.padding_v == padding_v
        assert size.dot_size == dot

    @pytest.mark.parametrize("size", list(DSBadgeSize), ids=lambda s: s.name)
    def test_size_is_applied_to_layout_and_dot(self, make, size):
        # Given
        badge = make("x", size=size)
        # When
        margins = badge.layout().contentsMargins()
        # Then
        assert (margins.left(), margins.right()) == (size.padding_h, size.padding_h)
        assert (margins.top(), margins.bottom()) == (size.padding_v, size.padding_v)
        assert badge._dot.diameter == size.dot_size

    def test_pill_radius_is_half_of_the_height(self, make):
        # Given
        badge = make("Novo")
        badge.show()
        badge.resize(badge.sizeHint())
        radius = int(re.search(r"border-radius: (\d+)px", badge.styleSheet()).group(1))
        # When / Then
        assert radius == min(badge.height(), badge.sizeHint().height()) // 2

    def test_small_badge_is_shorter_than_medium(self, make):
        # When / Then
        assert make("x", size=DSBadgeSize.SM).sizeHint().height() < (
            make("x", size=DSBadgeSize.MD).sizeHint().height()
        )

    def test_width_grows_with_text(self, make):
        # When / Then
        assert (
            make("a").sizeHint().width() < make("a much longer text").sizeHint().width()
        )


class TestBadgeIdentifier:
    def test_identifier_names_the_root(self, add):
        # Given
        host = add(QWidget())
        # When
        widget = DSBadge("New", identifier="status", parent=host)
        # Then
        assert widget.identifier == "status"
        assert host.findChild(DSBadge, "status") is widget

    def test_set_identifier_none_clears_the_name(self, add):
        # Given
        widget = add(DSBadge("New", identifier="status"))
        # When
        widget.set_identifier(None)
        # Then
        assert widget.identifier is None
        assert widget.objectName() == ""


class TestBadgeBorder:
    def test_border_can_be_forced_on_or_off(self, make):
        # When
        neutral_off = make("x", border=False)
        status_on = make("x", status=DSStatusType.ERROR, border=True)
        # Then
        assert not neutral_off.has_border
        assert "border: none" in neutral_off.styleSheet()
        assert status_on.has_border
        assert (
            f"border: 1px solid {qss_color(status_on.palette.border_subtle)}"
            in status_on.styleSheet()
        )

    def test_border_follows_the_palette_border_color(self, make):
        # Given
        palette = DSPalette(border_subtle=BLUE)
        # When
        badge = make("x", palette=palette, border=True)
        # Then
        assert f"border: 1px solid {qss_color(BLUE)}" in badge.styleSheet()

    def test_set_border_none_returns_to_the_default_rule(self, make):
        # Given
        badge = make("x", border=False)
        # When
        badge.set_border(None)
        # Then
        assert badge.has_border
