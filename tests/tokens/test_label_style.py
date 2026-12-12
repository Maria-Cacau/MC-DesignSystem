"""Scenarios of DSLabelStyle (tokens/_text_styles.py):

- Label style resolves
- Every text style key has a label style
- Overline styles are uppercase
- Overline sm subtle definition
"""

import pytest

from mc_designsystem.tokens import TYPOGRAPHY, DSLabelStyle, DSPaletteRole, DSTextStyle
from mc_designsystem.tokens._text_styles import _TEXT_STYLES


class TestLabelStyle:
    @pytest.mark.parametrize("style", list(DSLabelStyle), ids=lambda s: s.name)
    def test_label_style_resolves(self, style):
        # When / Then
        assert isinstance(style.text_style, DSTextStyle)
        assert isinstance(style.text_style.role, DSPaletteRole)

    def test_every_text_style_key_has_a_label_style(self):
        # When / Then
        assert len(DSLabelStyle) == len(_TEXT_STYLES)
        assert {s.value for s in DSLabelStyle} == set(_TEXT_STYLES)

    @pytest.mark.parametrize(
        "style",
        [
            DSLabelStyle.overline,
            DSLabelStyle.overline_sm,
            DSLabelStyle.overline_sm_subtle,
        ],
        ids=lambda s: s.name,
    )
    def test_overline_styles_are_uppercase(self, style):
        # When / Then
        assert style.text_style.uppercase is True

    def test_overline_sm_subtle_definition(self):
        # Given
        style = DSLabelStyle.overline_sm_subtle.text_style
        # When / Then
        assert style.token is TYPOGRAPHY.overline_sm
        assert style.role == DSPaletteRole.TEXT_SUBTLE
        assert style.uppercase is True
