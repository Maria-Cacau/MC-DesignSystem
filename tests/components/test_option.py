"""Scenarios of DSOption (components/types.py):

- Option equality and hash use only the key
- Option is frozen
- Option defaults
- Option accepts non string key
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

    def test_option_accepts_non_string_key(self):
        # Given
        option = DSOption(1, "x")
        # When / Then
        assert option.key == 1
        assert option == DSOption(1, "other")
