"""Scenarios of DSIconSize (tokens/_icons.py):

- Icon sizes
"""

from mc_designsystem.tokens import (
    DSIconSize,
)


class TestIconSize:
    def test_icon_sizes(self):
        # When / Then
        assert [s.value for s in DSIconSize] == [13, 15, 36]
        assert [s.name for s in DSIconSize] == ["SM", "MD", "LG"]
