import pytest
from PyQt6.QtGui import QFont

from mc_designsystem.tokens import TYPOGRAPHY, DSLabelStyle, DSPaletteRole, DSTextStyle
from mc_designsystem.tokens._text_styles import _TEXT_STYLES

TNUM = QFont.Tag.fromString("tnum")
TOKEN_NAMES = [
    name
    for name, value in vars(type(TYPOGRAPHY)).items()
    if not name.startswith("_") and hasattr(value, "size_pt")
]


def test_typography_exposes_tokens():
    assert len(TOKEN_NAMES) == 23


@pytest.mark.parametrize("name", TOKEN_NAMES)
def test_to_qfont_family_size_and_weight(name):
    token = getattr(TYPOGRAPHY, name)
    font = token.to_qfont()
    assert font.family() == token.family.value.name
    assert font.pointSize() == token.size_pt
    assert font.weight() == token.weight


@pytest.mark.parametrize("name", TOKEN_NAMES)
def test_to_qfont_tabular_feature_only_when_requested(name):
    token = getattr(TYPOGRAPHY, name)
    expected = 1 if token.tabular else 0
    assert token.to_qfont().featureValue(TNUM) == expected


def test_only_numeric_and_mono_strong_are_tabular():
    tabular = {n for n in TOKEN_NAMES if getattr(TYPOGRAPHY, n).tabular}
    assert tabular == {"numeric", "mono_strong"}


def test_text_style_without_spacing_has_no_letter_spacing():
    font = DSLabelStyle.body.text_style.to_qfont()
    assert font.letterSpacing() == 0


def test_text_style_with_spacing_is_absolute_scaled_by_point_size():
    style = DSLabelStyle.avatar_initials.text_style
    font = style.to_qfont()
    assert font.letterSpacingType() == QFont.SpacingType.AbsoluteSpacing
    assert font.letterSpacing() == pytest.approx(
        style.letter_spacing * style.token.size_pt, abs=0.02
    )


@pytest.mark.parametrize("style", list(DSLabelStyle), ids=lambda s: s.name)
def test_label_style_resolves(style):
    assert isinstance(style.text_style, DSTextStyle)
    assert isinstance(style.text_style.role, DSPaletteRole)


def test_every_text_style_key_has_a_label_style():
    assert len(DSLabelStyle) == len(_TEXT_STYLES)
    assert {s.value for s in DSLabelStyle} == set(_TEXT_STYLES)


@pytest.mark.parametrize(
    "style",
    [DSLabelStyle.overline, DSLabelStyle.overline_sm, DSLabelStyle.overline_sm_subtle],
    ids=lambda s: s.name,
)
def test_overline_styles_are_uppercase(style):
    assert style.text_style.uppercase is True


def test_overline_sm_subtle_definition():
    style = DSLabelStyle.overline_sm_subtle.text_style
    assert style.token is TYPOGRAPHY.overline_sm
    assert style.role == DSPaletteRole.TEXT_SUBTLE
    assert style.uppercase is True
