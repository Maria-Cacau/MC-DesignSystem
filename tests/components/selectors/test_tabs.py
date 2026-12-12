"""Scenarios of DSTabs (components/selectors/tabs.py):

TestTabsCurrent:
- Current defaults to first enabled
- Explicit current
- Construction errors
- Setter errors
- Set current to same key does not emit
- Set current emits the key
- Set current on disabled option is ignored

TestTabsInteraction:
- Click on disabled option is ignored
- Click emits and click on current does not
- Arrows skip disabled and stop at edges
- Activation keys on selected tab do nothing
- Current is kept when disabled

TestTabsAnimation:
- Animation runs when switching while animated
- Set animated false jumps indicator
- Animated false in constructor
- Zero duration jumps indicator
- Animation ms
- Set animation ms updates animation

TestTabsAppearance:
- Inherits selector base
- Size hint and height
- Default and custom palette

TestTabsFocusRing:
- Focus ring depends on focus reason
- Focus out hides ring
- Click leaves no ring and arrow afterwards shows it
"""

import pytest
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QColor

from mc_designsystem.components import DSOption, DSPalette, DSSelectorBase, DSTabs
from tests.helpers.animation import is_running
from tests.mocks import SignalRecorderMock


def opts():
    return [DSOption("a", "A"), DSOption("b", "B", enabled=False), DSOption("c", "C")]


@pytest.fixture
def make(qtbot):
    def build(options=None, show=False, **kwargs):
        tabs = DSTabs(options or opts(), **kwargs)
        qtbot.addWidget(tabs)
        if show:
            tabs.resize(300, tabs.height())
            tabs.show()
        return tabs

    return build


@pytest.fixture
def tabs(make):
    return make(show=True)


@pytest.fixture
def emitted(tabs):
    return SignalRecorderMock(tabs.current_changed)


def click(qtbot, tabs, index):
    qtbot.mouseClick(
        tabs, Qt.MouseButton.LeftButton, pos=tabs._option_rect(index).center().toPoint()
    )


@pytest.fixture
def focusable(make, qtbot):
    tabs = make(show=True)
    tabs.activateWindow()
    qtbot.waitUntil(tabs.isActiveWindow)
    tabs.clearFocus()
    return tabs


class TestTabsCurrent:
    def test_current_defaults_to_first_enabled(self, make):
        # When / Then
        assert make().current_key == "a"
        assert make([DSOption("x", "X", False), DSOption("y", "Y")]).current_key == "y"

    def test_explicit_current(self, make):
        # When / Then
        assert make(current="c").current_key == "c"

    @pytest.mark.parametrize(
        "kwargs",
        [
            {"options": [DSOption("a", "A"), DSOption("a", "B")]},
            {"options": []},
            {"current": "zz"},
            {"animation_ms": -5},
        ],
        ids=["duplicate-keys", "empty", "unknown-current", "negative-animation"],
    )
    def test_construction_errors(self, qtbot, kwargs):
        # When
        kwargs.setdefault("options", opts())
        # When / Then
        with pytest.raises(ValueError):
            DSTabs(**kwargs)

    @pytest.mark.parametrize(
        "call",
        [
            lambda t: t.set_current("zz"),
            lambda t: t.set_option_enabled("zz", True),
            lambda t: t.set_animation_ms(-1),
        ],
        ids=["set_current", "set_option_enabled", "set_animation_ms"],
    )
    def test_setter_errors(self, tabs, call):
        # When / Then
        with pytest.raises(ValueError):
            call(tabs)

    def test_set_current_to_same_key_does_not_emit(self, tabs, qtbot):
        # When / Then
        with qtbot.assertNotEmitted(tabs.current_changed):
            tabs.set_current("a")

    def test_set_current_emits_the_key(self, tabs, qtbot):
        # When
        with qtbot.waitSignal(tabs.current_changed) as blocker:
            tabs.set_current("c")
        # Then
        assert blocker.args == ["c"]
        assert tabs.current_key == "c"

    def test_set_current_on_disabled_option_is_ignored(self, tabs, qtbot):
        # When / Then
        with qtbot.assertNotEmitted(tabs.current_changed):
            tabs.set_current("b")
        # Then
        assert tabs.current_key == "a"


