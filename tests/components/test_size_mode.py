"""Scenarios of DSSizeMode (components/types.py):

- Size mode values
"""

from mc_designsystem.components import DSSizeMode


class TestSizeMode:
    def test_size_mode_values(self):
        # When / Then
        assert [mode.value for mode in DSSizeMode] == ["fit", "fill", "fixed"]
