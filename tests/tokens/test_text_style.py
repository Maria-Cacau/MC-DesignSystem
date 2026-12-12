"""Scenarios of DSTextStyle (tokens/_text_styles.py):

- Text style without spacing has no letter spacing
- Text style with spacing is absolute scaled by point size
"""

import pytest
from PyQt6.QtGui import QFont

from mc_designsystem.tokens import DSLabelStyle


class TestTextStyle:
    def test_text_style_without_spacing_has_no_letter_spacing(self):
        # When
        font = DSLabelStyle.body.text_style.to_qfont()
        # Then
        assert font.letterSpacing() == 0

    def test_text_style_with_spacing_is_absolute_scaled_by_point_size(self):
        # Given
        style = DSLabelStyle.avatar_initials.text_style
        # When
        font = style.to_qfont()
        # Then
        assert font.letterSpacingType() == QFont.SpacingType.AbsoluteSpacing
        assert font.letterSpacing() == pytest.approx(
            style.letter_spacing * style.token.size_pt, abs=0.02
        )
