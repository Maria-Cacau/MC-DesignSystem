"""Scenarios of DSStatusBar (components/status_bar/status_bar.py):

- Status bar defaults
- Blinking in constructor runs once shown
- Set blinking false stops
- Hiding dot pauses blink but keeps flag
- Showing dot again resumes blink
- Setters reflect
- Trailing none hides the label
- Dot color follows status
- Accessory is none by default
- Accessory sits between the text and the trailing, centered
- Accessory does not change the bar height
- Accessory stays on the right without trailing
- Set accessory replaces and deletes the previous one
- Set accessory none removes it
- Empty accessory takes no space
- Identifier names text and trailing
- Identifier names the accessory slot
"""

import pytest
from PyQt6.QtWidgets import QLabel, QPushButton, QWidget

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


def _rect(widget, bar):
    return widget.rect().translated(widget.mapTo(bar, widget.rect().topLeft()))


class TestStatusBarAccessory:
    @staticmethod
    def _show(bar):
        bar.resize(400, bar.height())
        bar.show()

    def test_accessory_is_none_by_default(self, make):
        # When / Then
        assert make("x").accessory is None

    def test_accessory_sits_between_the_text_and_the_trailing_centered(self, make):
        # Given
        button = QPushButton("Open")
        button.setFixedHeight(20)
        # When
        bar = make("Online", trailing="v1", accessory=button)
        self._show(bar)
        # Then
        assert bar.accessory is button
        rect = _rect(button, bar)
        assert rect.left() > _rect(bar._text_label, bar).right()
        assert rect.right() < _rect(bar._trailing_label, bar).left()
        assert rect.center().y() == pytest.approx(bar.height() / 2, abs=1)

    def test_accessory_does_not_change_the_bar_height(self, make):
        # Given
        bar = make("Online")
        height = bar.height()
        button = QPushButton("Open")
        button.setFixedHeight(24)
        # When
        bar.set_accessory(button)
        self._show(bar)
        # Then
        assert bar.height() == height
        assert bar.rect().contains(_rect(button, bar))

    def test_accessory_stays_on_the_right_without_trailing(self, make):
        # Given
        button = QPushButton("Open")
        # When
        bar = make("Online", accessory=button)
        self._show(bar)
        # Then
        right = bar.layout().contentsMargins().right()
        assert _rect(button, bar).right() == pytest.approx(bar.width() - right, abs=1)

    def test_set_accessory_replaces_and_deletes_the_previous_one(self, make, qtbot):
        # Given
        first, second = QPushButton("A"), QPushButton("B")
        bar = make("Online", accessory=first)
        destroyed = []
        first.destroyed.connect(lambda: destroyed.append(True))
        # When
        bar.set_accessory(second)
        # Then
        assert bar.accessory is second
        assert bar.isAncestorOf(second)
        qtbot.waitUntil(lambda: bool(destroyed), timeout=1000)

    def test_set_accessory_none_removes_it(self, make):
        # Given
        bar = make("Online", accessory=QPushButton("A"))
        # When
        bar.set_accessory(None)
        # Then
        assert bar.accessory is None
        assert bar.findChildren(QPushButton) == []

    def test_empty_accessory_takes_no_space(self, make):
        # Given
        bar = make("Online", trailing="v1", accessory=QPushButton("A"))
        # When
        bar.set_accessory(None)
        self._show(bar)
        # Then
        gap = bar.layout().spacing()
        never_used = make("Online", trailing="v1")
        self._show(never_used)
        for each in (bar, never_used):
            text = _rect(each._text_label, each)
            assert _rect(each._trailing_label, each).left() - text.right() - 1 == gap


class TestStatusBarIdentifier:
    def test_identifier_names_text_and_trailing(self, add):
        # When
        bar = add(DSStatusBar("Online", trailing="v1", identifier="status"))
        # Then
        assert bar.objectName() == "status"
        assert bar.findChild(QLabel, "status.text").text() == "Online"
        assert bar.findChild(QLabel, "status.trailing").text() == "v1"

    def test_identifier_names_the_accessory_slot(self, add):
        # Given
        button = QPushButton("Open")
        # When
        bar = add(DSStatusBar("Online", accessory=button, identifier="status"))
        # Then
        slot = bar.findChild(QWidget, "status.accessory")
        assert slot is not None
        assert slot.isAncestorOf(button)
