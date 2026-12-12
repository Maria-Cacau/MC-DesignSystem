import pytest
from PyQt6.QtCore import QObject, pyqtSignal

from mc_designsystem.components import DSCheckbox, DSOption, DSSegmented
from mc_designsystem.helpers import DSSelectable
from mc_designsystem.helpers.selection import DSSelectable as DSSelectableFromSelection

A = DSOption("a", "A")
B = DSOption("b", "B")
C = DSOption("c", "C")
D = DSOption("d", "D", enabled=False)


class Host(DSSelectable, QObject):
    selection_changed = pyqtSignal(tuple)

    def __init__(self):
        super().__init__()
        self._init_selectable((), True, True)
        self.hook_calls = 0

    def _on_selection_changed(self):
        self.hook_calls += 1


@pytest.fixture
def host():
    return Host()


@pytest.fixture
def loaded(host):
    host.set_options([A, B, C, D])
    emitted = []
    host.selection_changed.connect(emitted.append)
    return host, emitted


def test_exported_from_both_levels():
    assert DSSelectable is DSSelectableFromSelection


def test_initial_state_is_empty(host):
    assert host.options == ()
    assert host.selected_options == ()
    assert host.multiple
    assert host.allow_empty


def test_set_options_stores_options(host):
    host.set_options([A, B, C, D])
    assert host.options == (A, B, C, D)


def test_duplicate_keys_raise_and_keep_options(loaded):
    host, _ = loaded
    with pytest.raises(ValueError):
        host.set_options([A, DSOption("a", "dup")])
    assert host.options == (A, B, C, D)


def test_toggle_keeps_option_order_and_emits_instances(loaded):
    host, emitted = loaded
    host.toggle("b")
    host.toggle(A)
    assert host.selected_options == (A, B)
    assert emitted[-1] == (A, B)
    assert emitted[-1][0] is A


def test_toggle_twice_deselects(loaded):
    host, emitted = loaded
    host.set_selected(["a", "b"])
    host.toggle("b")
    assert host.selected_options == (A,)
    assert emitted[-1] == (A,)


def test_toggle_on_disabled_option_is_ignored(loaded):
    host, emitted = loaded
    host.toggle("d")
    assert host.selected_options == ()
    assert emitted == []


@pytest.mark.parametrize(
    "call",
    [
        lambda h: h.toggle("zz"),
        lambda h: h.set_selected(["zz"]),
        lambda h: h.is_selected("zz"),
        lambda h: h.is_enabled("zz"),
        lambda h: h.set_option_enabled("zz", True),
    ],
    ids=["toggle", "set_selected", "is_selected", "is_enabled", "set_option_enabled"],
)
def test_unknown_key_raises(loaded, call):
    host, _ = loaded
    with pytest.raises(ValueError):
        call(host)


def test_queries_accept_option_or_key(loaded):
    host, _ = loaded
    host.toggle("a")
    assert host.is_selected(A) and host.is_selected("a")
    assert not host.is_selected(B)
    assert host.is_enabled("a") and host.is_enabled(A)
    assert not host.is_enabled(D)


def test_set_selected_orders_by_options(loaded):
    host, emitted = loaded
    host.set_selected(["c", "a", "b"])
    assert host.selected_options == (A, B, C)
    assert emitted[-1] == (A, B, C)


def test_same_selection_does_not_emit_again(loaded):
    host, emitted = loaded
    host.set_selected(["a", "b"])
    host.set_selected(["b", "a"])
    assert len(emitted) == 1


def test_set_selected_ignores_disabled_options(loaded):
    host, _ = loaded
    host.set_selected(["a", "d"])
    assert host.selected_options == (A,)


def test_set_selected_empty_clears_when_allowed(loaded):
    host, emitted = loaded
    host.set_selected(["a"])
    host.set_selected([])
    assert host.selected_options == ()
    assert emitted[-1] == ()


