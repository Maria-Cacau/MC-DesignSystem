from dataclasses import FrozenInstanceError, fields, replace

import pytest
from PyQt6.QtGui import QColor

from mc_designsystem.tokens import (
    COLORS,
    DSPalette,
    DSPaletteRole,
    with_alpha,
)

BLUE = QColor("#2474CF")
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


def test_palette_has_one_field_per_role():
    assert {f.name for f in fields(DSPalette())} == {r.value for r in DSPaletteRole}


def test_role_enum_has_nineteen_roles_matching_field_names():
    assert len(DSPaletteRole) == len(fields(DSPalette)) == 19


def test_role_token_table_covers_every_role():
    assert set(ROLE_TOKENS) == {r.value for r in DSPaletteRole}


@pytest.mark.parametrize("role", list(DSPaletteRole), ids=lambda r: r.value)
def test_default_role_matches_token(role):
    assert getattr(DSPalette(), role.value) == ROLE_TOKENS[role.value]


def test_defaults_are_copies_of_tokens():
    palette = DSPalette()
    assert palette.surface is not COLORS.bg_surface
    assert palette.surface is not DSPalette().surface


def test_equality_is_by_value():
    assert DSPalette() == DSPalette()


def test_palette_is_frozen():
    with pytest.raises(FrozenInstanceError):
        DSPalette().fill = BLUE


def test_replace_keeps_remaining_roles():
    palette = DSPalette()
    changed = replace(palette, fill=BLUE)
    assert changed.fill == BLUE
    assert changed.text == palette.text


@pytest.mark.parametrize("role", list(DSPaletteRole), ids=lambda r: r.value)
def test_color_resolves_every_role(role):
    palette = DSPalette()
    assert palette.color(role) is getattr(palette, role.value)


def test_focus_ring_is_accent_with_alpha():
    assert DSPalette().focus_ring == with_alpha(COLORS.bg_accent, 0.2)
    assert replace(DSPalette(), accent=BLUE).focus_ring == with_alpha(BLUE, 0.2)


def test_shadow_is_text_with_alpha():
    assert DSPalette().shadow == with_alpha(COLORS.fg_default, 0.08)
    dark = QColor("#101010")
    assert replace(DSPalette(), text=dark).shadow == with_alpha(dark, 0.08)


def test_derived_colors_are_not_fields():
    names = {f.name for f in fields(DSPalette())}
    assert {"focus_ring", "shadow"}.isdisjoint(names)


def test_palette_lives_in_tokens_package():
    assert DSPalette.__module__.startswith("mc_designsystem.tokens")


def test_from_accent_sets_accent_on_tint_and_tint():
    palette = DSPalette.from_accent(BLUE)
    assert palette.accent == palette.on_tint == BLUE
    assert palette.tint == with_alpha(BLUE, 0.04)


def test_from_accent_light_color_uses_brand_on_accent():
    assert DSPalette.from_accent(LIGHT).on_accent == COLORS.bg_brand


def test_from_accent_dark_color_uses_inverse_on_accent():
    assert DSPalette.from_accent(BLUE).on_accent == COLORS.fg_inverse


@pytest.mark.parametrize(
    ("color", "expected"),
    [
        (QColor.fromHslF(0.1, 0.5, 0.49999), COLORS.fg_inverse),
        (QColor(255, 0, 0), COLORS.bg_brand),
    ],
    ids=["just-below-half", "just-above-half"],
)
def test_from_accent_lightness_boundary(color, expected):
    assert DSPalette.from_accent(color).on_accent == expected


def test_from_accent_does_not_share_the_color():
    assert DSPalette.from_accent(BLUE).accent is not BLUE


def test_from_accent_keeps_neutral_roles():
    palette = DSPalette.from_accent(BLUE)
    assert palette.surface == DSPalette().surface
    assert palette.text == DSPalette().text


def test_dark_brand_surface_and_fill():
    palette = DSPalette.dark_brand()
    assert palette.surface == COLORS.bg_brand
    assert palette.fill == COLORS.fg_inverse
    assert palette.on_fill == COLORS.bg_brand


def test_dark_brand_texts():
    palette = DSPalette.dark_brand()
    assert palette.text == palette.text_muted == COLORS.fg_on_brand
    assert palette.text_subtle == palette.text_disabled == COLORS.fg_on_brand_muted


def test_dark_brand_disabled_text_is_opaque():
    assert DSPalette.dark_brand().text_disabled.alpha() == 255


def test_dark_brand_accent_and_tint():
    palette = DSPalette.dark_brand()
    assert palette.accent == palette.tint == COLORS.bg_accent
    assert palette.on_accent == palette.on_tint == COLORS.bg_brand


def test_palette_has_no_status_attribute():
    assert not hasattr(DSPalette, "status")
