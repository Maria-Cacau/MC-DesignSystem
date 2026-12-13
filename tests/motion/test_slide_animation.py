"""Scenarios of DSSlideAnimation (motion/slide.py):

- Defaults
- Creating it does not call back
- Enabling with hidden target does not run
- Showing enabled target starts animation
- Enabling with visible target starts immediately
- Position goes to 1.0 at half the cycle and back to 0.0 at the end
- Each way eases the same at both ends
- Set cycle applies while running
- Hiding target stops and restores the resting position
- Showing again resumes
- Disabling stops and restores the resting position
- Showing disabled target does not start
"""

import pytest
from PyQt6.QtWidgets import QWidget

from mc_designsystem.motion import DSSlideAnimation
from tests.mocks import CallbackRecorderMock

RUNNING = DSSlideAnimation.State.Running


@pytest.fixture
def target(qtbot):
    widget = QWidget()
    qtbot.addWidget(widget)
    return widget


@pytest.fixture
def positions():
    return CallbackRecorderMock()


@pytest.fixture
def slide(target, positions):
    return DSSlideAnimation(target, positions)


class TestSlideAnimation:
    def test_defaults(self, slide):
        # When / Then
        assert not slide.enabled
        assert slide.cycle_ms == 2000

    def test_creating_it_does_not_call_back(self, slide, positions):
        # When / Then
        assert len(positions) == 0

    def test_enabling_with_hidden_target_does_not_run(self, slide):
        # When
        slide.set_enabled(True)
        # Then
        assert slide.state() != RUNNING

    def test_showing_enabled_target_starts_animation(self, slide, target):
        # Given
        slide.set_enabled(True)
        # When
        target.show()
        # Then
        assert slide.state() == RUNNING

    def test_enabling_with_visible_target_starts_immediately(self, slide, target):
        # Given
        target.show()
        # When
        slide.set_enabled(True)
        # Then
        assert slide.state() == RUNNING

    def test_position_goes_to_one_at_half_the_cycle_and_back_to_zero(
        self, slide, target, positions
    ):
        # Given
        slide.set_enabled(True)
        target.show()
        slide.pause()
        # When
        slide.setCurrentTime(slide.cycle_ms // 2)
        # Then
        assert positions[-1] == pytest.approx(1.0)
        # When
        slide.setCurrentTime(slide.cycle_ms // 4)
        quarter = positions[-1]
        slide.setCurrentTime(slide.cycle_ms * 3 // 4)
        # Then
        assert 0.0 < quarter < 1.0
        assert positions[-1] == pytest.approx(quarter)
        # When
        slide.setCurrentTime(slide.cycle_ms)
        # Then
        assert positions[-1] == pytest.approx(0.0)

    def test_each_way_eases_the_same_at_both_ends(self, slide, target, positions):
        # Given
        slide.set_enabled(True)
        target.show()
        slide.pause()
        sampled = []
        # When
        for eighth in (1, 2, 3):
            slide.setCurrentTime(slide.cycle_ms * eighth // 8)
            sampled.append(positions[-1])
        # Then
        assert sampled[1] == pytest.approx(0.5)
        assert sampled[0] == pytest.approx(1.0 - sampled[2])
        assert sampled[0] < 0.25

    def test_set_cycle_applies_while_running(self, slide, target):
        # Given
        slide.set_enabled(True)
        target.show()
        # When
        slide.set_cycle_ms(400)
        # Then
        assert slide.cycle_ms == 400
        assert slide.state() == RUNNING

    def test_hiding_target_stops_and_restores_the_resting_position(
        self, slide, target, positions
    ):
        # Given
        slide.set_enabled(True)
        target.show()
        # When
        target.hide()
        # Then
        assert slide.state() != RUNNING
        assert positions[-1] == 0.0

    def test_showing_again_resumes(self, slide, target):
        # Given
        slide.set_enabled(True)
        target.show()
        target.hide()
        # When
        target.show()
        # Then
        assert slide.state() == RUNNING

    def test_disabling_stops_and_restores_the_resting_position(
        self, slide, target, positions
    ):
        # Given
        slide.set_enabled(True)
        target.show()
        slide.pause()
        slide.setCurrentTime(slide.cycle_ms // 2)
        # When
        slide.set_enabled(False)
        # Then
        assert slide.state() != RUNNING
        assert positions[-1] == 0.0

    def test_showing_disabled_target_does_not_start(self, slide, target):
        # When
        target.show()
        # Then
        assert slide.state() != RUNNING
