"""Scenarios of DSSegmented (components/selectors/segmented.py):

TestSegmentedSelection:
- Has no current changed signal
- Default is empty without indicator
- Click selects and emits option tuple
- Click on selected deselects
- Click on other moves selection
- Click on disabled is ignored
- Set selected empty emits only when changing
- Same selection does not emit again
- Set selected with only disabled option selects nothing
- Set selected accepts keys and options
- Single mode keeps only the first requested
- Unknown or duplicate keys raise
- Selected in constructor for single mode

TestSegmentedIndicator:
- Indicator follows selection
- Indicator hides when emptied
- Indicator does not slide from empty
- Indicator slides between selections

TestSegmentedRequiredSelection:
- Without allow empty first enabled is preselected
- Without allow empty selection can move
- Without allow empty skips disabled first option
- Without allow empty respects selected

TestSegmentedMultiple:
- Multiple starts empty without indicator
- Multiple toggles in option order
- Multiple ignores disabled option
- Multiple set selected mixes keys and options
- Multiple selected iterable in constructor
- Multiple without allow empty
- Set multiple false keeps first and moves indicator
- Set multiple true allows many and hides indicator
- Set allow empty false blocks emptying
- Set option enabled toggles clickability

TestSegmentedKeyboard:
- Focus starts at first selected
- Focus starts at first enabled when empty
- Focus skips disabled first option
- Multiple arrows move focus without selecting
- Multiple space return and enter toggle focused
- Multiple without allow empty space keeps last selected
- Focus skips trailing disabled option
- Single arrow selects next enabled
- Single arrow from empty selects first
- Single space on selected deselects

TestSegmentedLayout:
- Option rects are integer snapped and contiguous
- Size hint and height

TestSegmentedIdentifier:
- Identifier names an anchor per option
- Anchor exposes the option text as accessible name
- Anchor covers the option rect and follows resize
- Option rect locates the option to click
- Anchors do not take the mouse
- Disabled option has a disabled anchor
- Option index is the position and unknown key raises
- No anchors without identifier
- Set identifier none removes the anchors
- Set identifier renames the anchors
- Colliding keys raise
- Set options renames the anchors
"""

import pytest
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QWidget

from mc_designsystem.components import DSOption, DSSegmented
from tests.mocks import SignalRecorderMock
from tests.support.animation import is_running
from tests.support.options import A, B, C, D

K = Qt.Key


def keys(segmented):
    return tuple(option.key for option in segmented.selected_options)


@pytest.fixture
def make(qtbot):
    def build(**kwargs):
        segmented = DSSegmented([A, B, C, D], **kwargs)
        qtbot.addWidget(segmented)
        segmented.resize(400, segmented.height())
        segmented.show()
        emitted = SignalRecorderMock(segmented.selection_changed)
        return segmented, emitted

    return build


@pytest.fixture
def click(qtbot):
    def press(segmented, key):
        index = [option.key for option in segmented.options].index(key)
        qtbot.mouseClick(
            segmented,
            Qt.MouseButton.LeftButton,
            pos=segmented._option_rect(index).center().toPoint(),
        )

    return press


def focus(segmented, qtbot):
    segmented.activateWindow()
    segmented.setFocus()
    qtbot.waitUntil(segmented.hasFocus)


