"""Scenarios of DSPalette (tokens/_palette.py):

TestPaletteFromAccent:
- From accent sets accent on tint and tint
- From accent light color uses brand on accent
- From accent dark color uses inverse on accent
- From accent lightness boundary
- From accent does not share the color
- From accent keeps neutral roles
- From accent fills with the color, a darker hover and the on accent text

TestPaletteDarkBrand:
- Dark brand surface and fill
- Dark brand texts
- Dark brand disabled text is opaque
- Dark brand accent and tint

TestPaletteDerived:
- Palette is frozen
- Focus ring is accent with alpha
- Shadow is text with alpha
- Derived colors are not fields
- Palette lives in tokens package
- Palette has no status attribute

TestPaletteDefaults:
- Role token table covers every role
- Default role matches token
- Defaults are copies of tokens
- Equality is by value
- Replace keeps remaining roles
- Color resolves every role
"""

from dataclasses import FrozenInstanceError, fields, replace

import pytest
from PyQt6.QtGui import QColor

from mc_designsystem.tokens import (
    COLORS,
    DSPalette,
    DSPaletteRole,
    with_alpha,
)
from tests.support.values import BLUE

LIGHT = QColor("#F9A879")


ROLE_TOKENS = {
    "surface": COLORS.bg_surface,
    "surface_subtle": COLORS.bg_surface_subtle,
    "canvas": COLORS.bg_canvas,
    "surface_hover": COLORS.border_subtle,
    "fill": COLORS.bg_brand,
    "fill_hover": COLORS.bg_brand_hovered,
    "on_fill": COLORS.fg_inverse,
    "accent": COLORS.bg_accent,
    "on_accent": COLORS.bg_brand,
    "tint": COLORS.bg_surface_subtle,
    "on_tint": COLORS.fg_muted,
    "text": COLORS.fg_default,
    "text_muted": COLORS.fg_muted,
    "text_subtle": COLORS.fg_subtle,
    "text_disabled": with_alpha(COLORS.fg_subtle, 0.6),
    "border": COLORS.border_default,
    "border_subtle": COLORS.border_subtle,
    "border_strong": COLORS.fg_subtle,
    "border_focus": COLORS.border_focus,
}


class TestPaletteFromAccent:
    def test_from_accent_sets_accent_on_tint_and_tint(self):
        # When
        palette = DSPalette.from_accent(BLUE)
        # Then
        assert palette.accent == palette.on_tint == BLUE
        assert palette.tint == with_alpha(BLUE, 0.04)

    def test_from_accent_light_color_uses_brand_on_accent(self):
        # When / Then
        assert DSPalette.from_accent(LIGHT).on_accent == COLORS.bg_brand

    def test_from_accent_dark_color_uses_inverse_on_accent(self):
        # When / Then
        assert DSPalette.from_accent(BLUE).on_accent == COLORS.fg_inverse

    @pytest.mark.parametrize(
        ("color", "expected"),
        [
            (QColor.fromHslF(0.1, 0.5, 0.49999), COLORS.fg_inverse),
            (QColor(255, 0, 0), COLORS.bg_brand),
        ],
        ids=["just-below-half", "just-above-half"],
    )
    def test_from_accent_lightness_boundary(self, color, expected):
        # When / Then
        assert DSPalette.from_accent(color).on_accent == expected

    def test_from_accent_does_not_share_the_color(self):
        # When / Then
        assert DSPalette.from_accent(BLUE).accent is not BLUE

    def test_from_accent_keeps_neutral_roles(self):
        # When
        palette = DSPalette.from_accent(BLUE)
        # Then
        assert palette.surface == DSPalette().surface
        assert palette.text == DSPalette().text

    def test_from_accent_fills_with_the_color_a_darker_hover_and_the_on_accent_text(
        self,
    ):
        # When
        palette = DSPalette.from_accent(BLUE)
        # Then
        assert palette.fill == BLUE
        assert palette.fill_hover == BLUE.darker(110)
        assert palette.fill_hover != palette.fill
        assert palette.on_fill == palette.on_accent


class TestPaletteDarkBrand:
    def test_dark_brand_surface_and_fill(self):
        # When
        palette = DSPalette.dark_brand()
        # Then
        assert palette.surface == COLORS.bg_brand
        assert palette.fill == COLORS.fg_inverse
        assert palette.on_fill == COLORS.bg_brand

    def test_dark_brand_texts(self):
        # When
        palette = DSPalette.dark_brand()
        # Then
        assert palette.text == palette.text_muted == COLORS.fg_on_brand
        assert palette.text_subtle == palette.text_disabled == COLORS.fg_on_brand_muted

    def test_dark_brand_disabled_text_is_opaque(self):
        # When / Then
        assert DSPalette.dark_brand().text_disabled.alpha() == 255

    def test_dark_brand_accent_and_tint(self):
        # When
        palette = DSPalette.dark_brand()
        # Then
        assert palette.accent == palette.tint == COLORS.bg_accent
        assert palette.on_accent == palette.on_tint == COLORS.bg_brand


class TestPaletteDerived:
    def test_palette_is_frozen(self):
        # When / Then
        with pytest.raises(FrozenInstanceError):
            DSPalette().fill = BLUE

    def test_focus_ring_is_accent_with_alpha(self):
        # When / Then
        assert DSPalette().focus_ring == with_alpha(COLORS.bg_accent, 0.2)
        assert replace(DSPalette(), accent=BLUE).focus_ring == with_alpha(BLUE, 0.2)

    def test_shadow_is_text_with_alpha(self):
        # Given
        dark = QColor("#101010")
        # When / Then
        assert DSPalette().shadow == with_alpha(COLORS.fg_default, 0.08)
        assert replace(DSPalette(), text=dark).shadow == with_alpha(dark, 0.08)

    def test_derived_colors_are_not_fields(self):
        # When
        names = {f.name for f in fields(DSPalette())}
        # Then
        assert {"focus_ring", "shadow"}.isdisjoint(names)

    def test_palette_lives_in_tokens_package(self):
        # When / Then
        assert DSPalette.__module__.startswith("mc_designsystem.tokens")

    def test_palette_has_no_status_attribute(self):
        # When / Then
        assert not hasattr(DSPalette, "status")


class TestPaletteDefaults:
    def test_role_token_table_covers_every_role(self):
        # When / Then
        assert set(ROLE_TOKENS) == {r.value for r in DSPaletteRole}

    @pytest.mark.parametrize("role", list(DSPaletteRole), ids=lambda r: r.value)
    def test_default_role_matches_token(self, role):
        # When / Then
        assert getattr(DSPalette(), role.value) == ROLE_TOKENS[role.value]

    def test_defaults_are_copies_of_tokens(self):
        # Given
        palette = DSPalette()
        # When / Then
        assert palette.surface is not COLORS.bg_surface
        assert palette.surface is not DSPalette().surface

    def test_equality_is_by_value(self):
        # When / Then
        assert DSPalette() == DSPalette()

    def test_replace_keeps_remaining_roles(self):
        # Given
        palette = DSPalette()
        # When
        changed = replace(palette, fill=BLUE)
        # Then
        assert changed.fill == BLUE
        assert changed.text == palette.text

    @pytest.mark.parametrize("role", list(DSPaletteRole), ids=lambda r: r.value)
    def test_color_resolves_every_role(self, role):
        # Given
        palette = DSPalette()
        # When / Then
        assert palette.color(role) is getattr(palette, role.value)
