import pytest
from PyQt6.QtCore import Qt

from mc_designsystem.components import DSOption, DSSegmented

A, B, C, D = (DSOption(k, k.upper(), enabled=k != "d") for k in "abcd")
K = Qt.Key


def keys(segmented):
    return tuple(option.key for option in segmented.selected_options)


def is_running(segmented):
    return segmented._animation.state().name == "Running"


@pytest.fixture
def make(qtbot):
    def build(**kwargs):
        segmented = DSSegmented([A, B, C, D], **kwargs)
        qtbot.addWidget(segmented)
        segmented.resize(400, segmented.height())
        segmented.show()
        emitted = []
        segmented.selection_changed.connect(emitted.append)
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


def test_has_no_current_changed_signal():
    assert not hasattr(DSSegmented, "current_changed")


def test_default_is_empty_without_indicator(make):
    segmented, _ = make()
    assert segmented.selected_options == ()
    assert segmented._indicator_rect.isNull()


def test_click_selects_and_emits_option_tuple(make, click):
    segmented, emitted = make()
    click(segmented, "b")
    assert keys(segmented) == ("b",)
    assert emitted == [(B,)]
    assert isinstance(emitted[-1], tuple)
    assert isinstance(emitted[-1][0], DSOption)


def test_click_on_selected_deselects(make, click):
    segmented, emitted = make()
    click(segmented, "b")
    click(segmented, "b")
    assert keys(segmented) == ()
    assert emitted[-1] == ()


def test_click_on_other_moves_selection(make, click):
    segmented, emitted = make()
    click(segmented, "a")
    click(segmented, "c")
    assert keys(segmented) == ("c",)
    assert emitted[-1] == (C,)


def test_click_on_disabled_is_ignored(make, click):
    segmented, emitted = make()
    click(segmented, "d")
    assert keys(segmented) == ()
    assert emitted == []


def test_set_selected_empty_emits_only_when_changing(make):
    segmented, emitted = make(selected="a")
    segmented.set_selected([])
    assert emitted[-1] == ()
    count = len(emitted)
    segmented.set_selected([])
    assert len(emitted) == count


def test_same_selection_does_not_emit_again(make):
    segmented, emitted = make(selected="a")
    segmented.set_selected([A])
    assert emitted == []


def test_set_selected_with_only_disabled_option_selects_nothing(make):
    segmented, _ = make()
    segmented.set_selected(["d"])
    assert keys(segmented) == ()


def test_set_selected_accepts_keys_and_options(make):
    segmented, _ = make()
    segmented.set_selected(["b"])
    assert keys(segmented) == ("b",)
    segmented.set_selected([C])
    assert keys(segmented) == ("c",)
    assert segmented.is_selected("c") and segmented.is_selected(C)
    assert not segmented.is_selected(B)


def test_single_mode_keeps_only_the_first_requested(make):
    segmented, _ = make()
    segmented.set_selected(["a", "b"])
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
def test_unknown_or_duplicate_keys_raise(qtbot, build):
    with pytest.raises(ValueError):
        build()


@pytest.mark.parametrize(
    ("selected", "expected"),
    [("b", ("b",)), (B, ("b",)), (["c", "a"], ("c",))],
    ids=["key", "option", "iterable-takes-first"],
)
def test_selected_in_constructor_for_single_mode(make, selected, expected):
    segmented, _ = make(selected=selected)
    assert keys(segmented) == expected


def test_indicator_follows_selection(make):
    segmented, _ = make(selected="b")
    assert segmented._indicator_rect == segmented._option_rect(1)


def test_indicator_hides_when_emptied(make):
    segmented, _ = make(selected="b")
    segmented.set_selected([])
    assert not segmented._has_indicator()


def test_indicator_does_not_slide_from_empty(make):
    segmented, _ = make()
    segmented.set_selected(["c"])
    assert not is_running(segmented)
    assert segmented._indicator_rect == segmented._option_rect(2)