class TestSegmentedSelection:
    def test_has_no_current_changed_signal(self):
        # When / Then
        assert not hasattr(DSSegmented, "current_changed")

    def test_default_is_empty_without_indicator(self, make):
        # When
        segmented, _ = make()
        # Then
        assert segmented.selected_options == ()
        assert segmented._indicator_rect.isNull()

    def test_click_selects_and_emits_option_tuple(self, make, click):
        # Given
        segmented, emitted = make()
        # When
        click(segmented, "b")
        # Then
        assert keys(segmented) == ("b",)
        assert emitted == [(B,)]
        assert isinstance(emitted[-1], tuple)
        assert isinstance(emitted[-1][0], DSOption)

    def test_click_on_selected_deselects(self, make, click):
        # Given
        segmented, emitted = make()
        click(segmented, "b")
        # When
        click(segmented, "b")
        # Then
        assert keys(segmented) == ()
        assert emitted[-1] == ()

    def test_click_on_other_moves_selection(self, make, click):
        # Given
        segmented, emitted = make()
        click(segmented, "a")
        # When
        click(segmented, "c")
        # Then
        assert keys(segmented) == ("c",)
        assert emitted[-1] == (C,)

    def test_click_on_disabled_is_ignored(self, make, click):
        # Given
        segmented, emitted = make()
        # When
        click(segmented, "d")
        # Then
        assert keys(segmented) == ()
        assert emitted == []

    def test_set_selected_empty_emits_only_when_changing(self, make):
        # Given
        segmented, emitted = make(selected="a")
        # When
        segmented.set_selected([])
        # Then
        assert emitted[-1] == ()
        # When
        count = len(emitted)
        segmented.set_selected([])
        # Then
        assert len(emitted) == count

    def test_same_selection_does_not_emit_again(self, make):
        # Given
        segmented, emitted = make(selected="a")
        # When
        segmented.set_selected([A])
        # Then
        assert emitted == []

    def test_set_selected_with_only_disabled_option_selects_nothing(self, make):
        # Given
        segmented, _ = make()
        # When
        segmented.set_selected(["d"])
        # Then
        assert keys(segmented) == ()

    def test_set_selected_accepts_keys_and_options(self, make):
        # Given
        segmented, _ = make()
        # When
        segmented.set_selected(["b"])
        # Then
        assert keys(segmented) == ("b",)
        # When
        segmented.set_selected([C])
        # Then
        assert keys(segmented) == ("c",)
        assert segmented.is_selected("c") and segmented.is_selected(C)
        assert not segmented.is_selected(B)

    def test_single_mode_keeps_only_the_first_requested(self, make):
        # Given
        segmented, _ = make()
        # When
        segmented.set_selected(["a", "b"])
        # Then
        assert keys(segmented) == ("a",)

    @pytest.mark.parametrize(
        "build",
        [
            lambda: DSSegmented([A, B]).set_selected(["zz"]),
            lambda: DSSegmented([A, B], selected="zz"),
            lambda: DSSegmented([DSOption("a", "A"), DSOption("a", "B")]),
            lambda: DSSegmented([A, B], selected=["zz"], multiple=True),
            lambda: DSSegmented([A, B], multiple=True).set_selected(["a", "zz"]),
        ],
        ids=[
            "set-selected-unknown",
            "selected-unknown",
            "duplicate-keys",
            "selected-iterable-unknown",
            "unknown-inside-iterable",
        ],
    )
    def test_unknown_or_duplicate_keys_raise(self, qtbot, build):
        # When / Then
        with pytest.raises(ValueError):
            build()

    @pytest.mark.parametrize(
        ("selected", "expected"),
        [("b", ("b",)), (B, ("b",)), (["c", "a"], ("c",))],
        ids=["key", "option", "iterable-takes-first"],
    )
    def test_selected_in_constructor_for_single_mode(self, make, selected, expected):
        # When
        segmented, _ = make(selected=selected)
        # Then
        assert keys(segmented) == expected


class TestSegmentedIndicator:
    def test_indicator_follows_selection(self, make):
        # When
        segmented, _ = make(selected="b")
        # Then
        assert segmented._indicator_rect == segmented._option_rect(1)

    def test_indicator_hides_when_emptied(self, make):
        # Given
        segmented, _ = make(selected="b")
        # When
        segmented.set_selected([])
        # Then
        assert not segmented._has_indicator()

    def test_indicator_does_not_slide_from_empty(self, make):
        # Given
        segmented, _ = make()
        # When
        segmented.set_selected(["c"])
        # Then
        assert not is_running(segmented)
        assert segmented._indicator_rect == segmented._option_rect(2)

    def test_indicator_slides_between_selections(self, make):
        # Given
        segmented, _ = make(selected="c")
        # When
        segmented.set_selected(["a"])
        # Then
        assert is_running(segmented)


class TestSegmentedRequiredSelection:
    def test_without_allow_empty_first_enabled_is_preselected(self, make, click):
        # When
        segmented, emitted = make(allow_empty=False)
        # Then
        assert keys(segmented) == ("a",)
        assert segmented.allow_empty is False
        # When
        click(segmented, "a")
        segmented.set_selected([])
        # Then
        assert keys(segmented) == ("a",)
        assert emitted == []

    def test_without_allow_empty_selection_can_move(self, make, click):
        # Given
        segmented, emitted = make(allow_empty=False)
        # When
        click(segmented, "c")
        # Then
        assert keys(segmented) == ("c",)
        assert emitted == [(C,)]

    def test_without_allow_empty_skips_disabled_first_option(self, qtbot):
        # Given
        segmented = DSSegmented(
            [DSOption("x", "X", False), DSOption("y", "Y")], allow_empty=False
        )
        qtbot.addWidget(segmented)
        # When / Then
        assert keys(segmented) == ("y",)

    def test_without_allow_empty_respects_selected(self, qtbot):
        # Given
        segmented = DSSegmented([A, B, C], selected="c", allow_empty=False)
        qtbot.addWidget(segmented)
        # When / Then
        assert keys(segmented) == ("c",)


