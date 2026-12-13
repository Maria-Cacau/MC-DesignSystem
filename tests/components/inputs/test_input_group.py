"""Scenarios of DSInputGroup (components/inputs/input_group.py):

TestInputGroupLayout:
- Is container
- Layout order inputs actions stretch trailing
- Layout spacing and margins
- Trailing sits to the right of actions
- Actions and trailing are exposed in order

TestInputGroupAlignment:
- Buttons align with the field box top
- Alignment holds with status message
- Field box and button have the same height
- Buttons align without labels
- Blank label aligns like a real label

TestInputGroupButtonWidth:
- Buttons default to auto width
- Set button width applies to all and per button override wins after
- Default width mode is fill
- Fit mode shrinks to content
- Fill after fit releases the maximum
- Fixed mode locks the current width and fill releases it

TestInputGroupSubmit:
- Submit action defaults to none and enter does nothing
- Enter clicks the submit action once
- Other keys do not submit
- Clearing submit action disables enter
- Enter does not submit while the action is loading
- Enter in area input is a newline

TestInputGroupIdentifier:
- Identifier names the group and leaves the fields alone
"""

import pytest
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QPushButton, QSizePolicy, QVBoxLayout, QWidget

from mc_designsystem.components import (
    DSAreaInput,
    DSButton,
    DSButtonState,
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


class TestInputGroupLayout:
    def test_is_container(self, group):
        # When / Then
        assert isinstance(group, DSContainer)

    def test_layout_order_inputs_actions_stretch_trailing(self, group, parts):
        # Given
        inputs, actions, trailing = parts
        layout = group.layout()
        # When
        widgets = [layout.itemAt(i).widget() for i in range(layout.count())]
        # Then
        assert widgets[:2] == inputs
        assert [w.findChild(QPushButton) for w in widgets[2:4]] == actions
        assert widgets[4] is None
        assert widgets[5].findChild(QPushButton) is trailing[0]

    def test_layout_spacing_and_margins(self, group):
        # When
        layout = group.layout()
        # Then
        assert layout.spacing() == 14
        assert layout.contentsMargins().left() == 18
        assert layout.contentsMargins().top() == 14

    def test_trailing_sits_to_the_right_of_actions(self, group, parts):
        # Given
        _, actions, trailing = parts
        trailing_left = trailing[0].mapTo(group, trailing[0].rect().topLeft()).x()
        # When
        actions_right = actions[1].mapTo(group, actions[1].rect().topRight()).x()
        # Then
        assert trailing_left > actions_right + 50

    def test_actions_and_trailing_are_exposed_in_order(self, make_group, parts):
        # Given
        group = make_group()
        _, actions, trailing = parts
        # When / Then
        assert group.actions == tuple(actions)
        assert group.trailing == tuple(trailing)


class TestInputGroupAlignment:
    def test_buttons_align_with_the_field_box_top(self, group, parts):
        # Given
        inputs, actions, trailing = parts
        # When
        expected = field_box_top(inputs[0], group)
        # Then
        assert all(top_of(b, group) == expected for b in actions + trailing)

    def test_alignment_holds_with_status_message(self, group, parts, qtbot):
        # Given
        inputs, actions, trailing = parts
        # When
        inputs[1].set_status(DSStatusType.ERROR, "Data inválida")
        group.layout().invalidate()
        qtbot.wait(1)
        expected = field_box_top(inputs[0], group)
        # Then
        assert all(top_of(b, group) == expected for b in actions + trailing)

    def test_field_box_and_button_have_the_same_height(self, group, parts):
        # Given
        inputs, actions, _ = parts
        # When / Then
        assert inputs[0]._frame.height() - 4 == actions[0].height()

    def test_buttons_align_without_labels(self, make_group, parts, qtbot):
        # Given
        inputs, actions, _ = parts
        # When
        for field in inputs:
            field.set_label(None)
        group = make_group()
        group.resize(900, 100)
        group.show()
        qtbot.wait(1)
        expected = field_box_top(inputs[0], group)
        # Then
        assert all(top_of(b, group) == expected for b in actions)

    def test_blank_label_aligns_like_a_real_label(self, qtbot):
        # Given
        group = DSInputGroup([DSDateInput("A"), DSTextInput(" ")], [DSButton("Go")])
        qtbot.addWidget(group)
        group.resize(900, 100)
        group.show()
        first, second = group._inputs
        # When / Then
        assert first.field_top == second.field_top


class TestInputGroupButtonWidth:
    def test_buttons_default_to_auto_width(self, make_group, parts):
        # Given
        group = make_group()
        _, actions, trailing = parts
        # When / Then
        assert group.button_width is DSButtonWidth.AUTO
        assert all(b.width_mode is DSButtonWidth.AUTO for b in actions + trailing)

    def test_set_button_width_applies_to_all_and_per_button_override_wins_after(
        self, make_group, parts
    ):
        # Given
        group = make_group()
        _, actions, trailing = parts
        # When
        group.set_button_width(DSButtonWidth.DEFAULT)
        # Then
        assert group.button_width is DSButtonWidth.DEFAULT
        assert all(b.width_mode is DSButtonWidth.DEFAULT for b in actions + trailing)
        # When
        actions[0].width_mode = DSButtonWidth.AUTO
        # Then
        assert actions[0].width_mode is DSButtonWidth.AUTO
        assert actions[1].width_mode is DSButtonWidth.DEFAULT
        assert trailing[0].width_mode is DSButtonWidth.DEFAULT

    def test_default_width_mode_is_fill(self, group):
        # When / Then
        assert group.width_mode is DSSizeMode.FILL
        assert group.sizePolicy().horizontalPolicy() == QSizePolicy.Policy.Expanding

    def test_fit_mode_shrinks_to_content(self, make_group, parts, qtbot):
        # Given
        host = QWidget()
        qtbot.addWidget(host)
        _, actions, trailing = parts
        # When
        QVBoxLayout(host)
        group = make_group()
        host.layout().addWidget(group)
        group.set_width_mode(DSSizeMode.FIT)
        host.resize(900, 120)
        host.show()
        qtbot.wait(1)
        # Then
        assert group.width_mode is DSSizeMode.FIT
        assert group.sizePolicy().horizontalPolicy() == QSizePolicy.Policy.Maximum
        assert group.width() == group.sizeHint().width()
        assert (
            trailing[0].mapTo(group, trailing[0].rect().topLeft()).x()
            > actions[1].mapTo(group, actions[1].rect().topLeft()).x()
        )

    def test_fill_after_fit_releases_the_maximum(self, make_group):
        # Given
        group = make_group()
        group.set_width_mode(DSSizeMode.FIT)
        # When
        group.set_width_mode(DSSizeMode.FILL)
        # Then
        assert group.maximumWidth() > 10000
        assert group.width_mode is DSSizeMode.FILL

    def test_fixed_mode_locks_the_current_width_and_fill_releases_it(self, make_group):
        # Given
        group = make_group()
        group.resize(700, 80)
        # When
        group.set_width_mode(DSSizeMode.FIXED)
        # Then
        assert group.minimumWidth() == group.maximumWidth() == 700
        # When
        group.set_width_mode(DSSizeMode.FILL)
        # Then
        assert group.minimumWidth() == 0


class TestInputGroupSubmit:
    def test_submit_action_defaults_to_none_and_enter_does_nothing(
        self, submit_group, qtbot
    ):
        # Given
        group, _, clicks = submit_group
        text_input, _ = group._inputs
        # When / Then
        assert group.submit_action is None
        # When
        qtbot.keyClick(text_input.focusProxy(), Qt.Key.Key_Return)
        # Then
        assert clicks == []

    @pytest.mark.parametrize("field_index", [0, 1], ids=["text", "date"])
    @pytest.mark.parametrize(
        "key", [Qt.Key.Key_Return, Qt.Key.Key_Enter], ids=["return", "keypad-enter"]
    )
    def test_enter_clicks_the_submit_action_once(
        self, submit_group, qtbot, field_index, key
    ):
        # Given
        group, button, clicks = submit_group
        # When
        group.set_submit_action(button)
        # Then
        assert group.submit_action is button
        # When
        qtbot.keyClick(group._inputs[field_index].focusProxy(), key)
        # Then
        assert clicks == [1]

    def test_other_keys_do_not_submit(self, submit_group, qtbot):
        # Given
        group, button, clicks = submit_group
        group.set_submit_action(button)
        # When
        qtbot.keyClick(group._inputs[0].focusProxy(), Qt.Key.Key_A)
        # Then
        assert clicks == []

    def test_clearing_submit_action_disables_enter(self, submit_group, qtbot):
        # Given
        group, button, clicks = submit_group
        group.set_submit_action(button)
        group.set_submit_action(None)
        # When
        for field in group._inputs:
            qtbot.keyClick(field.focusProxy(), Qt.Key.Key_Return)
        # Then
        assert clicks == []

    @pytest.mark.parametrize("field_index", [0, 1], ids=["text", "date"])
    def test_enter_does_not_submit_while_the_action_is_loading(
        self, submit_group, qtbot, field_index
    ):
        # Given
        group, button, clicks = submit_group
        group.set_submit_action(button)
        button.update_state(DSButtonState.LOADING)
        # When
        qtbot.keyClick(group._inputs[field_index].focusProxy(), Qt.Key.Key_Return)
        # Then
        assert clicks == []

    def test_enter_in_area_input_is_a_newline(self, qtbot):
        # Given
        group = DSInputGroup([DSAreaInput("Obs")], [DSButton("Go")])
        qtbot.addWidget(group)
        group.show()
        clicks = []
        button = group.layout().itemAt(1).widget().findChild(QPushButton)
        button.clicked.connect(lambda: clicks.append(1))
        group.set_submit_action(button)
        # When
        qtbot.keyClick(group._inputs[0].focusProxy(), Qt.Key.Key_Return)
        # Then
        assert clicks == []
        assert group._inputs[0].text == "\n"


class TestInputGroupIdentifier:
    def test_identifier_names_the_group_and_leaves_the_fields_alone(self, add):
        # Given
        name = DSTextInput("Name")
        # When
        group = add(DSInputGroup([name], [DSButton("Go")], identifier="filters"))
        # Then
        assert group.objectName() == "filters"
        assert name.objectName() == ""
