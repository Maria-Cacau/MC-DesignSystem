"""Scenarios of DSEmptyState (components/feedback/empty_state.py):

- Empty state shows icon image as glyph
- Empty state set image none hides icon
- Empty state set title
- Empty state message is optional
- Empty state is borderless by default and toggles
- Identifier names icon title and message
- Hidden message is still named
"""

import pytest
from PyQt6.QtWidgets import QLabel

from mc_designsystem.components import DSEmptyState, DSImage
from mc_designsystem.components.containers import DSContainerStyle
from mc_designsystem.components.images._image_label import DSImageLabel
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
