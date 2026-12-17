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
- Dot uses on tint
- Badge is a single widget without stylesheet
- Text is the accessible name
- Custom accessible name survives set text
- Text uses on tint
- Changing the size hint does not affect other badges
- Set text resizes the badge inside a layout
- Changes repaint the badge
- Narrow bordered badge keeps the rounded corners
- Right to left puts the dot on the right
- Background uses tint
- Neutral background is surface with a subtle border
- Neutral stands out from surface subtle
- Status accent and custom palette keep tint without border
- Accent badge has no border
- Set status leaves and returns to neutral
- Set text
- Size tokens
- Dot adds its size and the gap
- Narrow badge keeps the rounded corners
- Text is cut when the space is short
- Small badge is shorter than medium
- Width grows with text
- Identifier names the root
- Set identifier none clears the name
- Border can be forced on or off
- Border follows the palette border color
- Set border none returns to the default rule
- Corner is pill by default
- Square corner fills the corner pixel
- Rounded corner clears only the corner pixel
- Set radius takes a free value and repaints
- Set corner returns to a level
"""

import pytest
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QColor, QImage
from PyQt6.QtWidgets import QHBoxLayout, QWidget

from mc_designsystem.components import DSBadge, DSBadgeSize
from mc_designsystem.tokens import (
    LAYOUT,
    TYPOGRAPHY,
    DSCorner,
    DSPalette,
    DSStatusType,
)
from tests.support.values import BLUE


def rendered(badge: DSBadge) -> QImage:
    badge.resize(badge.sizeHint())
    return badge.grab().toImage()


def background(badge: DSBadge) -> QColor:
    """Color between the edge and the text, where nothing else is drawn."""
    image = rendered(badge)
    return image.pixelColor(image.width() - 4, image.height() // 2)


def border_color(badge: DSBadge) -> QColor:
    image = rendered(badge)
    return image.pixelColor(image.width() // 2, 0)


def dot_color(badge: DSBadge) -> QColor:
    image = rendered(badge)
    border = 1 if badge.has_border else 0
    x = border + badge.size.padding_h + badge.size.dot_size // 2
    return image.pixelColor(x, image.height() // 2)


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

    def test_dot_uses_on_tint(self, make):
        # Given
        badge = make("x", status=DSStatusType.ERROR)
        # When / Then
        assert dot_color(badge) == badge.palette.on_tint

    def test_background_uses_tint(self, make):
        # When
        badge = make("x", status=DSStatusType.ERROR)
        # Then
        assert background(badge) == badge.palette.tint

    def test_neutral_background_is_surface_with_subtle_border(self, make):
        # When
        badge = make("x")
        # Then
        assert background(badge) == badge.palette.surface
        assert border_color(badge) == badge.palette.border_subtle

    def test_badge_is_a_single_widget_without_stylesheet(self, make):
        # When
        badge = make("x", status=DSStatusType.ERROR)
        # Then
        assert badge.findChildren(QWidget) == []
        assert badge.styleSheet() == ""

    def test_text_is_the_accessible_name(self, make):
        # Given
        badge = make("Pago")
        assert badge.accessibleName() == "Pago"
        # When
        badge.set_text("Pendente")
        # Then
        assert badge.accessibleName() == "Pendente"

    def test_custom_accessible_name_survives_set_text(self, make):
        # Given
        badge = make("Pago")
        badge.setAccessibleName("Payment status")
        # When
        badge.set_text("Pendente")
        # Then
        assert badge.accessibleName() == "Payment status"

    def test_text_uses_on_tint(self, make):
        # Given
        palette = DSPalette(tint=QColor("white"), on_tint=BLUE)
        badge = make("MMMM", palette=palette, dot=False)
        # When
        image = rendered(badge)
        # Then
        colors = [
            image.pixelColor(x, y)
            for x in range(8, image.width() - 8)
            for y in range(image.height())
        ]
        assert BLUE in colors

    def test_changing_the_size_hint_does_not_affect_other_badges(self, make):
        # Given
        badge, other = make("Pago"), make("Pago")
        width = other.sizeHint().width()
        # When
        badge.sizeHint().setWidth(500)
        # Then
        assert badge.sizeHint().width() == width
        assert other.sizeHint().width() == width

    def test_set_text_resizes_the_badge_inside_a_layout(self, make, qtbot):
        # Given
        host = QWidget()
        qtbot.addWidget(host)
        badge = make("x")
        layout = QHBoxLayout(host)
        layout.addWidget(badge)
        layout.addStretch()
        host.resize(600, 60)
        host.show()
        # When
        badge.set_text("a much longer text")
        # Then
        qtbot.waitUntil(lambda: badge.width() == badge.sizeHint().width())

    @pytest.mark.parametrize(
        "change",
        [
            lambda badge: badge.set_text("y"),
            lambda badge: badge.set_status(DSStatusType.ERROR),
        ],
        ids=["text", "status"],
    )
    def test_changes_repaint_the_badge(self, make, monkeypatch, change):
        # Given
        badge = make("x")
        updates = []
        monkeypatch.setattr(badge, "update", lambda: updates.append(True))
        # When
        change(badge)
        # Then
        assert updates

    def test_right_to_left_puts_the_dot_on_the_right(self, make):
        # Given
        badge = make("x", status=DSStatusType.ERROR)
        badge.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        # When
        image = rendered(badge)
        # Then
        x = image.width() - 1 - badge.size.padding_h - badge.size.dot_size // 2
        assert image.pixelColor(x, image.height() // 2) == badge.palette.on_tint

    def test_neutral_stands_out_from_surface_subtle(self, make):
        # When
        palette = make("x").palette
        # Then
        assert palette.surface != palette.surface_subtle

    @pytest.mark.parametrize(
        "kwargs",
        [
            {"status": DSStatusType.ERROR},
            {"palette": DSPalette()},
        ],
    )
    def test_non_neutral_keeps_tint_without_border(self, make, kwargs):
        # When
        badge = make("x", **kwargs)
        # Then
        assert background(badge) == badge.palette.tint
        assert not badge.has_border

    def test_accent_badge_has_no_border(self, make):
        # When / Then
        assert not make("x", accent=BLUE).has_border

    def test_set_status_leaves_and_returns_to_neutral(self, make):
        # Given
        badge = make("x")
        # When
        badge.set_status(DSStatusType.ERROR)
        # Then
        assert background(badge) == badge.palette.tint
        # When
        badge.set_status(None)
        # Then
        assert background(badge) == badge.palette.surface
        assert border_color(badge) == badge.palette.border_subtle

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
    def test_dot_adds_its_size_and_the_gap(self, make, size):
        # When
        difference = (
            make("x", size=size).sizeHint().width()
            - make("x", size=size, dot=False).sizeHint().width()
        )
        # Then
        assert difference == size.dot_size + 4

    def test_narrow_badge_keeps_the_rounded_corners(self, make):
        # Given
        badge = make("3", status=DSStatusType.ERROR, dot=False, size=DSBadgeSize.SM)
        badge.resize(12, 16)
        # When
        image = badge.grab().toImage()
        # Then
        assert image.pixelColor(0, 0) != badge.palette.tint
        assert image.pixelColor(6, 1) == badge.palette.tint

    def test_narrow_bordered_badge_keeps_the_rounded_corners(self, make):
        # Given
        palette = DSPalette(border_subtle=BLUE)
        badge = make("3", palette=palette, border=True, dot=False)
        badge.resize(9, 20)
        # When
        image = badge.grab().toImage()
        # Then
        assert image.pixelColor(0, 0) != BLUE
        assert image.pixelColor(4, 0) == BLUE
        assert image.pixelColor(0, 10) == BLUE

    def test_text_is_cut_when_the_space_is_short(self, make):
        # Given
        badge = make("a much longer text", status=DSStatusType.ERROR, dot=False)
        badge.resize(60, badge.sizeHint().height())
        # When
        image = badge.grab().toImage()
        # Then
        column = [image.pixelColor(56, y) for y in range(4, image.height() - 4)]
        assert {c.name() for c in column} == {badge.palette.tint.name()}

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
        assert border_color(neutral_off) == neutral_off.palette.surface
        assert status_on.has_border
        assert border_color(status_on) == status_on.palette.border_subtle

    def test_border_follows_the_palette_border_color(self, make):
        # Given
        palette = DSPalette(border_subtle=BLUE)
        # When
        badge = make("x", palette=palette, border=True)
        # Then
        assert border_color(badge) == BLUE

    def test_set_border_none_returns_to_the_default_rule(self, make):
        # Given
        badge = make("x", border=False)
        # When
        badge.set_border(None)
        # Then
        assert badge.has_border

    def test_corner_is_pill_by_default(self, make):
        # When
        badge = make("Novo")
        # Then
        assert badge.radius == LAYOUT.radiusPill

    def test_square_corner_fills_the_corner_pixel(self, make):
        # Given
        badge = make("3", status=DSStatusType.ERROR, dot=False, corner=DSCorner.SQUARE)
        badge.resize(40, 20)
        # When
        image = badge.grab().toImage()
        # Then
        assert badge.radius == 0
        assert image.pixelColor(0, 0) == badge.palette.tint

    def test_rounded_corner_clears_only_the_corner_pixel(self, make):
        # Given
        badge = make("3", status=DSStatusType.ERROR, dot=False, corner=DSCorner.ROUNDED)
        badge.resize(40, 20)
        # When
        image = badge.grab().toImage()
        # Then
        assert image.pixelColor(0, 0) != badge.palette.tint
        assert image.pixelColor(4, 1) == badge.palette.tint
        assert image.pixelColor(0, 10) == badge.palette.tint

    def test_set_radius_takes_a_free_value_and_repaints(self, make, monkeypatch):
        # Given
        badge = make("3", status=DSStatusType.ERROR, dot=False, corner=DSCorner.SQUARE)
        badge.resize(40, 20)
        updates = []
        monkeypatch.setattr(badge, "update", lambda: updates.append(True))
        # When
        badge.set_radius(LAYOUT.radius8)
        image = badge.grab().toImage()
        # Then
        assert badge.radius == LAYOUT.radius8
        assert updates
        assert image.pixelColor(1, 1) != badge.palette.tint
        assert image.pixelColor(8, 1) == badge.palette.tint

    def test_set_corner_returns_to_a_level(self, make):
        # Given
        badge = make("3")
        badge.set_radius(LAYOUT.radius8)
        # When
        badge.set_corner(DSCorner.SQUARE)
        # Then
        assert badge.radius == 0