class TestSegmentedMultiple:
    def test_multiple_starts_empty_without_indicator(self, make):
        # When
        segmented, _ = make(multiple=True)
        # Then
        assert segmented.multiple
        assert segmented.selected_options == ()
        assert not segmented._has_indicator()

    def test_multiple_toggles_in_option_order(self, make, click):
        # Given
        segmented, emitted = make(multiple=True)
        # When
        click(segmented, "c")
        click(segmented, "a")
        # Then
        assert keys(segmented) == ("a", "c")
        assert emitted == [(C,), (A, C)]
        # When
        click(segmented, "c")
        # Then
        assert emitted[-1] == (A,)
        # When
        click(segmented, "a")
        # Then
        assert emitted[-1] == ()

    def test_multiple_ignores_disabled_option(self, make, click):
        # Given
        segmented, _ = make(multiple=True)
        # When
        click(segmented, "d")
        # Then
        assert keys(segmented) == ()

    def test_multiple_set_selected_mixes_keys_and_options(self, make):
        # Given
        segmented, emitted = make(multiple=True)
        # When
        segmented.set_selected(["c", A])
        # Then
        assert keys(segmented) == ("a", "c")
        assert emitted[-1] == (A, C)
        # When
        count = len(emitted)
        segmented.set_selected((A, C))
        # Then
        assert len(emitted) == count
        # When
        segmented.set_selected([])
        # Then
        assert emitted[-1] == ()

    def test_multiple_selected_iterable_in_constructor(self, make):
        # When
        segmented, _ = make(multiple=True, selected=["b", "a"])
        # Then
        assert keys(segmented) == ("a", "b")

    def test_multiple_without_allow_empty(self, make, click):
        # When
        segmented, emitted = make(multiple=True, allow_empty=False)
        # Then
        assert keys(segmented) == ("a",)
        # When
        click(segmented, "a")
        # Then
        assert keys(segmented) == ("a",)
        assert emitted == []
        # When
        click(segmented, "b")
        click(segmented, "a")
        # Then
        assert keys(segmented) == ("b",)
        # When
        segmented.set_selected([])
        # Then
        assert keys(segmented) == ("b",)

    def test_set_multiple_false_keeps_first_and_moves_indicator(self, make):
        # Given
        segmented, emitted = make(multiple=True, selected=["a", "c"])
        # When
        segmented.set_multiple(False)
        # Then
        assert keys(segmented) == ("a",)
        assert segmented._indicator_rect == segmented._option_rect(0)
        assert emitted[-1] == (A,)

    def test_set_multiple_true_allows_many_and_hides_indicator(self, make, click):
        # Given
        segmented, _ = make(selected="a")
        segmented.set_multiple(True)
        # When
        click(segmented, "c")
        # Then
        assert keys(segmented) == ("a", "c")
        assert not segmented._has_indicator()

    def test_set_allow_empty_false_blocks_emptying(self, make, click):
        # Given
        segmented, _ = make(selected="a")
        segmented.set_allow_empty(False)
        # When
        click(segmented, "a")
        # Then
        assert keys(segmented) == ("a",)

    def test_set_option_enabled_toggles_clickability(self, make, click):
        # Given
        segmented, _ = make(multiple=True)
        # When
        segmented.set_option_enabled("a", False)
        click(segmented, "a")
        # Then
        assert keys(segmented) == ()
        assert not segmented.options[0].enabled
        # When
        segmented.set_option_enabled(A, True)
        click(segmented, "a")
        # Then
        assert keys(segmented) == ("a",)