def test_multiple_to_single_keeps_first_and_emits(loaded):
    host, emitted = loaded
    host.set_selected(["a", "b", "c"])
    host.set_multiple(False)
    assert host.selected_options == (A,)
    assert emitted[-1] == (A,)


def test_single_toggle_replaces_selection(loaded):
    host, _ = loaded
    host.set_multiple(False)
    host.toggle("a")
    host.toggle("b")
    assert host.selected_options == (B,)


def test_single_toggle_on_selected_clears(loaded):
    host, _ = loaded
    host.set_multiple(False)
    host.toggle("b")
    host.toggle("b")
    assert host.selected_options == ()


def test_single_set_selected_takes_first(loaded):
    host, _ = loaded
    host.set_multiple(False)
    host.set_selected(["b", "c"])
    assert host.selected_options == (B,)


def test_without_allow_empty_toggle_off_is_ignored(loaded):
    host, emitted = loaded
    host.set_multiple(False)
    host.set_allow_empty(False)
    host.toggle("b")
    emitted.clear()
    host.toggle("b")
    assert host.selected_options == (B,)
    assert emitted == []


def test_without_allow_empty_clearing_is_ignored(loaded):
    host, emitted = loaded
    host.set_allow_empty(False)
    host.set_selected(["b"])
    emitted.clear()
    host.set_selected([])
    assert host.selected_options == (B,)
    assert emitted == []


def test_without_allow_empty_multiple_keeps_last_selected(loaded):
    host, _ = loaded
    host.set_allow_empty(False)
    host.set_selected(["b", "c"])
    host.toggle("b")
    assert host.selected_options == (C,)
    host.toggle("c")
    assert host.selected_options == (C,)


def test_disabling_a_selected_option_keeps_it_selected(loaded):
    host, _ = loaded
    host.set_selected(["a"])
    host.set_option_enabled("a", False)
    assert host.selected_options[0].key == "a"
    host.toggle("a")
    assert host.selected_options[0].key == "a"


def test_set_option_enabled_updates_option(loaded):
    host, _ = loaded
    host.set_option_enabled("a", False)
    assert not host.is_enabled("a")
    assert host.options[0].enabled is False
    host.toggle("a")
    assert host.selected_options == ()


def test_hook_runs_once_per_emitted_change(loaded):
    host, emitted = loaded
    host.set_selected(["a"])
    host.toggle("b")
    host.toggle("b")
    host.set_selected(["a"])
    assert host.hook_calls == len(emitted)


def test_set_options_resets_selection_and_emits_empty(loaded):
    host, emitted = loaded
    host.set_selected(["b", "c"])
    host.set_options([A, B])
    assert host.selected_options == ()
    assert emitted[-1] == ()


def test_set_options_without_prior_selection_does_not_emit(loaded):
    host, emitted = loaded
    host.set_options([A, B])
    assert emitted == []


HOST_FACTORIES = {
    "checkbox": lambda: DSCheckbox([A, B, C, D]),
    "segmented": lambda: DSSegmented([A, B, C, D], multiple=True),
}


@pytest.fixture(params=list(HOST_FACTORIES))
def widget(request, qtbot):
    widget = HOST_FACTORIES[request.param]()
    qtbot.addWidget(widget)
    return widget


def test_widgets_are_selectable(widget):
    assert isinstance(widget, DSSelectable)


def test_widgets_emit_ordered_selection(widget, qtbot):
    with qtbot.waitSignal(widget.selection_changed) as blocker:
        widget.set_selected(["b", "a"])
    assert blocker.args == [(A, B)]


def test_widgets_reject_duplicate_keys_through_set_options(widget):
    with pytest.raises(ValueError):
        widget.set_options([A, DSOption("a", "dup")])


def test_widgets_ignore_disabled_option(widget, qtbot):
    with qtbot.assertNotEmitted(widget.selection_changed):
        widget.toggle("d")
