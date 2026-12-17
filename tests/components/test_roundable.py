"""Scenarios of DSRoundable (components/roundable.py):

- Setup corner stores the level radius
- Set corner stores the level radius and runs the hook once
- Set radius stores a free value and runs the hook once
- Negative radius becomes zero
"""

from mc_designsystem.components import DSRoundable
from mc_designsystem.tokens import LAYOUT, DSCorner


class Spy(DSRoundable):
    def __init__(self) -> None:
        self.applied = 0
        self._setup_corner(DSCorner.PILL)

    def _apply_radius(self) -> None:
        self.applied += 1


class TestRoundable:
    def test_setup_corner_stores_the_level_radius(self):
        # When
        spy = Spy()
        # Then
        assert spy.radius == LAYOUT.radiusPill
        assert spy.applied == 0

    def test_set_corner_stores_the_level_radius_and_runs_the_hook_once(self):
        # Given
        spy = Spy()
        # When
        spy.set_corner(DSCorner.ROUNDED)
        # Then
        assert spy.radius == LAYOUT.radius4
        assert spy.applied == 1

    def test_set_radius_stores_a_free_value_and_runs_the_hook_once(self):
        # Given
        spy = Spy()
        # When
        spy.set_radius(LAYOUT.radius8)
        # Then
        assert spy.radius == LAYOUT.radius8
        assert spy.applied == 1

    def test_negative_radius_becomes_zero(self):
        # Given
        spy = Spy()
        # When
        spy.set_radius(-3)
        # Then
        assert spy.radius == 0