class TestSegmentedKeyboard:
    def test_focus_starts_at_first_selected(self, make, qtbot):
        # Given
        segmented, _ = make(multiple=True, selected=["b"])
        # When
        focus(segmented, qtbot)
        # Then
        assert segmented._focus_index == 1

    def test_focus_starts_at_first_enabled_when_empty(self, make, qtbot):
        # Given
        segmented, _ = make(multiple=True)
        # When
        focus(segmented, qtbot)
        # Then
        assert segmented._focus_index == 0

    def test_focus_skips_disabled_first_option(self, make, qtbot):
        # Given
        segmented, _ = make(multiple=True)
        segmented.set_option_enabled("a", False)
        # When
        focus(segmented, qtbot)
        # Then
        assert segmented._focus_index == 1

    def test_multiple_arrows_move_focus_without_selecting(self, make, qtbot):
        # Given
        segmented, emitted = make(multiple=True, selected=["b"])
        # When
        focus(segmented, qtbot)
        qtbot.keyClick(segmented, K.Key_Right)
        # Then
        assert segmented._focus_index == 2
        assert keys(segmented) == ("b",)
        assert emitted == []
        # When
        qtbot.keyClick(segmented, K.Key_Right)
        # Then
        assert segmented._focus_index == 2

    def test_multiple_space_return_and_enter_toggle_focused(self, make, qtbot):
        # Given
        segmented, emitted = make(multiple=True, selected=["b"])
        # When
        focus(segmented, qtbot)
        qtbot.keyClick(segmented, K.Key_Right)
        qtbot.keyClick(segmented, K.Key_Space)
        # Then
        assert keys(segmented) == ("b", "c")
        assert emitted == [(B, C)]
        # When
        qtbot.keyClick(segmented, K.Key_Return)
        # Then
        assert keys(segmented) == ("b",)
        # When
        for _ in range(3):
            qtbot.keyClick(segmented, K.Key_Left)
        # Then
        assert segmented._focus_index == 0
        # When
        qtbot.keyClick(segmented, K.Key_Enter)
        # Then
        assert keys(segmented) == ("a", "b")

    def test_multiple_without_allow_empty_space_keeps_last_selected(self, make, qtbot):
        # Given
        segmented, emitted = make(multiple=True, allow_empty=False)
        # When
        focus(segmented, qtbot)
        qtbot.keyClick(segmented, K.Key_Space)
        # Then
        assert keys(segmented) == ("a",)
        assert emitted == []
        # When
        qtbot.keyClick(segmented, K.Key_Right)
        qtbot.keyClick(segmented, K.Key_Space)
        # Then
        assert keys(segmented) == ("a", "b")

    def test_focus_skips_trailing_disabled_option(self, make, qtbot):
        # Given
        segmented, _ = make(multiple=True)
        focus(segmented, qtbot)
        # When
        for _ in range(3):
            qtbot.keyClick(segmented, K.Key_Right)
        # Then
        assert segmented._focus_index == 2

    def test_single_arrow_selects_next_enabled(self, make, qtbot):
        # Given
        segmented, emitted = make(selected="a")
        # When
        qtbot.keyClick(segmented, K.Key_Right)
        # Then
        assert keys(segmented) == ("b",)
        assert emitted == [(B,)]

    def test_single_arrow_from_empty_selects_first(self, make, qtbot):
        # Given
        segmented, _ = make()
        # When
        qtbot.keyClick(segmented, K.Key_Right)
        # Then
        assert keys(segmented) == ("a",)

    def test_single_space_on_selected_deselects(self, make, qtbot):
        # Given
        segmented, emitted = make(selected="a")
        focus(segmented, qtbot)
        # When
        qtbot.keyClick(segmented, K.Key_Space)
        # Then
        assert keys(segmented) == ()
        assert emitted[-1] == ()


class TestSegmentedLayout:
    def test_option_rects_are_integer_snapped_and_contiguous(self, make):
        # Given
        segmented, _ = make()
        segmented.resize(401, segmented.height())
        rects = [segmented._option_rect(i) for i in range(4)]
        # When / Then
        assert all(
            r.left() == int(r.left()) and r.width() == int(r.width()) for r in rects
        )
        assert all(rects[i + 1].left() - rects[i].right() == 1 for i in range(3))

    def test_size_hint_and_height(self, make):
        # When
        segmented, _ = make()
        # Then
        assert segmented.minimumSizeHint().width() > 0
        assert segmented.height() == 30


def anchors(selector):
    return {
        child.objectName(): child.accessibleName()
        for child in selector.findChildren(QWidget)
        if child.objectName()
    }


