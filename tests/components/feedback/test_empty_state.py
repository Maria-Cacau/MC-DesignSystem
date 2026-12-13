"""Scenarios of DSEmptyState (components/feedback/empty_state.py):

- Empty state shows icon image as glyph
- Empty state set image none hides icon
- Empty state set title
- Empty state message is optional
- Empty state is borderless by default and toggles
- Identifier names icon title and message
- Hidden message is still named

TestEmptyStateActions:
- Actions default to an empty tuple with the slot hidden
- Actions passed on init are shown
- Set actions shows and hides the slot
- Actions are centred in a row
- Set actions replaces and discards the old buttons
- Set actions keeps a button that stays
- Slot carries the actions style role
- Identifier names the actions slot
"""

import pytest
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QLabel, QWidget

from mc_designsystem.components import DSButton, DSEmptyState, DSImage
from mc_designsystem.components.containers import DSContainerStyle
from mc_designsystem.components.images._image_label import DSImageLabel
from mc_designsystem.helpers import DSStyleRole
from mc_designsystem.tokens import DSIcon


@pytest.fixture
def make_empty(qtbot):
    def build(*args, **kwargs):
        state = DSEmptyState(*args, **kwargs)
        qtbot.addWidget(state)
        return state

    return build


class TestEmptyState:
    def test_empty_state_shows_icon_image_as_glyph(self, make_empty):
        # When
        state = make_empty("t", image=DSImage.from_icon(DSIcon.SEARCH))
        # Then
        assert state._icon_label.text() == DSIcon.SEARCH.value
        assert state.image is not None

    def test_empty_state_set_image_none_hides_icon(self, make_empty):
        # Given
        state = make_empty("t", image=DSImage.from_icon(DSIcon.SEARCH))
        state.show()
        # When
        state.set_image(None)
        # Then
        assert state.image is None
        assert not state._icon_label.isVisibleTo(state)

    def test_empty_state_set_title(self, make_empty):
        # Given
        state = make_empty("t")
        # When
        state.set_title("new")
        # Then
        assert state._title_label.text() == "new"

    def test_empty_state_message_is_optional(self, make_empty):
        # Given
        state = make_empty("t", message="m")
        state.show()
        # When / Then
        assert state._message_label.isVisibleTo(state)
        # When
        state.set_message(None)
        # Then
        assert not state._message_label.isVisibleTo(state)
        # When
        state.set_message("again")
        # Then
        assert state._message_label.isVisibleTo(state)
        assert state._message_label.text() == "again"

    def test_empty_state_is_borderless_by_default_and_toggles(self, make_empty):
        # When
        state = make_empty("t")
        # Then
        assert state.bordered is False
        assert state._style is DSContainerStyle.TRANSPARENT
        # When
        state.set_bordered(True)
        # Then
        assert state.bordered is True
        assert state._style is DSContainerStyle.PLAIN
        assert state.graphicsEffect() is None


class TestEmptyStateIdentifier:
    def test_identifier_names_icon_title_and_message(self, add):
        # When
        empty = add(DSEmptyState("Empty", "Nothing here", identifier="orders"))
        # Then
        assert empty.objectName() == "orders"
        assert empty.findChild(QLabel, "orders.title").text() == "Empty"
        assert empty.findChild(QLabel, "orders.message").text() == "Nothing here"
        assert empty.findChild(DSImageLabel, "orders.icon") is not None

    def test_hidden_message_is_still_named(self, add):
        # When
        empty = add(DSEmptyState("Empty", identifier="orders"))
        # Then
        assert empty.findChild(QLabel, "orders.message") is not None


