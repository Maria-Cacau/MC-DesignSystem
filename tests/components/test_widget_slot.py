"""Scenarios of _DSWidgetSlot (components/_widget_slot.py):

- Empty slot is hidden and has no widget
- Setting a widget shows it and takes ownership
- Setting the same widget again keeps it alive
- Replacing deletes the previous widget
- Setting none empties and hides the slot
"""

import pytest
from PyQt6.QtCore import QCoreApplication, QEvent
from PyQt6.QtWidgets import QHBoxLayout, QPushButton, QWidget

from mc_designsystem.components._widget_slot import _DSWidgetSlot


def _flush_deletes() -> None:
    QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)


@pytest.fixture
def slot(add):
    host = add(QWidget())
    slot = _DSWidgetSlot()
    QHBoxLayout(host).addWidget(slot)
    host.show()
    yield slot


@pytest.fixture
def destroyed():
    return []


@pytest.fixture
def button(destroyed):
    widget = QPushButton("A")
    widget.destroyed.connect(lambda: destroyed.append(True))
    return widget


class TestWidgetSlot:
    def test_empty_slot_is_hidden_and_has_no_widget(self, slot):
        # When / Then
        assert slot.widget is None
        assert not slot.isVisible()

    def test_setting_a_widget_shows_it_and_takes_ownership(self, slot, button):
        # When
        slot.set_widget(button)
        # Then
        assert slot.widget is button
        assert button.parent() is slot
        assert slot.isVisible()

    def test_setting_the_same_widget_again_keeps_it_alive(
        self, slot, button, destroyed
    ):
        # Given
        slot.set_widget(button)
        # When
        slot.set_widget(button)
        _flush_deletes()
        # Then
        assert slot.widget is button
        assert destroyed == []

    def test_replacing_deletes_the_previous_widget(self, slot, button, destroyed):
        # Given
        slot.set_widget(button)
        other = QPushButton("B")
        # When
        slot.set_widget(other)
        _flush_deletes()
        # Then
        assert slot.widget is other
        assert destroyed == [True]

    def test_setting_none_empties_and_hides_the_slot(self, slot, button, destroyed):
        # Given
        slot.set_widget(button)
        # When
        slot.set_widget(None)
        _flush_deletes()
        # Then
        assert slot.widget is None
        assert not slot.isVisible()
        assert destroyed == [True]