class TestSegmentedIdentifier:
    def test_identifier_names_an_anchor_per_option(self, add):
        # When
        selector = add(DSSegmented([A, B, C], identifier="filters"))
        # Then
        assert selector.objectName() == "filters"
        assert anchors(selector) == {
            "filters.option.a": "A",
            "filters.option.b": "B",
            "filters.option.c": "C",
        }

    def test_anchor_exposes_the_option_text_as_accessible_name(self, add):
        # Given
        selector = add(DSSegmented([A, B, C], identifier="filters"))
        # When
        anchor = selector.findChild(QWidget, "filters.option.b")
        # Then
        assert anchor.accessibleName() == "B"
        assert anchor.accessibleIdentifier() == "filters.option.b"

    def test_anchor_covers_the_option_rect_and_follows_resize(self, add):
        # Given
        selector = add(DSSegmented([A, B, C], identifier="filters"))
        selector.resize(360, selector.height())
        selector.show()
        # When
        anchor = selector.findChild(QWidget, "filters.option.c")
        # Then
        assert anchor.geometry() == selector.option_rect("c")
        # When
        selector.resize(480, selector.height())
        # Then
        assert anchor.geometry() == selector.option_rect("c")

    def test_option_rect_locates_the_option_to_click(self, add, qtbot):
        # Given
        selector = add(DSSegmented([A, B, C], identifier="filters"))
        selector.resize(360, selector.height())
        selector.show()
        # When
        qtbot.mouseClick(
            selector,
            Qt.MouseButton.LeftButton,
            pos=selector.option_rect("c").center(),
        )
        # Then
        assert selector.selected_options == (C,)

    def test_anchors_do_not_take_the_mouse(self, add):
        # Given
        selector = add(DSSegmented([A, B, C], identifier="filters"))
        # When
        anchor = selector.findChild(QWidget, "filters.option.a")
        # Then
        assert anchor.testAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents)
        assert anchor.focusPolicy() == Qt.FocusPolicy.NoFocus

    def test_hit_test_over_an_option_reaches_the_selector(self, add):
        # Given
        selector = add(DSSegmented([A, B, C], identifier="filters"))
        selector.resize(360, selector.height())
        selector.show()
        # When
        child = selector.childAt(selector.option_rect("b").center())
        # Then
        assert child is None

    def test_disabled_option_has_a_disabled_anchor(self, add):
        # Given
        selector = add(DSSegmented([A, B, C], identifier="filters"))
        # When
        selector.set_option_enabled("b", False)
        # Then
        assert not selector.findChild(QWidget, "filters.option.b").isEnabled()
        assert selector.findChild(QWidget, "filters.option.a").isEnabled()

    def test_option_index_is_the_position_and_unknown_key_raises(self, add):
        # Given
        selector = add(DSSegmented([A, B, C], identifier="filters"))
        # When / Then
        assert [selector.option_index(k) for k in "abc"] == [0, 1, 2]
        with pytest.raises(ValueError):
            selector.option_index("zz")
        with pytest.raises(ValueError):
            selector.option_rect("zz")

    def test_no_anchors_without_identifier(self, add):
        # When
        selector = add(DSSegmented([A, B, C]))
        # Then
        assert anchors(selector) == {}

    def test_set_identifier_none_removes_the_anchors(self, add):
        # Given
        selector = add(DSSegmented([A, B, C], identifier="filters"))
        # When
        selector.set_identifier(None)
        # Then
        assert anchors(selector) == {}

    def test_set_identifier_renames_the_anchors(self, add):
        # Given
        selector = add(DSSegmented([A, B, C], identifier="filters"))
        # When
        selector.set_identifier("period")
        # Then
        assert set(anchors(selector)) == {
            "period.option.a",
            "period.option.b",
            "period.option.c",
        }

    def test_colliding_keys_raise(self, add):
        # When / Then
        with pytest.raises(ValueError):
            add(
                DSSegmented(
                    [DSOption("A b", "x"), DSOption("a_b", "y")], identifier="f"
                )
            )

    def test_set_options_with_colliding_keys_leaves_the_selector_unchanged(self, add):
        # Given
        selector = add(DSSegmented([A, B], identifier="filters"))
        # When / Then
        with pytest.raises(ValueError):
            selector.set_options([DSOption("A b", "x"), DSOption("a_b", "y")])
        assert selector.options == (A, B)
        assert set(anchors(selector)) == {"filters.option.a", "filters.option.b"}

    def test_set_options_renames_the_anchors(self, add):
        # Given
        selector = add(DSSegmented([A, B], identifier="filters"))
        # When
        selector.set_options([B, C, D])
        # Then
        assert set(anchors(selector)) == {
            "filters.option.b",
            "filters.option.c",
            "filters.option.d",
        }
