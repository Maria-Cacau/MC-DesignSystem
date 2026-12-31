"""Scenarios of DSCorner (tokens/_corner.py):

- Enum members
- Radius of each level
"""

import pytest

from mc_designsystem.tokens import LAYOUT, DSCorner


class TestCorner:
    def test_enum_members(self):
        # When / Then
        assert list(DSCorner) == [DSCorner.SQUARE, DSCorner.ROUNDED, DSCorner.PILL]

    @pytest.mark.parametrize(
        ("corner", "radius"),
        [
            (DSCorner.SQUARE, 0),
            (DSCorner.ROUNDED, LAYOUT.radius4),
            (DSCorner.PILL, LAYOUT.radiusPill),
        ],
        ids=lambda v: getattr(v, "value", v),
    )
    def test_radius_of_each_level(self, corner, radius):
        # When / Then
        assert corner.radius == radius
