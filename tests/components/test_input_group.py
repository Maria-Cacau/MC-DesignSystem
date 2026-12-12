import pytest
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QPushButton, QSizePolicy, QVBoxLayout, QWidget

from mc_designsystem.components import (
    DSAreaInput,
    DSButton,
    DSButtonType,
    DSButtonWidth,
    DSContainer,
    DSDateInput,
    DSInputGroup,
    DSSizeMode,
    DSTextInput,
)
from mc_designsystem.tokens import DSStatusType


@pytest.fixture
def parts():
    inputs = [DSDateInput("A"), DSDateInput("B")]
    actions = [DSButton("Go"), DSButton("Clear", DSButtonType.SECONDARY)]
    trailing = [DSButton("Save", DSButtonType.SECONDARY)]
    return inputs, actions, trailing


@pytest.fixture
def make_group(qtbot, parts):
    def build(**kwargs):
        inputs, actions, trailing = parts
        group = DSInputGroup(inputs, actions, trailing, **kwargs)
        qtbot.addWidget(group)
        return group

    return build


@pytest.fixture
def group(make_group):
    group = make_group()
    group.resize(900, 100)
    group.show()
    return group


def top_of(widget, group):
    return widget.mapTo(group, widget.rect().topLeft()).y()


def field_box_top(field, group):
    return field._frame.mapTo(group, field._frame.rect().topLeft()).y() + 2


def test_is_container(group):
    assert isinstance(group, DSContainer)


def test_layout_order_inputs_actions_stretch_trailing(group, parts):
    inputs, actions, trailing = parts
    layout = group.layout()
    widgets = [layout.itemAt(i).widget() for i in range(layout.count())]
    assert widgets[:2] == inputs
    assert [w.findChild(QPushButton) for w in widgets[2:4]] == actions
    assert widgets[4] is None
    assert widgets[5].findChild(QPushButton) is trailing[0]


def test_layout_spacing_and_margins(group):
    layout = group.layout()
    assert layout.spacing() == 14
    assert layout.contentsMargins().left() == 18
    assert layout.contentsMargins().top() == 14


def test_trailing_sits_to_the_right_of_actions(group, parts):
    _, actions, trailing = parts
    trailing_left = trailing[0].mapTo(group, trailing[0].rect().topLeft()).x()
    actions_right = actions[1].mapTo(group, actions[1].rect().topRight()).x()
    assert trailing_left > actions_right + 50


def test_actions_and_trailing_are_exposed_in_order(make_group, parts):
    group = make_group()
    _, actions, trailing = parts
    assert group.actions == tuple(actions)
    assert group.trailing == tuple(trailing)


def test_buttons_align_with_the_field_box_top(group, parts):
    inputs, actions, trailing = parts
    expected = field_box_top(inputs[0], group)
    assert all(top_of(b, group) == expected for b in actions + trailing)


def test_alignment_holds_with_status_message(group, parts, qtbot):
    inputs, actions, trailing = parts
    inputs[1].set_status(DSStatusType.ERROR, "Data inválida")
    group.layout().invalidate()
    qtbot.wait(1)
    expected = field_box_top(inputs[0], group)
    assert all(top_of(b, group) == expected for b in actions + trailing)


def test_field_box_and_button_have_the_same_height(group, parts):
    inputs, actions, _ = parts
    assert inputs[0]._frame.height() - 4 == actions[0].height()


def test_buttons_align_without_labels(make_group, parts, qtbot):
    inputs, actions, _ = parts
    for field in inputs:
        field.set_label(None)
    group = make_group()
    group.resize(900, 100)
    group.show()
    qtbot.wait(1)
    expected = field_box_top(inputs[0], group)
    assert all(top_of(b, group) == expected for b in actions)


def test_blank_label_aligns_like_a_real_label(qtbot):
    group = DSInputGroup([DSDateInput("A"), DSTextInput(" ")], [DSButton("Go")])
    qtbot.addWidget(group)
    group.resize(900, 100)
    group.show()
    first, second = group._inputs
    assert first.field_top == second.field_top


def test_buttons_default_to_auto_width(make_group, parts):
    group = make_group()
    _, actions, trailing = parts
    assert group.button_width is DSButtonWidth.AUTO
    assert all(b.width_mode is DSButtonWidth.AUTO for b in actions + trailing)


