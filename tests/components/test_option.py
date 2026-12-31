"""Scenarios of DSOption (components/types.py):

- Option equality and hash use only the key
- Option is frozen
- Option defaults
- Option accepts non string key
- Trailing defaults to none and keeps the given text
- Trailing is left out of equality and hash
"""

from dataclasses import FrozenInstanceError

import pytest

from mc_designsystem.components import DSOption


class TestOption:
    def test_option_equality_and_hash_use_only_the_key(self):
        # Given
        first = DSOption("a", "x")
        second = DSOption("a", "y", False)
        # When / Then
        assert first == second
        assert hash(first) == hash(second)
        assert first != DSOption("b", "x")

    def test_option_is_frozen(self):
        # When / Then
        with pytest.raises(FrozenInstanceError):
            DSOption("a", "A").key = "z"

    def test_option_defaults(self):
        # Given
        option = DSOption("a", "A")
        # When / Then
        assert option.enabled is True
        assert option.code is None
        assert option.trailing is None

    def test_option_accepts_non_string_key(self):
        # Given
        option = DSOption(1, "x")
        # When / Then
        assert option.key == 1
        assert option == DSOption(1, "other")

    @pytest.mark.parametrize("trailing", ["R$ 12,50", "3 un."])
    def test_option_keeps_the_trailing_text(self, trailing):
        # When
        option = DSOption("a", "A", trailing=trailing)
        # Then
        assert option.trailing == trailing

    def test_option_equality_and_hash_ignore_trailing(self):
        # Given
        first = DSOption("a", "A", trailing="10")
        second = DSOption("a", "A", trailing="25")
        # When / Then
        assert first == second
        assert hash(first) == hash(second)
