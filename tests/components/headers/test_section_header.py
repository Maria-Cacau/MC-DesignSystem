"""Scenarios of DSSectionHeader (components/headers/section_header.py):

- Section header title
- Section header actions keep order
- Identifier names the root and the title
- Set identifier none clears the title
"""

from PyQt6.QtWidgets import QPushButton

from mc_designsystem.components import (
    DSLabel,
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


class TestSectionHeaderIdentifier:
    def test_identifier_names_the_root_and_the_title(self, add):
        # When
        header = add(DSSectionHeader("Orders", identifier="orders"))
        # Then
        assert header.objectName() == "orders"
        assert header.findChild(DSLabel, "orders.title") is not None

    def test_set_identifier_none_clears_the_title(self, add):
        # Given
        header = add(DSSectionHeader("Orders", identifier="orders"))
        # When
        header.set_identifier(None)
        # Then
        assert header.findChild(DSLabel, "orders.title") is None