def test_indicator_slides_between_selections(make):
    segmented, _ = make(selected="c")
    segmented.set_selected(["a"])
    assert is_running(segmented)


def test_without_allow_empty_first_enabled_is_preselected(make, click):
    segmented, emitted = make(allow_empty=False)
    assert keys(segmented) == ("a",)
    assert segmented.allow_empty is False
    click(segmented, "a")
    segmented.set_selected([])
    assert keys(segmented) == ("a",)
    assert emitted == []


def test_without_allow_empty_selection_can_move(make, click):
    segmented, emitted = make(allow_empty=False)
    click(segmented, "c")
    assert keys(segmented) == ("c",)
    assert emitted == [(C,)]


def test_without_allow_empty_skips_disabled_first_option(qtbot):
    segmented = DSSegmented(
        [DSOption("x", "X", False), DSOption("y", "Y")], allow_empty=False
    )
    qtbot.addWidget(segmented)
    assert keys(segmented) == ("y",)


def test_without_allow_empty_respects_selected(qtbot):
    segmented = DSSegmented([A, B, C], selected="c", allow_empty=False)
    qtbot.addWidget(segmented)
    assert keys(segmented) == ("c",)


def test_multiple_starts_empty_without_indicator(make):
    segmented, _ = make(multiple=True)
    assert segmented.multiple
    assert segmented.selected_options == ()
    assert not segmented._has_indicator()


def test_multiple_toggles_in_option_order(make, click):
    segmented, emitted = make(multiple=True)
    click(segmented, "c")
    click(segmented, "a")
    assert keys(segmented) == ("a", "c")
    assert emitted == [(C,), (A, C)]
    click(segmented, "c")
    assert emitted[-1] == (A,)
    click(segmented, "a")
    assert emitted[-1] == ()


def test_multiple_ignores_disabled_option(make, click):
    segmented, _ = make(multiple=True)
    click(segmented, "d")
    assert keys(segmented) == ()


def test_multiple_set_selected_mixes_keys_and_options(make):
    segmented, emitted = make(multiple=True)
    segmented.set_selected(["c", A])
    assert keys(segmented) == ("a", "c")
    assert emitted[-1] == (A, C)
    count = len(emitted)
    segmented.set_selected((A, C))
    assert len(emitted) == count
    segmented.set_selected([])
    assert emitted[-1] == ()


def test_multiple_selected_iterable_in_constructor(make):
    segmented, _ = make(multiple=True, selected=["b", "a"])
    assert keys(segmented) == ("a", "b")


def test_multiple_without_allow_empty(make, click):
    segmented, emitted = make(multiple=True, allow_empty=False)
    assert keys(segmented) == ("a",)
    click(segmented, "a")
    assert keys(segmented) == ("a",)
    assert emitted == []
    click(segmented, "b")
    click(segmented, "a")
    assert keys(segmented) == ("b",)
    segmented.set_selected([])
    assert keys(segmented) == ("b",)


def test_set_multiple_false_keeps_first_and_moves_indicator(make):
    segmented, emitted = make(multiple=True, selected=["a", "c"])
    segmented.set_multiple(False)
    assert keys(segmented) == ("a",)
    assert segmented._indicator_rect == segmented._option_rect(0)
    assert emitted[-1] == (A,)


def test_set_multiple_true_allows_many_and_hides_indicator(make, click):
    segmented, _ = make(selected="a")
    segmented.set_multiple(True)
    click(segmented, "c")
    assert keys(segmented) == ("a", "c")
    assert not segmented._has_indicator()


def test_set_allow_empty_false_blocks_emptying(make, click):
    segmented, _ = make(selected="a")
    segmented.set_allow_empty(False)
    click(segmented, "a")
    assert keys(segmented) == ("a",)


def test_set_option_enabled_toggles_clickability(make, click):
    segmented, _ = make(multiple=True)
    segmented.set_option_enabled("a", False)
    click(segmented, "a")
    assert keys(segmented) == ()
    assert not segmented.options[0].enabled
    segmented.set_option_enabled(A, True)
    click(segmented, "a")
    assert keys(segmented) == ("a",)


