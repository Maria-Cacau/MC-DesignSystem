"""Scenarios of DSStatusBar (components/status_bar/status_bar.py):

- Status bar defaults
- Blinking in constructor runs once shown
- Set blinking false stops
- Hiding dot pauses blink but keeps flag
- Showing dot again resumes blink
- Setters reflect
- Trailing none hides the label
- Dot color follows status
- Identifier names text and trailing
"""

import pytest
from PyQt6.QtWidgets import QLabel

from mc_designsystem.components import DSStatusBar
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


class TestStatusBar:
    def test_status_bar_defaults(self, make):
        # When
        bar = make()
        # Then
        assert bar.text == ""
        assert bar.status is DSStatusType.SUCCESS
        assert bar.trailing is None
        assert bar.dot_visible
        assert not bar.blinking

    def test_blinking_in_constructor_runs_once_shown(self, make):
        # Given
        bar = make("x", blinking=True)
        bar.show()
        # When / Then
        assert bar._dot.blink.state() == RUNNING

    def test_set_blinking_false_stops(self, make):
        # Given
        bar = make("x", blinking=True)
        bar.show()
        # When
        bar.set_blinking(False)
        # Then
        assert bar._dot.blink.state() != RUNNING
        assert bar.blinking is False

    def test_hiding_dot_pauses_blink_but_keeps_flag(self, make):
        # Given
        bar = make("x", blinking=True)
        bar.show()
        # When
        bar.set_dot_visible(False)
        # Then
        assert bar.blinking
        assert bar._dot.blink.state() == STOPPED
        assert not bar.dot_visible

    def test_showing_dot_again_resumes_blink(self, make):
        # Given
        bar = make("x", blinking=True)
        bar.show()
        bar.set_dot_visible(False)
        # When
        bar.set_dot_visible(True)
        # Then
        assert bar._dot.blink.state() == RUNNING
        assert bar.dot_visible

    def test_setters_reflect(self, make):
        # Given
        bar = make()
        # When
        bar.set_text("Online")
        bar.set_status(DSStatusType.WARNING)
        bar.set_trailing("12:00")
        # Then
        assert bar.text == "Online"
        assert bar.status is DSStatusType.WARNING
        assert bar.trailing == "12:00"

    def test_trailing_none_hides_the_label(self, make):
        # Given
        bar = make(trailing="12:00")
        bar.show()
        # When
        bar.set_trailing(None)
        # Then
        assert bar.trailing is None
        assert not bar._trailing_label.isVisibleTo(bar)

    def test_dot_color_follows_status(self, make):
        # Given
        bar = make()
        # When
        bar.set_status(DSStatusType.ERROR)
        # Then
        assert bar._dot.color == DSStatusType.ERROR.color


class TestStatusBarIdentifier:
    def test_identifier_names_text_and_trailing(self, add):
        # When
        bar = add(DSStatusBar("Online", trailing="v1", identifier="status"))
        # Then
        assert bar.objectName() == "status"
        assert bar.findChild(QLabel, "status.text").text() == "Online"
        assert bar.findChild(QLabel, "status.trailing").text() == "v1"
