import pytest
from PyQt6.QtWidgets import QWidget

from mc_designsystem.motion import DSBlinkAnimation

RUNNING = DSBlinkAnimation.State.Running


@pytest.fixture
def target(qtbot):
    widget = QWidget()
    qtbot.addWidget(widget)
    return widget


@pytest.fixture
def alphas():
    return []


@pytest.fixture
def blink(target, alphas):
    return DSBlinkAnimation(target, alphas.append)


def test_defaults(blink):
    assert not blink.enabled
    assert blink.cycle_ms == 1000
    assert blink.min_alpha == 0.3


def test_enabling_with_hidden_target_does_not_run(blink):
    blink.set_enabled(True)
    assert blink.state() != RUNNING


def test_showing_enabled_target_starts_animation(blink, target):
    blink.set_enabled(True)
    target.show()
    assert blink.state() == RUNNING


def test_enabling_with_visible_target_starts_immediately(blink, target):
    target.show()
    blink.set_enabled(True)
    assert blink.state() == RUNNING


def test_setters_apply_while_running(blink, target):
    blink.set_enabled(True)
    target.show()
    blink.set_cycle_ms(400)
    blink.set_min_alpha(0.6)
    assert blink.cycle_ms == 400
    assert blink.min_alpha == 0.6
    assert blink.state() == RUNNING


@pytest.mark.parametrize("alpha", [-0.1, 1.5])
def test_min_alpha_out_of_range_raises_and_keeps_value(blink, alpha):
    with pytest.raises(ValueError):
        blink.set_min_alpha(alpha)
    assert blink.min_alpha == 0.3


def test_hiding_target_stops_and_restores_full_alpha(blink, target, alphas):
    blink.set_enabled(True)
    target.show()
    target.hide()
    assert blink.state() != RUNNING
    assert alphas[-1] == 1.0


def test_showing_again_resumes(blink, target):
    blink.set_enabled(True)
    target.show()
    target.hide()
    target.show()
    assert blink.state() == RUNNING


def test_disabling_stops_and_restores_full_alpha(blink, target, alphas):
    blink.set_enabled(True)
    target.show()
    blink.set_enabled(False)
    assert blink.state() != RUNNING
    assert alphas[-1] == 1.0


def test_showing_disabled_target_does_not_start(blink, target):
    target.show()
    assert blink.state() != RUNNING
