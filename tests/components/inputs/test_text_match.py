"""Scenarios of the search text comparison (components/inputs/_internal/text_match.py):

TestFold:
- Case, accents and composed letters are dropped

TestFindMatch:
- The excerpt is located in the original text, whatever the size of its folded form
- No excerpt for an empty term, a term made only of accents or one that is not there
"""

import pytest

from mc_designsystem.components.inputs._internal.text_match import find_match, fold


class TestFold:
    @pytest.mark.parametrize(
        ("text", "folded"),
        [
            ("Pão de MEL", "pao de mel"),
            ("Pa\u0303o", "pao"),
            ("AÇÚCAR", "acucar"),
            ("İstanbul", "istanbul"),
            ("Straße", "strasse"),
            ("R$ 12,50", "r$ 12,50"),
            ("\u00b4", "\u00b4"),
        ],
    )
    def test_case_and_accents_are_dropped(self, text, folded):
        # When / Then
        assert fold(text) == folded


class TestFindMatch:
    @pytest.mark.parametrize(
        ("text", "term", "excerpt"),
        [
            ("Pão de mel", "pao", "Pão"),
            ("Bolo de pão", "PÃO", "pão"),
            ("Pa\u0303o de mel", "pao", "Pa\u0303o"),
            ("Kit pa\u0303", "pa", "pa\u0303"),
            ("İİİ Bombom", "bom", "Bom"),
            ("Straße 12", "se 1", "ße 1"),
            ("Kit (4) Bombom", "(4)", "(4)"),
        ],
    )
    def test_excerpt_is_located_in_the_original_text(self, text, term, excerpt):
        # When
        start, end = find_match(text, term)
        # Then
        assert text[start:end] == excerpt

    @pytest.mark.parametrize("term", ["", "\u0303", "torta"])
    def test_no_excerpt(self, term):
        # When
        start, end = find_match("Pão de mel", term)
        # Then
        assert start == end
