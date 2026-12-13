"""Scenarios of DSBlinkAnimation (motion/blink.py):

- Defaults
- Creating it does not call back
- Enabling with hidden target does not run
- Showing enabled target starts animation
- Enabling with visible target starts immediately
- Setters apply while running
- Min alpha out of range raises and keeps value
- Hiding target stops and restores full alpha
- Showing again resumes
- Disabling stops and restores full alpha
- Showing disabled target does not start
"""

import pytest
from PyQt6.QtWidgets import QWidget

from mc_designsystem.motion import DSBlinkAnimation
from tests.mocks import CallbackRecorderMock

RUNNING = DSBlinkAnimation.State.Running


@pytest.fixture
def target(qtbot):
    widget = QWidget()
    qtbot.addWidget(widget)
    return widget


@pytest.fixture
def alphas():
    return CallbackRecorderMock()


@pytest.fixture
def blink(target, alphas):
    return DSBlinkAnimation(target, alphas)


class TestBlinkAnimation:
    def test_defaults(self, blink):
        # When / Then
        assert not blink.enabled
        assert blink.cycle_ms == 1000
        assert blink.min_alpha == 0.3

    def test_creating_it_does_not_call_back(self, blink, alphas):
        # When / Then
        assert len(alphas) == 0

    def test_enabling_with_hidden_target_does_not_run(self, blink):
        # When
        blink.set_enabled(True)
        # Then
        assert blink.state() != RUNNING

    def test_showing_enabled_target_starts_animation(self, blink, target):
        # Given
        blink.set_enabled(True)
        # When
        target.show()
        # Then
        assert blink.state() == RUNNING

    def test_enabling_with_visible_target_starts_immediately(self, blink, target):
        # Given
        target.show()
        # When
        blink.set_enabled(True)
        # Then
        assert blink.state() == RUNNING

    def test_setters_apply_while_running(self, blink, target):
        # Given
        blink.set_enabled(True)
        target.show()
        # When
        blink.set_cycle_ms(400)
        blink.set_min_alpha(0.6)
        # Then
        assert blink.cycle_ms == 400
        assert blink.min_alpha == 0.6
        assert blink.state() == RUNNING

    @pytest.mark.parametrize("alpha", [-0.1, 1.5])
    def test_min_alpha_out_of_range_raises_and_keeps_value(self, blink, alpha):
        # When / Then
        with pytest.raises(ValueError):
            blink.set_min_alpha(alpha)
        # Then
        assert blink.min_alpha == 0.3

    def test_hiding_target_stops_and_restores_full_alpha(self, blink, target, alphas):
        # Given
        blink.set_enabled(True)
        target.show()
        # When
        target.hide()
        # Then
        assert blink.state() != RUNNING
        assert alphas[-1] == 1.0

    def test_showing_again_resumes(self, blink, target):
        # Given
        blink.set_enabled(True)
        target.show()
        target.hide()
        # When
        target.show()
        # Then
        assert blink.state() == RUNNING

    def test_disabling_stops_and_restores_full_alpha(self, blink, target, alphas):
        # Given
        blink.set_enabled(True)
        target.show()
        # When
        blink.set_enabled(False)
        # Then
        assert blink.state() != RUNNING
        assert alphas[-1] == 1.0

    def test_showing_disabled_target_does_not_start(self, blink, target):
        # When
        target.show()
        # Then
        assert blink.state() != RUNNING