class TestTabsInteraction:
    def test_click_on_disabled_option_is_ignored(self, tabs, qtbot, emitted):
        # When
        click(qtbot, tabs, 1)
        # Then
        assert tabs.current_key == "a"
        assert emitted == []

    def test_click_emits_and_click_on_current_does_not(self, tabs, qtbot, emitted):
        # When
        click(qtbot, tabs, 2)
        # Then
        assert emitted == ["c"]
        assert tabs.current_key == "c"
        # When
        click(qtbot, tabs, 2)
        # Then
        assert emitted == ["c"]

    def test_arrows_skip_disabled_and_stop_at_edges(self, tabs, qtbot, emitted):
        # When
        tabs.set_current("c")
        emitted.clear()
        qtbot.keyClick(tabs, Qt.Key.Key_Left)
        # Then
        assert tabs.current_key == "a"
        assert emitted == ["a"]
        # When
        qtbot.keyClick(tabs, Qt.Key.Key_Left)
        # Then
        assert emitted == ["a"]
        # When
        qtbot.keyClick(tabs, Qt.Key.Key_Right)
        # Then
        assert tabs.current_key == "c"

    @pytest.mark.parametrize(
        "key",
        [Qt.Key.Key_Space, Qt.Key.Key_Return, Qt.Key.Key_Enter],
        ids=["space", "return", "enter"],
    )
    def test_activation_keys_on_selected_tab_do_nothing(
        self, tabs, qtbot, emitted, key
    ):
        # When
        qtbot.keyClick(tabs, key)
        # Then
        assert tabs.current_key == "a"
        assert emitted == []

    def test_current_is_kept_when_disabled(self, tabs):
        # Given
        tabs.set_current("c")
        # When
        tabs.set_option_enabled("c", False)
        # Then
        assert tabs.current_key == "c"


class TestTabsAnimation:
    def test_animation_runs_when_switching_while_animated(self, tabs):
        # When
        tabs.set_current("c")
        # Then
        assert is_running(tabs)

    def test_set_animated_false_jumps_indicator(self, tabs):
        # Given
        tabs.set_animated(False)
        # When
        tabs.set_current("c")
        # Then
        assert tabs.animated is False
        assert not is_running(tabs)
        assert tabs._indicator_rect == tabs._option_rect(2)

    def test_animated_false_in_constructor(self, make):
        # When / Then
        assert make(animated=False).animated is False

    def test_zero_duration_jumps_indicator(self, tabs):
        # Given
        tabs.set_animation_ms(0)
        # When
        tabs.set_current("c")
        # Then
        assert not is_running(tabs)
        assert tabs._indicator_rect == tabs._option_rect(2)

    @pytest.mark.parametrize(
        ("kwargs", "expected"),
        [({}, 150), ({"animation_ms": 400}, 400), ({"animation_ms": 0}, 0)],
        ids=["default", "constructor", "zero"],
    )
    def test_animation_ms(self, make, kwargs, expected):
        # When / Then
        assert make(**kwargs).animation_ms == expected

    def test_set_animation_ms_updates_animation(self, tabs):
        # When
        tabs.set_animation_ms(300)
        # Then
        assert tabs.animation_ms == 300
        assert tabs._animation.duration() == 300


class TestTabsAppearance:
    def test_inherits_selector_base(self, tabs):
        # When / Then
        assert isinstance(tabs, DSSelectorBase)

    def test_size_hint_and_height(self, tabs):
        # When / Then
        assert tabs.minimumSizeHint().width() > 0
        assert tabs.height() == 36

    def test_default_and_custom_palette(self, make):
        # When / Then
        assert make().palette == DSPalette()
        # Given
        custom = DSPalette(surface_subtle=QColor("#111111"))
        # When
        tabs = make(palette=custom)
        # Then
        assert tabs.palette is custom
        assert tabs.palette.text_muted == DSPalette().text_muted


class TestTabsFocusRing:
    @pytest.mark.parametrize(
        ("reason", "expected"),
        [
            (Qt.FocusReason.TabFocusReason, True),
            (Qt.FocusReason.BacktabFocusReason, True),
            (Qt.FocusReason.MouseFocusReason, False),
        ],
        ids=["tab", "backtab", "mouse"],
    )
    def test_focus_ring_depends_on_focus_reason(self, focusable, reason, expected):
        # When
        focusable.setFocus(reason)
        # Then
        assert focusable.shows_focus_ring is expected

    def test_focus_out_hides_ring(self, focusable):
        # Given
        focusable.setFocus(Qt.FocusReason.TabFocusReason)
        # When
        focusable.clearFocus()
        # Then
        assert not focusable.shows_focus_ring

    def test_click_leaves_no_ring_and_arrow_afterwards_shows_it(self, focusable, qtbot):
        # When
        focusable.setFocus(Qt.FocusReason.MouseFocusReason)
        click(qtbot, focusable, 2)
        # Then
        assert not focusable.shows_focus_ring
        # When
        qtbot.keyClick(focusable, Qt.Key.Key_Left)
        # Then
        assert focusable.shows_focus_ring