def test_set_button_width_applies_to_all_and_per_button_override_wins_after(
    make_group, parts
):
    group = make_group()
    _, actions, trailing = parts
    group.set_button_width(DSButtonWidth.DEFAULT)
    assert group.button_width is DSButtonWidth.DEFAULT
    assert all(b.width_mode is DSButtonWidth.DEFAULT for b in actions + trailing)
    actions[0].width_mode = DSButtonWidth.AUTO
    assert actions[0].width_mode is DSButtonWidth.AUTO
    assert actions[1].width_mode is DSButtonWidth.DEFAULT
    assert trailing[0].width_mode is DSButtonWidth.DEFAULT


def test_default_width_mode_is_fill(group):
    assert group.width_mode is DSSizeMode.FILL
    assert group.sizePolicy().horizontalPolicy() == QSizePolicy.Policy.Expanding


def test_fit_mode_shrinks_to_content(make_group, parts, qtbot):
    host = QWidget()
    qtbot.addWidget(host)
    QVBoxLayout(host)
    group = make_group()
    host.layout().addWidget(group)
    group.set_width_mode(DSSizeMode.FIT)
    host.resize(900, 120)
    host.show()
    qtbot.wait(1)
    assert group.width_mode is DSSizeMode.FIT
    assert group.sizePolicy().horizontalPolicy() == QSizePolicy.Policy.Maximum
    assert group.width() == group.sizeHint().width()
    _, actions, trailing = parts
    assert (
        trailing[0].mapTo(group, trailing[0].rect().topLeft()).x()
        > actions[1].mapTo(group, actions[1].rect().topLeft()).x()
    )


def test_fill_after_fit_releases_the_maximum(make_group):
    group = make_group()
    group.set_width_mode(DSSizeMode.FIT)
    group.set_width_mode(DSSizeMode.FILL)
    assert group.maximumWidth() > 10000
    assert group.width_mode is DSSizeMode.FILL


def test_fixed_mode_locks_the_current_width_and_fill_releases_it(make_group):
    group = make_group()
    group.resize(700, 80)
    group.set_width_mode(DSSizeMode.FIXED)
    assert group.minimumWidth() == group.maximumWidth() == 700
    group.set_width_mode(DSSizeMode.FILL)
    assert group.minimumWidth() == 0


@pytest.fixture
def submit_group(qtbot):
    group = DSInputGroup(
        [DSTextInput("CPF"), DSDateInput("D")], [DSButton("Verificar")]
    )
    qtbot.addWidget(group)
    group.show()
    clicks = []
    button = group.layout().itemAt(2).widget().findChild(QPushButton)
    button.clicked.connect(lambda: clicks.append(1))
    return group, button, clicks


def test_submit_action_defaults_to_none_and_enter_does_nothing(submit_group, qtbot):
    group, _, clicks = submit_group
    text_input, _ = group._inputs
    assert group.submit_action is None
    qtbot.keyClick(text_input.focusProxy(), Qt.Key.Key_Return)
    assert clicks == []


@pytest.mark.parametrize("field_index", [0, 1], ids=["text", "date"])
@pytest.mark.parametrize(
    "key", [Qt.Key.Key_Return, Qt.Key.Key_Enter], ids=["return", "keypad-enter"]
)
def test_enter_clicks_the_submit_action_once(submit_group, qtbot, field_index, key):
    group, button, clicks = submit_group
    group.set_submit_action(button)
    assert group.submit_action is button
    qtbot.keyClick(group._inputs[field_index].focusProxy(), key)
    assert clicks == [1]


def test_other_keys_do_not_submit(submit_group, qtbot):
    group, button, clicks = submit_group
    group.set_submit_action(button)
    qtbot.keyClick(group._inputs[0].focusProxy(), Qt.Key.Key_A)
    assert clicks == []


def test_clearing_submit_action_disables_enter(submit_group, qtbot):
    group, button, clicks = submit_group
    group.set_submit_action(button)
    group.set_submit_action(None)
    for field in group._inputs:
        qtbot.keyClick(field.focusProxy(), Qt.Key.Key_Return)
    assert clicks == []


def test_enter_in_area_input_is_a_newline(qtbot):
    group = DSInputGroup([DSAreaInput("Obs")], [DSButton("Go")])
    qtbot.addWidget(group)
    group.show()
    clicks = []
    button = group.layout().itemAt(1).widget().findChild(QPushButton)
    button.clicked.connect(lambda: clicks.append(1))
    group.set_submit_action(button)
    qtbot.keyClick(group._inputs[0].focusProxy(), Qt.Key.Key_Return)
    assert clicks == []
    assert group._inputs[0].text == "\n"
