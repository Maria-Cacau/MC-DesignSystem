from dataclasses import FrozenInstanceError

import pytest

from mc_designsystem import components
from mc_designsystem.components import DSOption, DSSizeMode


def test_option_equality_and_hash_use_only_the_key():
    first = DSOption("a", "x")
    second = DSOption("a", "y", False)
    assert first == second
    assert hash(first) == hash(second)
    assert first != DSOption("b", "x")


def test_option_is_frozen():
    with pytest.raises(FrozenInstanceError):
        DSOption("a", "A").key = "z"


def test_option_defaults():
    option = DSOption("a", "A")
    assert option.enabled is True
    assert option.code is None


def test_option_accepts_non_string_key():
    option = DSOption(1, "x")
    assert option.key == 1
    assert option == DSOption(1, "other")


def test_size_mode_values():
    assert [mode.value for mode in DSSizeMode] == ["fit", "fill", "fixed"]


@pytest.mark.parametrize("name", ["DSHeightMode", "DSTableHeight"])
def test_old_names_are_gone(name):
    assert not hasattr(components, name)
