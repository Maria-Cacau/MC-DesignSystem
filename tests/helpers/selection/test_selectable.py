"""Scenarios of DSSelectable (helpers/selection/selectable.py):

TestSelectableOnWidgets:
- Widgets are selectable
- Widgets emit ordered selection
- Widgets reject duplicate keys through set options
- Widgets ignore disabled option

TestSelectable:
- Exported from both levels
- Initial state is empty
- Set options stores options
- Duplicate keys raise and keep options
- Toggle keeps option order and emits instances
- Toggle twice deselects
- Toggle on disabled option is ignored
- Unknown key raises
- Queries accept option or key
- Set selected orders by options
- Same selection does not emit again
- Set selected ignores disabled options
- Set selected empty clears when allowed
- Multiple to single keeps first and emits
- Single toggle replaces selection
- Single toggle on selected clears
- Single set selected takes first
- Without allow empty toggle off is ignored
- Without allow empty clearing is ignored
- Without allow empty multiple keeps last selected
- Disabling a selected option keeps it selected
- Set option enabled updates option
- Hook runs once per emitted change
- Set options resets selection and emits empty
- Set options without prior selection does not emit
"""

import pytest

from mc_designsystem.components import DSCheckbox, DSOption, DSSegmented
from mc_designsystem.helpers import DSSelectable
from mc_designsystem.helpers.selection import DSSelectable as DSSelectableFromSelection
from tests.mocks import SelectableHostMock, SignalRecorderMock
from tests.support.options import A, B, C, D


@pytest.fixture
def host():
    return SelectableHostMock()


@pytest.fixture
def loaded(host):
    host.set_options([A, B, C, D])
    emitted = SignalRecorderMock(host.selection_changed)
    return host, emitted


HOST_FACTORIES = {
    "checkbox": lambda: DSCheckbox([A, B, C, D]),
    "segmented": lambda: DSSegmented([A, B, C, D], multiple=True),
}


@pytest.fixture(params=list(HOST_FACTORIES))
def widget(request, qtbot):
    widget = HOST_FACTORIES[request.param]()
    qtbot.addWidget(widget)
    return widget


class TestSelectableOnWidgets:
    def test_widgets_are_selectable(self, widget):
        # When / Then
        assert isinstance(widget, DSSelectable)

    def test_widgets_emit_ordered_selection(self, widget, qtbot):
        # When
        with qtbot.waitSignal(widget.selection_changed) as blocker:
            widget.set_selected(["b", "a"])
        # Then
        assert blocker.args == [(A, B)]

    def test_widgets_reject_duplicate_keys_through_set_options(self, widget):
        # When / Then
        with pytest.raises(ValueError):
            widget.set_options([A, DSOption("a", "dup")])

    def test_widgets_ignore_disabled_option(self, widget, qtbot):
        # When / Then
        with qtbot.assertNotEmitted(widget.selection_changed):
            widget.toggle("d")