class TestEmptyStateActions:
    def test_actions_default_to_an_empty_tuple_with_the_slot_hidden(self, make_empty):
        # When
        state = make_empty("t")
        state.show()
        # Then
        assert state.actions == ()
        assert not state._actions_slot.isVisibleTo(state)

    def test_actions_passed_on_init_are_shown(self, make_empty):
        # Given
        first, second = DSButton("A"), DSButton("B")
        # When
        state = make_empty("t", actions=[first, second])
        state.show()
        # Then
        assert state.actions == (first, second)
        assert state._actions_slot.isVisibleTo(state)
        assert first.isVisibleTo(state)

    def test_set_actions_shows_and_hides_the_slot(self, make_empty):
        # Given
        state = make_empty("t")
        state.show()
        # When
        state.set_actions([DSButton("A")])
        # Then
        assert state._actions_slot.isVisibleTo(state)
        # When
        state.set_actions(None)
        # Then
        assert not state._actions_slot.isVisibleTo(state)
        # When
        state.set_actions([DSButton("A")])
        state.set_actions([])
        # Then
        assert state.actions == ()
        assert not state._actions_slot.isVisibleTo(state)

    def test_actions_are_centred_in_a_row(self, make_empty):
        # Given
        state = make_empty("t", actions=[DSButton("A"), DSButton("B")])
        state.resize(500, 300)
        state.show()
        first, second = state.actions
        # When
        slot = state._actions_slot
        row_center = (
            first.mapTo(state, first.rect().topLeft()).x()
            + second.mapTo(state, second.rect().bottomRight()).x()
        ) / 2
        # Then
        assert first.y() == second.y()
        assert first.x() < second.x()
        assert abs(row_center - state.width() / 2) <= 2
        assert abs(slot.mapTo(state, slot.rect().center()).x() - state.width() / 2) <= 2

    def test_actions_orientation_defaults_to_horizontal(self, make_empty):
        # When
        state = make_empty("t")
        # Then
        assert state.actions_orientation == Qt.Orientation.Horizontal

    def test_vertical_orientation_stacks_the_buttons_centred(self, make_empty):
        # Given
        state = make_empty(
            "t",
            actions=[DSButton("A"), DSButton("B")],
            actions_orientation=Qt.Orientation.Vertical,
        )
        state.resize(500, 340)
        state.show()
        first, second = state.actions
        slot = state._actions_slot
        # When
        slot_center = slot.mapTo(state, slot.rect().center()).x()
        # Then
        assert state.actions_orientation == Qt.Orientation.Vertical
        assert first.y() < second.y()
        assert first.x() == second.x()
        assert abs(slot_center - state.width() / 2) <= 2

    def test_set_actions_orientation_switches_the_direction(self, make_empty):
        # Given
        state = make_empty(
            "t",
            actions=[DSButton("A"), DSButton("B")],
            actions_orientation=Qt.Orientation.Vertical,
        )
        state.resize(500, 340)
        state.show()
        # When
        state.set_actions_orientation(Qt.Orientation.Horizontal)
        state.layout().activate()
        state._actions_slot.layout().activate()
        first, second = state.actions
        # Then
        assert first.y() == second.y()
        assert first.x() < second.x()

    def test_set_actions_replaces_and_discards_the_old_buttons(self, make_empty):
        # Given
        old = DSButton("Old")
        state = make_empty("t", actions=[old])
        new = DSButton("New")
        # When
        state.set_actions([new])
        # Then
        assert state.actions == (new,)
        assert old.parentWidget() is None
        assert new.parentWidget() is state._actions_slot
        assert state._actions_layout.count() == 1

    def test_set_actions_keeps_a_button_that_stays(self, make_empty):
        # Given
        keep, drop = DSButton("Keep"), DSButton("Drop")
        state = make_empty("t", actions=[keep, drop])
        # When
        state.set_actions([keep])
        # Then
        assert state.actions == (keep,)
        assert keep.parentWidget() is state._actions_slot
        assert drop.parentWidget() is None

    def test_slot_carries_the_actions_style_role(self, make_empty):
        # When
        state = make_empty("t")
        # Then
        assert (
            state._actions_slot.property("dsRole")
            == DSStyleRole.EMPTY_STATE_ACTIONS.value
        )


class TestEmptyStateActionsIdentifier:
    def test_identifier_names_the_actions_slot(self, add):
        # Given
        button = DSButton("Go")
        # When
        empty = add(DSEmptyState("Empty", actions=[button], identifier="orders"))
        # Then
        slot = empty.findChild(QWidget, "orders.actions")
        assert slot is not None
        assert button.parentWidget() is slot