def focus(segmented, qtbot):
    segmented.activateWindow()
    segmented.setFocus()
    qtbot.waitUntil(segmented.hasFocus)


def test_focus_starts_at_first_selected(make, qtbot):
    segmented, _ = make(multiple=True, selected=["b"])
    focus(segmented, qtbot)
    assert segmented._focus_index == 1


def test_focus_starts_at_first_enabled_when_empty(make, qtbot):
    segmented, _ = make(multiple=True)
    focus(segmented, qtbot)
    assert segmented._focus_index == 0


def test_focus_skips_disabled_first_option(make, qtbot):
    segmented, _ = make(multiple=True)
    segmented.set_option_enabled("a", False)
    focus(segmented, qtbot)
    assert segmented._focus_index == 1


def test_multiple_arrows_move_focus_without_selecting(make, qtbot):
    segmented, emitted = make(multiple=True, selected=["b"])
    focus(segmented, qtbot)
    qtbot.keyClick(segmented, K.Key_Right)
    assert segmented._focus_index == 2
    assert keys(segmented) == ("b",)
    assert emitted == []
    qtbot.keyClick(segmented, K.Key_Right)
    assert segmented._focus_index == 2


def test_multiple_space_return_and_enter_toggle_focused(make, qtbot):
    segmented, emitted = make(multiple=True, selected=["b"])
    focus(segmented, qtbot)
    qtbot.keyClick(segmented, K.Key_Right)
    qtbot.keyClick(segmented, K.Key_Space)
    assert keys(segmented) == ("b", "c")
    assert emitted == [(B, C)]
    qtbot.keyClick(segmented, K.Key_Return)
    assert keys(segmented) == ("b",)
    for _ in range(3):
        qtbot.keyClick(segmented, K.Key_Left)
    assert segmented._focus_index == 0
    qtbot.keyClick(segmented, K.Key_Enter)
    assert keys(segmented) == ("a", "b")


def test_multiple_without_allow_empty_space_keeps_last_selected(make, qtbot):
    segmented, emitted = make(multiple=True, allow_empty=False)
    focus(segmented, qtbot)
    qtbot.keyClick(segmented, K.Key_Space)
    assert keys(segmented) == ("a",)
    assert emitted == []
    qtbot.keyClick(segmented, K.Key_Right)
    qtbot.keyClick(segmented, K.Key_Space)
    assert keys(segmented) == ("a", "b")


def test_focus_skips_trailing_disabled_option(make, qtbot):
    segmented, _ = make(multiple=True)
    focus(segmented, qtbot)
    for _ in range(3):
        qtbot.keyClick(segmented, K.Key_Right)
    assert segmented._focus_index == 2


def test_single_arrow_selects_next_enabled(make, qtbot):
    segmented, emitted = make(selected="a")
    qtbot.keyClick(segmented, K.Key_Right)
    assert keys(segmented) == ("b",)
    assert emitted == [(B,)]


def test_single_arrow_from_empty_selects_first(make, qtbot):
    segmented, _ = make()
    qtbot.keyClick(segmented, K.Key_Right)
    assert keys(segmented) == ("a",)


def test_single_space_on_selected_deselects(make, qtbot):
    segmented, emitted = make(selected="a")
    focus(segmented, qtbot)
    qtbot.keyClick(segmented, K.Key_Space)
    assert keys(segmented) == ()
    assert emitted[-1] == ()


def test_option_rects_are_integer_snapped_and_contiguous(make):
    segmented, _ = make()
    segmented.resize(401, segmented.height())
    rects = [segmented._option_rect(i) for i in range(4)]
    assert all(r.left() == int(r.left()) and r.width() == int(r.width()) for r in rects)
    assert all(rects[i + 1].left() - rects[i].right() == 1 for i in range(3))


def test_size_hint_and_height(make):
    segmented, _ = make()
    assert segmented.minimumSizeHint().width() > 0
    assert segmented.height() == 30
