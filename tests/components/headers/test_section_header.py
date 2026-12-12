"""Scenarios of DSSectionHeader (components/headers/section_header.py):

- Section header title
- Section header actions keep order
"""

from PyQt6.QtWidgets import QPushButton

from mc_designsystem.components import (
    DSSectionHeader,
)


class TestSectionHeader:
    def test_section_header_title(self, add):
        # When
        header = add(DSSectionHeader("Pedidos"))
        # Then
        assert header.title == "Pedidos"
        # When
        header.title = "Clientes"
        # Then
        assert header.title == "Clientes"

    def test_section_header_actions_keep_order(self, add):
        # Given
        header = add(DSSectionHeader("Pedidos"))
        first, second = QPushButton("a"), QPushButton("b")
        # When
        header.add_action(first)
        header.add_action(second)
        # Then
        assert header._actions.count() == 2
        assert header._actions.itemAt(0).widget() is first
        assert header._actions.itemAt(1).widget() is second
        assert header.layout().itemAt(0).widget() is header._title_label
