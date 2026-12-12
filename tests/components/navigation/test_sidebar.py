"""Scenarios of DSSidebar, DSNavItem and the nav item button (components/navigation):

TestSidebarGroups:
- Group with title adds a label
- Group without title has no label

TestSidebarSelection:
- Duplicate key raises
- Click emits key and becomes current
- No current key initially
- Set current selects without emitting
- Set current ignores unknown and disabled keys
- Selection is exclusive
- Disabled item does not emit on click
- Item disabled by data does not emit on click

TestSidebarItems:
- Item tag text and color
- Item tag none hides the badge
- Item tag in constructor
- Group spacing drives group label margins
- Item with icon image shows the glyph
- Item without image has no icon
- Item size hint is positive and stable

TestSidebarPalette:
- Default palette is dark brand

TestSidebarHeader:
- Header inherits the sidebar palette
- Header area has padding and divider below
- Changing sidebar palette reaches header
- Set header none removes area and divider
- Set header again restores area and divider
- Sidebar without header still has no current

TestSidebarIdentifier:
- Identifier names items by key and their text
- Items added later are named
- Item click emits the key
- Colliding keys raise
- Colliding keys in add group add nothing
- Duplicate key in add group adds nothing
- Set identifier none clears the items
"""

from dataclasses import replace
from enum import Enum

import pytest
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QColor
from PyQt6.QtWidgets import QAbstractButton, QLabel

from mc_designsystem.components import (
    DSAvatarProfile,
    DSImage,
    DSNavGroup,
    DSNavItem,
    DSSidebar,
)
from mc_designsystem.tokens import DSIcon
from tests.mocks import SignalRecorderMock
from tests.support.values import DARK


def items():
    return [
        DSNavItem("a", "Alpha", DSImage.from_icon(DSIcon.PRODUCTS)),
        DSNavItem("b", "Beta"),
        DSNavItem("c", "Gamma", enabled=False),
    ]


@pytest.fixture
def sidebar(qtbot):
    widget = DSSidebar(groups=[DSNavGroup("Group", items())])
    qtbot.addWidget(widget)
    widget.show()
    return widget


@pytest.fixture
def selected(sidebar):
    return SignalRecorderMock(sidebar.item_selected)


@pytest.fixture
def with_header(qtbot):
    header = DSAvatarProfile("Maria Cacau", "Gestão de pedidos", initials="MC")
    widget = DSSidebar(header=header, groups=[DSNavGroup("G", [DSNavItem("a", "A")])])
    qtbot.addWidget(widget)
    widget.show()
    return widget, header


class Page(Enum):
    ORDERS = 1


class TestSidebarGroups:
    def test_group_with_title_adds_a_label(self, qtbot):
        # Given
        widget = DSSidebar(groups=[DSNavGroup("Group", items())])
        qtbot.addWidget(widget)
        # When / Then
        assert len(widget._group_labels) == 1

    def test_group_without_title_has_no_label(self, qtbot):
        # Given
        widget = DSSidebar(groups=[DSNavGroup(None, items())])
        qtbot.addWidget(widget)
        # When / Then
        assert widget._group_labels == []


