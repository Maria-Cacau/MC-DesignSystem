"""Scenarios of DSTypographyToken (tokens/_typography.py):

- Typography exposes tokens
- To qfont family size and weight
- To qfont tabular feature only when requested
- Only numeric and mono strong are tabular
"""

import pytest
from PyQt6.QtGui import QFont

from mc_designsystem.tokens import TYPOGRAPHY

TNUM = QFont.Tag.fromString("tnum")


TOKEN_NAMES = [
    name
    for name, value in vars(type(TYPOGRAPHY)).items()
    if not name.startswith("_") and hasattr(value, "size_pt")
]


class TestTypographyToken:
    def test_typography_exposes_tokens(self):
        # When / Then
        assert len(TOKEN_NAMES) == 23

    @pytest.mark.parametrize("name", TOKEN_NAMES)
    def test_to_qfont_family_size_and_weight(self, name):
        # Given
        token = getattr(TYPOGRAPHY, name)
        # When
        font = token.to_qfont()
        # Then
        assert font.family() == token.family.value.name
        assert font.pointSize() == token.size_pt
        assert font.weight() == token.weight

    @pytest.mark.parametrize("name", TOKEN_NAMES)
    def test_to_qfont_tabular_feature_only_when_requested(self, name):
        # Given
        token = getattr(TYPOGRAPHY, name)
        expected = 1 if token.tabular else 0
        # When / Then
        assert token.to_qfont().featureValue(TNUM) == expected

    def test_only_numeric_and_mono_strong_are_tabular(self):
        # When
        tabular = {n for n in TOKEN_NAMES if getattr(TYPOGRAPHY, n).tabular}
        # Then
        assert tabular == {"numeric", "mono_strong"}
