"""Scenarios of DSHoverable (helpers/hover/hoverable.py):

- Initial state is neither hovered nor pressed
- Enter marks hover and leave clears it
- Left press marks pressed and left release clears it
- Other mouse buttons are ignored
- Right release does not clear a left press
- Hide resets hover and pressed
- Disable resets hover and pressed
- Enabling again keeps the state cleared
- Hover hook runs only when hover changes
- Press hook runs only when pressed changes
- Hide with nothing to reset runs no hook
- Hide runs each hook once
- State is kept per instance
"""

import pytest
from PyQt6.QtCore import QEvent, QPointF, Qt
from PyQt6.QtGui import QEnterEvent

from tests.mocks import HoverableHostSpy


def enter(widget):
    point = QPointF(1, 1)
    widget.enterEvent(QEnterEvent(point, point, point))


def leave(widget):
    widget.leaveEvent(QEvent(QEvent.Type.Leave))


@pytest.fixture
def host(qtbot):
    widget = HoverableHostSpy()
    qtbot.addWidget(widget)
    widget.show()
    qtbot.waitExposed(widget)
    qtbot.wait(10)
    leave(widget)
    widget.hover_changes = 0
    return widget


class TestHoverable:
    def test_initial_state_is_neither_hovered_nor_pressed(self, host):
        # When / Then
        assert not host.is_hovered
        assert not host.is_pressed

    def test_enter_marks_hover_and_leave_clears_it(self, host):
        # When
        enter(host)
        # Then
        assert host.is_hovered
        # When
        leave(host)
        # Then
        assert not host.is_hovered

    def test_left_press_marks_pressed_and_left_release_clears_it(self, host, qtbot):
        # When
        qtbot.mousePress(host, Qt.MouseButton.LeftButton)
        # Then
        assert host.is_pressed
        # When
        qtbot.mouseRelease(host, Qt.MouseButton.LeftButton)
        # Then
        assert not host.is_pressed

    @pytest.mark.parametrize(
        "button", [Qt.MouseButton.RightButton, Qt.MouseButton.MiddleButton]
    )
    def test_other_mouse_buttons_are_ignored(self, host, qtbot, button):
        # When
        qtbot.mousePress(host, button)
        # Then
        assert not host.is_pressed
        assert host.press_changes == 0
        # When
        qtbot.mouseRelease(host, button)
        # Then
        assert not host.is_pressed
        assert host.press_changes == 0

    def test_right_release_does_not_clear_a_left_press(self, host, qtbot):
        # Given
        qtbot.mousePress(host, Qt.MouseButton.LeftButton)
        # When
        qtbot.mouseRelease(host, Qt.MouseButton.RightButton)
        # Then
        assert host.is_pressed

    def test_hide_resets_hover_and_pressed(self, host, qtbot):
        # Given
        enter(host)
        qtbot.mousePress(host, Qt.MouseButton.LeftButton)
        # When
        host.hide()
        # Then
        assert not host.is_hovered
        assert not host.is_pressed

    def test_disable_resets_hover_and_pressed(self, host, qtbot):
        # Given
        enter(host)
        qtbot.mousePress(host, Qt.MouseButton.LeftButton)
        # When
        host.setEnabled(False)
        # Then
        assert not host.is_hovered
        assert not host.is_pressed

    def test_enabling_again_keeps_the_state_cleared(self, host):
        # Given
        enter(host)
        host.setEnabled(False)
        # When
        host.setEnabled(True)
        # Then
        assert not host.is_hovered
        assert not host.is_pressed
        assert host.hover_changes == 2

    def test_hover_hook_runs_only_when_hover_changes(self, host, qtbot):
        # When
        enter(host)
        enter(host)
        # Then
        assert host.hover_changes == 1
        # When
        qtbot.mousePress(host, Qt.MouseButton.LeftButton)
        # Then
        assert host.hover_changes == 1
        # When
        leave(host)
        leave(host)
        # Then
        assert host.hover_changes == 2

    def test_press_hook_runs_only_when_pressed_changes(self, host, qtbot):
        # When
        qtbot.mousePress(host, Qt.MouseButton.LeftButton)
        qtbot.mousePress(host, Qt.MouseButton.LeftButton)
        # Then
        assert host.press_changes == 1
        # When
        enter(host)
        # Then
        assert host.press_changes == 1
        # When
        qtbot.mouseRelease(host, Qt.MouseButton.LeftButton)
        # Then
        assert host.press_changes == 2

    def test_hide_with_nothing_to_reset_runs_no_hook(self, host):
        # When
        host.hide()
        # Then
        assert host.hover_changes == 0
        assert host.press_changes == 0

    def test_hide_runs_each_hook_once(self, host, qtbot):
        # Given
        enter(host)
        qtbot.mousePress(host, Qt.MouseButton.LeftButton)
        # When
        host.hide()
        # Then
        assert host.hover_changes == 2
        assert host.press_changes == 2

    def test_state_is_kept_per_instance(self, host, qtbot):
        # Given
        other = HoverableHostSpy()
        qtbot.addWidget(other)
        # When
        enter(host)
        qtbot.mousePress(host, Qt.MouseButton.LeftButton)
        # Then
        assert host.is_hovered
        assert host.is_pressed
        assert not other.is_hovered
        assert not other.is_pressed
        assert (other.hover_changes, other.press_changes) == (0, 0)
        # When
        enter(other)
        leave(host)
        # Then
        assert other.is_hovered
        assert not host.is_hovered