class TestSidebarSelection:
    def test_duplicate_key_raises(self, qtbot):
        # Given
        widget = DSSidebar()
        qtbot.addWidget(widget)
        # When / Then
        with pytest.raises(ValueError):
            widget.add_group(None, [DSNavItem("a", "A"), DSNavItem("a", "B")])

    def test_click_emits_key_and_becomes_current(self, sidebar, selected, qtbot):
        # When
        qtbot.mouseClick(sidebar._buttons["b"], Qt.MouseButton.LeftButton)
        # Then
        assert selected == ["b"]
        assert sidebar.current_key == "b"

    def test_no_current_key_initially(self, sidebar):
        # When / Then
        assert sidebar.current_key is None

    def test_set_current_selects_without_emitting(self, sidebar, selected):
        # When
        sidebar.set_current("a")
        # Then
        assert sidebar.current_key == "a"
        assert selected == []

    def test_set_current_ignores_unknown_and_disabled_keys(self, sidebar):
        # Given
        sidebar.set_current("a")
        sidebar.set_current("zz")
        # When
        sidebar.set_current("c")
        # Then
        assert sidebar.current_key == "a"

    def test_selection_is_exclusive(self, sidebar):
        # Given
        sidebar.set_current("a")
        # When
        sidebar.set_current("b")
        # Then
        assert not sidebar._buttons["a"].isChecked()
        assert sidebar._buttons["b"].isChecked()

    def test_disabled_item_does_not_emit_on_click(self, sidebar, qtbot):
        # When
        sidebar.set_item_enabled("b", False)
        # When / Then
        with qtbot.assertNotEmitted(sidebar.item_selected):
            qtbot.mouseClick(sidebar._buttons["b"], Qt.MouseButton.LeftButton)

    def test_item_disabled_by_data_does_not_emit_on_click(self, sidebar, qtbot):
        # When / Then
        with qtbot.assertNotEmitted(sidebar.item_selected):
            qtbot.mouseClick(sidebar._buttons["c"], Qt.MouseButton.LeftButton)


class TestSidebarItems:
    def test_item_tag_text_and_color(self, sidebar):
        # Given
        orange = QColor("#CF7347")
        # When
        sidebar.set_item_tag("a", "new", orange)
        # Given
        button = sidebar._buttons["a"]
        # When / Then
        assert button.tag == "new"
        assert button.tag_color == orange
        assert button._tag_badge.isVisibleTo(button)
        assert button._tag_badge.text == "new"

    def test_item_tag_none_hides_the_badge(self, sidebar):
        # Given
        sidebar.set_item_tag("a", "new")
        # When
        sidebar.set_item_tag("a", None)
        # Given
        button = sidebar._buttons["a"]
        # When / Then
        assert button.tag is None
        assert not button._tag_badge.isVisibleTo(button)

    def test_item_tag_in_constructor(self, qtbot):
        # Given
        widget = DSSidebar(
            groups=[
                DSNavGroup(
                    None, [DSNavItem("a", "A", tag="3", tag_color=QColor("red"))]
                )
            ]
        )
        qtbot.addWidget(widget)
        # When / Then
        assert widget._buttons["a"].tag == "3"
        assert widget._buttons["a"].tag_color == QColor("red")

    def test_group_spacing_drives_group_label_margins(self, sidebar):
        # When
        sidebar.set_group_spacing(20)
        # Then
        assert sidebar.group_spacing == 20
        # When
        expected_top = 20 - sidebar._layout.spacing()
        # Then
        assert sidebar._group_labels[0].contentsMargins().top() == expected_top

    def test_item_with_icon_image_shows_the_glyph(self, sidebar):
        # When / Then
        assert sidebar._buttons["a"]._icon_label.text() == DSIcon.PRODUCTS.value

    def test_item_without_image_has_no_icon(self, sidebar):
        # When / Then
        assert sidebar._buttons["b"]._icon_label is None

    def test_item_size_hint_is_positive_and_stable(self, sidebar):
        # Given
        button = sidebar._buttons["a"]
        # When
        first = button.sizeHint()
        # Then
        assert first.height() > 0
        assert button.sizeHint() == first


class TestSidebarPalette:
    def test_default_palette_is_dark_brand(self, sidebar):
        # When / Then
        assert sidebar.palette == DARK


