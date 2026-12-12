import pytest
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QColor

from mc_designsystem.components import DSOption, DSPalette, DSSelectorBase, DSTabs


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
    values = []
    tabs.current_changed.connect(values.append)
    return values


def click(qtbot, tabs, index):
    qtbot.mouseClick(
        tabs, Qt.MouseButton.LeftButton, pos=tabs._option_rect(index).center().toPoint()
    )


def is_running(tabs):
    return tabs._animation.state().name == "Running"


def test_current_defaults_to_first_enabled(make):
    assert make().current_key == "a"
    assert make([DSOption("x", "X", False), DSOption("y", "Y")]).current_key == "y"


def test_explicit_current(make):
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
def test_construction_errors(qtbot, kwargs):
    kwargs.setdefault("options", opts())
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
def test_setter_errors(tabs, call):
    with pytest.raises(ValueError):
        call(tabs)


def test_set_current_to_same_key_does_not_emit(tabs, qtbot):
    with qtbot.assertNotEmitted(tabs.current_changed):
        tabs.set_current("a")


def test_set_current_emits_the_key(tabs, qtbot):
    with qtbot.waitSignal(tabs.current_changed) as blocker:
        tabs.set_current("c")
    assert blocker.args == ["c"]
    assert tabs.current_key == "c"


def test_set_current_on_disabled_option_is_ignored(tabs, qtbot):
    with qtbot.assertNotEmitted(tabs.current_changed):
        tabs.set_current("b")
    assert tabs.current_key == "a"


def test_click_on_disabled_option_is_ignored(tabs, qtbot, emitted):
    click(qtbot, tabs, 1)
    assert tabs.current_key == "a"
    assert emitted == []


def test_click_emits_and_click_on_current_does_not(tabs, qtbot, emitted):
    click(qtbot, tabs, 2)
    assert emitted == ["c"]
    assert tabs.current_key == "c"
    click(qtbot, tabs, 2)
    assert emitted == ["c"]


def test_arrows_skip_disabled_and_stop_at_edges(tabs, qtbot, emitted):
    tabs.set_current("c")
    emitted.clear()
    qtbot.keyClick(tabs, Qt.Key.Key_Left)
    assert tabs.current_key == "a"
    assert emitted == ["a"]
    qtbot.keyClick(tabs, Qt.Key.Key_Left)
    assert emitted == ["a"]
    qtbot.keyClick(tabs, Qt.Key.Key_Right)
    assert tabs.current_key == "c"


@pytest.mark.parametrize(
    "key",
    [Qt.Key.Key_Space, Qt.Key.Key_Return, Qt.Key.Key_Enter],
    ids=["space", "return", "enter"],
)
def test_activation_keys_on_selected_tab_do_nothing(tabs, qtbot, emitted, key):
    qtbot.keyClick(tabs, key)
    assert tabs.current_key == "a"
    assert emitted == []


def test_current_is_kept_when_disabled(tabs):
    tabs.set_current("c")
    tabs.set_option_enabled("c", False)
    assert tabs.current_key == "c"


def test_animation_runs_when_switching_while_animated(tabs):
    tabs.set_current("c")
    assert is_running(tabs)


def test_set_animated_false_jumps_indicator(tabs):
    tabs.set_animated(False)
    tabs.set_current("c")
    assert tabs.animated is False
    assert not is_running(tabs)
    assert tabs._indicator_rect == tabs._option_rect(2)


def test_animated_false_in_constructor(make):
    assert make(animated=False).animated is False


def test_zero_duration_jumps_indicator(tabs):
    tabs.set_animation_ms(0)
    tabs.set_current("c")
    assert not is_running(tabs)
    assert tabs._indicator_rect == tabs._option_rect(2)


@pytest.mark.parametrize(
    ("kwargs", "expected"),
    [({}, 150), ({"animation_ms": 400}, 400), ({"animation_ms": 0}, 0)],
    ids=["default", "constructor", "zero"],
)
def test_animation_ms(make, kwargs, expected):
    assert make(**kwargs).animation_ms == expected


def test_set_animation_ms_updates_animation(tabs):
    tabs.set_animation_ms(300)
    assert tabs.animation_ms == 300
    assert tabs._animation.duration() == 300


def test_inherits_selector_base(tabs):
    assert isinstance(tabs, DSSelectorBase)


def test_size_hint_and_height(tabs):
    assert tabs.minimumSizeHint().width() > 0
    assert tabs.height() == 36


def test_default_and_custom_palette(make):
    assert make().palette == DSPalette()
    custom = DSPalette(surface_subtle=QColor("#111111"))
    tabs = make(palette=custom)
    assert tabs.palette is custom
    assert tabs.palette.text_muted == DSPalette().text_muted


@pytest.fixture
def focusable(make, qtbot):
    tabs = make(show=True)
    tabs.activateWindow()
    qtbot.waitUntil(tabs.isActiveWindow)
    tabs.clearFocus()
    return tabs


@pytest.mark.parametrize(
    ("reason", "expected"),
    [
        (Qt.FocusReason.TabFocusReason, True),
        (Qt.FocusReason.BacktabFocusReason, True),
        (Qt.FocusReason.MouseFocusReason, False),
    ],
    ids=["tab", "backtab", "mouse"],
)
def test_focus_ring_depends_on_focus_reason(focusable, reason, expected):
    focusable.setFocus(reason)
    assert focusable.shows_focus_ring is expected


def test_focus_out_hides_ring(focusable):
    focusable.setFocus(Qt.FocusReason.TabFocusReason)
    focusable.clearFocus()
    assert not focusable.shows_focus_ring


def test_click_leaves_no_ring_and_arrow_afterwards_shows_it(focusable, qtbot):
    focusable.setFocus(Qt.FocusReason.MouseFocusReason)
    click(qtbot, focusable, 2)
    assert not focusable.shows_focus_ring
    qtbot.keyClick(focusable, Qt.Key.Key_Left)
    assert focusable.shows_focus_ring
