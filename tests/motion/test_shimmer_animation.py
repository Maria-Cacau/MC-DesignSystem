"""Scenarios of DSShimmerAnimation (motion/shimmer.py):

- Defaults
- Creating it does not call back
- Enabling with hidden target does not run
- Showing enabled target starts animation
- Enabling with visible target starts immediately
- Position always moves forward at the same pace
- Set cycle applies while running
- Hiding target stops and restores the resting position
- Showing again resumes
- Disabling stops and restores the resting position
- Showing disabled target does not start
"""

import pytest
from PyQt6.QtWidgets import QWidget

from mc_designsystem.motion import DSShimmerAnimation
from tests.mocks import CallbackRecorderMock

RUNNING = DSShimmerAnimation.State.Running


@pytest.fixture
def target(qtbot):
    widget = QWidget()
    qtbot.addWidget(widget)
    return widget


@pytest.fixture
def positions():
    return CallbackRecorderMock()


@pytest.fixture
def shimmer(target, positions):
    return DSShimmerAnimation(target, positions)


class TestShimmerAnimation:
    def test_defaults(self, shimmer):
        # When / Then
        assert not shimmer.enabled
        assert shimmer.cycle_ms == 1500

    def test_creating_it_does_not_call_back(self, shimmer, positions):
        # When / Then
        assert len(positions) == 0

    def test_enabling_with_hidden_target_does_not_run(self, shimmer):
        # When
        shimmer.set_enabled(True)
        # Then
        assert shimmer.state() != RUNNING

    def test_showing_enabled_target_starts_animation(self, shimmer, target):
        # Given
        shimmer.set_enabled(True)
        # When
        target.show()
        # Then
        assert shimmer.state() == RUNNING

    def test_enabling_with_visible_target_starts_immediately(self, shimmer, target):
        # Given
        target.show()
        # When
        shimmer.set_enabled(True)
        # Then
        assert shimmer.state() == RUNNING

    def test_position_always_moves_forward_at_the_same_pace(
        self, shimmer, target, positions
    ):
        # Given
        shimmer.set_enabled(True)
        target.show()
        shimmer.pause()
        sampled = []
        # When
        for quarter in (1, 2, 3):
            shimmer.setCurrentTime(shimmer.cycle_ms * quarter // 4)
            sampled.append(positions[-1])
        # Then
        assert sampled == pytest.approx([0.25, 0.5, 0.75])

    def test_set_cycle_applies_while_running(self, shimmer, target):
        # Given
        shimmer.set_enabled(True)
        target.show()
        # When
        shimmer.set_cycle_ms(400)
        # Then
        assert shimmer.cycle_ms == 400
        assert shimmer.state() == RUNNING

    def test_hiding_target_stops_and_restores_the_resting_position(
        self, shimmer, target, positions
    ):
        # Given
        shimmer.set_enabled(True)
        target.show()
        # When
        target.hide()
        # Then
        assert shimmer.state() != RUNNING
        assert positions[-1] == 0.0

    def test_showing_again_resumes(self, shimmer, target):
        # Given
        shimmer.set_enabled(True)
        target.show()
        target.hide()
        # When
        target.show()
        # Then
        assert shimmer.state() == RUNNING

    def test_disabling_stops_and_restores_the_resting_position(
        self, shimmer, target, positions
    ):
        # Given
        shimmer.set_enabled(True)
        target.show()
        shimmer.pause()
        shimmer.setCurrentTime(shimmer.cycle_ms // 2)
        # When
        shimmer.set_enabled(False)
        # Then
        assert shimmer.state() != RUNNING
        assert positions[-1] == 0.0

    def test_showing_disabled_target_does_not_start(self, shimmer, target):
        # When
        target.show()
        # Then
        assert shimmer.state() != RUNNING