class TestSelectable:
    def test_exported_from_both_levels(self):
        # When / Then
        assert DSSelectable is DSSelectableFromSelection

    def test_initial_state_is_empty(self, host):
        # When / Then
        assert host.options == ()
        assert host.selected_options == ()
        assert host.multiple
        assert host.allow_empty

    def test_set_options_stores_options(self, host):
        # When
        host.set_options([A, B, C, D])
        # Then
        assert host.options == (A, B, C, D)

    def test_duplicate_keys_raise_and_keep_options(self, loaded):
        # Given
        host, _ = loaded
        # When / Then
        with pytest.raises(ValueError):
            host.set_options([A, DSOption("a", "dup")])
        # Then
        assert host.options == (A, B, C, D)

    def test_toggle_keeps_option_order_and_emits_instances(self, loaded):
        # Given
        host, emitted = loaded
        # When
        host.toggle("b")
        host.toggle(A)
        # Then
        assert host.selected_options == (A, B)
        assert emitted[-1] == (A, B)
        assert emitted[-1][0] is A

    def test_toggle_twice_deselects(self, loaded):
        # Given
        host, emitted = loaded
        host.set_selected(["a", "b"])
        # When
        host.toggle("b")
        # Then
        assert host.selected_options == (A,)
        assert emitted[-1] == (A,)

    def test_toggle_on_disabled_option_is_ignored(self, loaded):
        # Given
        host, emitted = loaded
        # When
        host.toggle("d")
        # Then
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
        ids=[
            "toggle",
            "set_selected",
            "is_selected",
            "is_enabled",
            "set_option_enabled",
        ],
    )
    def test_unknown_key_raises(self, loaded, call):
        # Given
        host, _ = loaded
        # When / Then
        with pytest.raises(ValueError):
            call(host)

    def test_queries_accept_option_or_key(self, loaded):
        # Given
        host, _ = loaded
        # When
        host.toggle("a")
        # Then
        assert host.is_selected(A) and host.is_selected("a")
        assert not host.is_selected(B)
        assert host.is_enabled("a") and host.is_enabled(A)
        assert not host.is_enabled(D)

    def test_set_selected_orders_by_options(self, loaded):
        # Given
        host, emitted = loaded
        # When
        host.set_selected(["c", "a", "b"])
        # Then
        assert host.selected_options == (A, B, C)
        assert emitted[-1] == (A, B, C)

    def test_same_selection_does_not_emit_again(self, loaded):
        # Given
        host, emitted = loaded
        host.set_selected(["a", "b"])
        # When
        host.set_selected(["b", "a"])
        # Then
        assert len(emitted) == 1

    def test_set_selected_ignores_disabled_options(self, loaded):
        # Given
        host, _ = loaded
        # When
        host.set_selected(["a", "d"])
        # Then
        assert host.selected_options == (A,)

    def test_set_selected_empty_clears_when_allowed(self, loaded):
        # Given
        host, emitted = loaded
        host.set_selected(["a"])
        # When
        host.set_selected([])
        # Then
        assert host.selected_options == ()
        assert emitted[-1] == ()

    def test_multiple_to_single_keeps_first_and_emits(self, loaded):
        # Given
        host, emitted = loaded
        host.set_selected(["a", "b", "c"])
        # When
        host.set_multiple(False)
        # Then
        assert host.selected_options == (A,)
        assert emitted[-1] == (A,)

    def test_single_toggle_replaces_selection(self, loaded):
        # Given
        host, _ = loaded
        host.set_multiple(False)
        # When
        host.toggle("a")
        host.toggle("b")
        # Then
        assert host.selected_options == (B,)

    def test_single_toggle_on_selected_clears(self, loaded):
        # Given
        host, _ = loaded
        host.set_multiple(False)
        host.toggle("b")
        # When
        host.toggle("b")
        # Then
        assert host.selected_options == ()

    def test_single_set_selected_takes_first(self, loaded):
        # Given
        host, _ = loaded
        host.set_multiple(False)
        # When
        host.set_selected(["b", "c"])
        # Then
        assert host.selected_options == (B,)

    def test_without_allow_empty_toggle_off_is_ignored(self, loaded):
        # Given
        host, emitted = loaded
        host.set_multiple(False)
        host.set_allow_empty(False)
        host.toggle("b")
        emitted.clear()
        # When
        host.toggle("b")
        # Then
        assert host.selected_options == (B,)
        assert emitted == []

    def test_without_allow_empty_clearing_is_ignored(self, loaded):
        # Given
        host, emitted = loaded
        host.set_allow_empty(False)
        host.set_selected(["b"])
        emitted.clear()
        # When
        host.set_selected([])
        # Then
        assert host.selected_options == (B,)
        assert emitted == []

    def test_without_allow_empty_multiple_keeps_last_selected(self, loaded):
        # Given
        host, _ = loaded
        # When
        host.set_allow_empty(False)
        host.set_selected(["b", "c"])
        host.toggle("b")
        # Then
        assert host.selected_options == (C,)
        # When
        host.toggle("c")
        # Then
        assert host.selected_options == (C,)

    def test_disabling_a_selected_option_keeps_it_selected(self, loaded):
        # Given
        host, _ = loaded
        # When
        host.set_selected(["a"])
        host.set_option_enabled("a", False)
        # Then
        assert host.selected_options[0].key == "a"
        # When
        host.toggle("a")
        # Then
        assert host.selected_options[0].key == "a"

    def test_set_option_enabled_updates_option(self, loaded):
        # Given
        host, _ = loaded
        # When
        host.set_option_enabled("a", False)
        # Then
        assert not host.is_enabled("a")
        assert host.options[0].enabled is False
        # When
        host.toggle("a")
        # Then
        assert host.selected_options == ()

    def test_hook_runs_once_per_emitted_change(self, loaded):
        # Given
        host, emitted = loaded
        # When
        host.set_selected(["a"])
        host.toggle("b")
        host.toggle("b")
        host.set_selected(["a"])
        # Then
        assert host.hook_calls == len(emitted)

    def test_set_options_resets_selection_and_emits_empty(self, loaded):
        # Given
        host, emitted = loaded
        host.set_selected(["b", "c"])
        # When
        host.set_options([A, B])
        # Then
        assert host.selected_options == ()
        assert emitted[-1] == ()

    def test_set_options_without_prior_selection_does_not_emit(self, loaded):
        # Given
        host, emitted = loaded
        # When
        host.set_options([A, B])
        # Then
        assert emitted == []