class TestSidebarHeader:
    def test_header_inherits_the_sidebar_palette(self, with_header):
        # Given
        _, header = with_header
        # When / Then
        assert header.palette == DARK
        assert header.avatar.palette == DARK

    def test_header_area_has_padding_and_divider_below(self, with_header):
        # Given
        sidebar, _ = with_header
        # When
        margins = sidebar._header_area.layout().contentsMargins()
        # Then
        assert (margins.left(), margins.top(), margins.right(), margins.bottom()) == (
            14,
            14,
            14,
            14,
        )
        assert sidebar._divider.height() == 1

    def test_changing_sidebar_palette_reaches_header(self, with_header):
        # Given
        sidebar, header = with_header
        custom = replace(DARK, accent=QColor("#112233"))
        # When
        sidebar.set_palette(custom)
        # Then
        assert header.avatar.palette.accent == QColor("#112233")

    def test_set_header_none_removes_area_and_divider(self, with_header):
        # Given
        sidebar, _ = with_header
        # When
        sidebar.set_header(None)
        # Then
        assert sidebar._header_area is None
        assert sidebar._divider is None

    def test_set_header_again_restores_area_and_divider(self, with_header):
        # Given
        sidebar, _ = with_header
        sidebar.set_header(None)
        # When
        sidebar.set_header(DSAvatarProfile("A B"))
        # Then
        assert sidebar._header_area is not None
        assert sidebar._divider is not None

    def test_sidebar_without_header_still_has_no_current(self, qtbot):
        # Given
        widget = DSSidebar(groups=[DSNavGroup(None, [DSNavItem("a", "A")])])
        qtbot.addWidget(widget)
        # When / Then
        assert widget.current_key is None


class TestSidebarIdentifier:
    def test_identifier_names_items_by_key_and_their_text(self, add):
        # When
        bar = add(
            DSSidebar(
                groups=[
                    DSNavGroup(
                        "Menu",
                        [
                            DSNavItem(Page.ORDERS, "Orders"),
                            DSNavItem("new order", "New"),
                        ],
                    )
                ],
                identifier="nav",
            )
        )
        # Then
        assert bar.objectName() == "nav"
        assert bar.findChild(QAbstractButton, "nav.item.orders").text() == "Orders"
        assert bar.findChild(QAbstractButton, "nav.item.new_order") is not None
        assert bar.findChild(QLabel, "nav.item.orders.label").text() == "Orders"

    def test_items_added_later_are_named(self, add):
        # Given
        bar = add(DSSidebar(identifier="nav"))
        # When
        bar.add_group(None, [DSNavItem(Page.ORDERS, "Orders")])
        # Then
        assert bar.findChild(QAbstractButton, "nav.item.orders") is not None

    def test_item_click_emits_the_key(self, add, qtbot):
        # Given
        bar = add(
            DSSidebar(
                groups=[DSNavGroup(None, [DSNavItem(Page.ORDERS, "Orders")])],
                identifier="nav",
            )
        )
        # When
        with qtbot.waitSignal(bar.item_selected) as blocker:
            bar.findChild(QAbstractButton, "nav.item.orders").click()
        # Then
        assert blocker.args == [Page.ORDERS]

    def test_colliding_keys_raise(self, add):
        # Given
        groups = [DSNavGroup(None, [DSNavItem("A b", "x"), DSNavItem("a_b", "y")])]
        # When / Then
        with pytest.raises(ValueError):
            add(DSSidebar(groups=groups, identifier="nav"))

    def test_colliding_keys_in_add_group_add_nothing(self, add):
        # Given
        bar = add(
            DSSidebar(
                groups=[DSNavGroup(None, [DSNavItem("a_b", "x")])], identifier="nav"
            )
        )
        # When
        with pytest.raises(ValueError):
            bar.add_group("Group", [DSNavItem("ok", "Ok"), DSNavItem("A b", "y")])
        # Then
        assert list(bar._buttons) == ["a_b"]
        assert bar._group_labels == []
        assert bar._layout.count() == 1

    def test_duplicate_key_in_add_group_adds_nothing(self, add):
        # Given
        bar = add(DSSidebar(groups=[DSNavGroup(None, [DSNavItem("a", "A")])]))
        # When
        with pytest.raises(ValueError):
            bar.add_group("Group", [DSNavItem("b", "B"), DSNavItem("a", "A2")])
        # Then
        assert list(bar._buttons) == ["a"]
        assert bar._group_labels == []
        assert bar._layout.count() == 1

    def test_set_identifier_none_clears_the_items(self, add):
        # Given
        bar = add(
            DSSidebar(
                groups=[DSNavGroup(None, [DSNavItem(Page.ORDERS, "Orders")])],
                identifier="nav",
            )
        )
        # When
        bar.set_identifier(None)
        # Then
        assert bar.findChild(QAbstractButton, "nav.item.orders") is None
