import pytest
from PyQt6.QtGui import QColor

from mc_designsystem.components import DSDot, DSStatusBar
from mc_designsystem.motion import DSBlinkAnimation
from mc_designsystem.tokens import DSStatusType

RUNNING = DSBlinkAnimation.State.Running
STOPPED = DSBlinkAnimation.State.Stopped


@pytest.fixture
def make(qtbot):
    def build(*args, **kwargs):
        bar = DSStatusBar(*args, **kwargs)
        qtbot.addWidget(bar)
        return bar

    return build


def test_dot_defaults_and_setters(qtbot):
    color = QColor("#123456")
    dot = DSDot(color)
    qtbot.addWidget(dot)
    assert dot.color == color
    assert dot.diameter == 6
    dot.set_color(QColor("#654321"))
    dot.set_diameter(8)
    assert dot.color == QColor("#654321")
    assert dot.diameter == 8
    assert dot.minimumWidth() == dot.maximumWidth() == 8


def test_dot_owns_a_blink_animation(qtbot):
    dot = DSDot(QColor("black"))
    qtbot.addWidget(dot)
    assert isinstance(dot.blink, DSBlinkAnimation)


def test_status_bar_defaults(make):
    bar = make()
    assert bar.text == ""
    assert bar.status is DSStatusType.SUCCESS
    assert bar.trailing is None
    assert bar.dot_visible
    assert not bar.blinking


def test_blinking_in_constructor_runs_once_shown(make):
    bar = make("x", blinking=True)
    bar.show()
    assert bar._dot.blink.state() == RUNNING


def test_set_blinking_false_stops(make):
    bar = make("x", blinking=True)
    bar.show()
    bar.set_blinking(False)
    assert bar._dot.blink.state() != RUNNING
    assert bar.blinking is False


def test_hiding_dot_pauses_blink_but_keeps_flag(make):
    bar = make("x", blinking=True)
    bar.show()
    bar.set_dot_visible(False)
    assert bar.blinking
    assert bar._dot.blink.state() == STOPPED
    assert not bar.dot_visible


def test_showing_dot_again_resumes_blink(make):
    bar = make("x", blinking=True)
    bar.show()
    bar.set_dot_visible(False)
    bar.set_dot_visible(True)
    assert bar._dot.blink.state() == RUNNING
    assert bar.dot_visible


def test_setters_reflect(make):
    bar = make()
    bar.set_text("Online")
    bar.set_status(DSStatusType.WARNING)
    bar.set_trailing("12:00")
    assert bar.text == "Online"
    assert bar.status is DSStatusType.WARNING
    assert bar.trailing == "12:00"


def test_trailing_none_hides_the_label(make):
    bar = make(trailing="12:00")
    bar.show()
    bar.set_trailing(None)
    assert bar.trailing is None
    assert not bar._trailing_label.isVisibleTo(bar)


def test_dot_color_follows_status(make):
    bar = make()
    bar.set_status(DSStatusType.ERROR)
    assert bar._dot.color == DSStatusType.ERROR.color
