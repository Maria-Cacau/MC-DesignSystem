from dataclasses import replace

import pytest
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QColor

from mc_designsystem.components import (
    DSAvatarProfile,
    DSImage,
    DSNavGroup,
    DSNavItem,
    DSPalette,
    DSSidebar,
)
from mc_designsystem.tokens import DSIcon

DARK = DSPalette.dark_brand()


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
    values = []
    sidebar.item_selected.connect(values.append)
    return values


def test_group_with_title_adds_a_label(qtbot):
    widget = DSSidebar(groups=[DSNavGroup("Group", items())])
    qtbot.addWidget(widget)
    assert len(widget._group_labels) == 1


def test_group_without_title_has_no_label(qtbot):
    widget = DSSidebar(groups=[DSNavGroup(None, items())])
    qtbot.addWidget(widget)
    assert widget._group_labels == []


def test_duplicate_key_raises(qtbot):
    widget = DSSidebar()
    qtbot.addWidget(widget)
    with pytest.raises(ValueError):
        widget.add_group(None, [DSNavItem("a", "A"), DSNavItem("a", "B")])


def test_click_emits_key_and_becomes_current(sidebar, selected, qtbot):
    qtbot.mouseClick(sidebar._buttons["b"], Qt.MouseButton.LeftButton)
    assert selected == ["b"]
    assert sidebar.current_key == "b"


def test_no_current_key_initially(sidebar):
    assert sidebar.current_key is None


def test_set_current_selects_without_emitting(sidebar, selected):
    sidebar.set_current("a")
    assert sidebar.current_key == "a"
    assert selected == []


def test_set_current_ignores_unknown_and_disabled_keys(sidebar):
    sidebar.set_current("a")
    sidebar.set_current("zz")
    sidebar.set_current("c")
    assert sidebar.current_key == "a"


def test_selection_is_exclusive(sidebar):
    sidebar.set_current("a")
    sidebar.set_current("b")
    assert not sidebar._buttons["a"].isChecked()
    assert sidebar._buttons["b"].isChecked()


def test_disabled_item_does_not_emit_on_click(sidebar, qtbot):
    sidebar.set_item_enabled("b", False)
    with qtbot.assertNotEmitted(sidebar.item_selected):
        qtbot.mouseClick(sidebar._buttons["b"], Qt.MouseButton.LeftButton)


def test_item_disabled_by_data_does_not_emit_on_click(sidebar, qtbot):
    with qtbot.assertNotEmitted(sidebar.item_selected):
        qtbot.mouseClick(sidebar._buttons["c"], Qt.MouseButton.LeftButton)


def test_item_tag_text_and_color(sidebar):
    orange = QColor("#CF7347")
    sidebar.set_item_tag("a", "new", orange)
    button = sidebar._buttons["a"]
    assert button.tag == "new"
    assert button.tag_color == orange
    assert button._tag_badge.isVisibleTo(button)
    assert button._tag_badge.text == "new"


def test_item_tag_none_hides_the_badge(sidebar):
    sidebar.set_item_tag("a", "new")
    sidebar.set_item_tag("a", None)
    button = sidebar._buttons["a"]
    assert button.tag is None
    assert not button._tag_badge.isVisibleTo(button)


def test_item_tag_in_constructor(qtbot):
    widget = DSSidebar(
        groups=[
            DSNavGroup(None, [DSNavItem("a", "A", tag="3", tag_color=QColor("red"))])
        ]
    )
    qtbot.addWidget(widget)
    assert widget._buttons["a"].tag == "3"
    assert widget._buttons["a"].tag_color == QColor("red")


def test_group_spacing_drives_group_label_margins(sidebar):
    sidebar.set_group_spacing(20)
    assert sidebar.group_spacing == 20
    expected_top = 20 - sidebar._layout.spacing()
    assert sidebar._group_labels[0].contentsMargins().top() == expected_top


def test_item_with_icon_image_shows_the_glyph(sidebar):
    assert sidebar._buttons["a"]._icon_label.text() == DSIcon.PRODUCTS.value


def test_item_without_image_has_no_icon(sidebar):
    assert sidebar._buttons["b"]._icon_label is None


def test_item_size_hint_is_positive_and_stable(sidebar):
    button = sidebar._buttons["a"]
    first = button.sizeHint()
    assert first.height() > 0
    assert button.sizeHint() == first


def test_default_palette_is_dark_brand(sidebar):
    assert sidebar.palette == DARK


@pytest.fixture
def with_header(qtbot):
    header = DSAvatarProfile("Maria Cacau", "Gestão de pedidos", initials="MC")
    widget = DSSidebar(header=header, groups=[DSNavGroup("G", [DSNavItem("a", "A")])])
    qtbot.addWidget(widget)
    widget.show()
    return widget, header


def test_header_inherits_the_sidebar_palette(with_header):
    _, header = with_header
    assert header.palette == DARK
    assert header.avatar.palette == DARK


def test_header_area_has_padding_and_divider_below(with_header):
    sidebar, _ = with_header
    margins = sidebar._header_area.layout().contentsMargins()
    assert (margins.left(), margins.top(), margins.right(), margins.bottom()) == (
        14,
        14,
        14,
        14,
    )
    assert sidebar._divider.height() == 1


def test_changing_sidebar_palette_reaches_header(with_header):
    sidebar, header = with_header
    custom = replace(DARK, accent=QColor("#112233"))
    sidebar.set_palette(custom)
    assert header.avatar.palette.accent == QColor("#112233")


def test_set_header_none_removes_area_and_divider(with_header):
    sidebar, _ = with_header
    sidebar.set_header(None)
    assert sidebar._header_area is None
    assert sidebar._divider is None


def test_set_header_again_restores_area_and_divider(with_header):
    sidebar, _ = with_header
    sidebar.set_header(None)
    sidebar.set_header(DSAvatarProfile("A B"))
    assert sidebar._header_area is not None
    assert sidebar._divider is not None


def test_sidebar_without_header_still_has_no_current(qtbot):
    widget = DSSidebar(groups=[DSNavGroup(None, [DSNavItem("a", "A")])])
    qtbot.addWidget(widget)
    assert widget.current_key is None
