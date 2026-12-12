"""Scenarios of DSCheckbox (components/inputs/checkbox.py):

- Is selectable
- One box per option
- Default layout is vertical with gap
- Horizontal orientation
- Click selects and emits once
- Second click deselects
- Click on disabled box does not emit
- Set checked syncs boxes and selection
- Set checked accepts options and keys
- Set checked with same selection does not emit
- Set checked unknown key raises
- Label not clickable ignores label clicks only
- Label clickable again
- Set option enabled disables box
- Single mode click replaces selection
- Without allow empty box stays checked
- Multiple to single keeps first box
- Set palette reaches every box
- Programmatic change emits once
- Identifier names items by key
- Items rebuilt by set options are named
- Named item click toggles
- Colliding keys raise
"""

from enum import Enum

import pytest
from PyQt6.QtCore import QPoint, Qt
from PyQt6.QtWidgets import QBoxLayout, QCheckBox

from mc_designsystem.components import DSCheckbox, DSOption, DSPalette
from mc_designsystem.helpers import DSSelectable
from tests.mocks import SignalRecorderMock

OPTS = [
    DSOption("a", "Alpha"),
    DSOption("b", "Beta"),
    DSOption("c", "Gamma", enabled=False),
]


def box_point(box):
    return QPoint(9, box.height() // 2)


def label_point(box):
    return QPoint(box.width() - 3, box.height() // 2)


@pytest.fixture
def group(qtbot):
    checkbox = DSCheckbox(OPTS)
    qtbot.addWidget(checkbox)
    checkbox.show()
    return checkbox


@pytest.fixture
def boxes(group):
    return list(group._boxes.values())


@pytest.fixture
def emitted(group):
    return SignalRecorderMock(group.selection_changed)


class Flag(Enum):
    PAID = 1


class TestCheckbox:
    def test_is_selectable(self, group):
        # When / Then
        assert isinstance(group, DSSelectable)

    def test_one_box_per_option(self, boxes):
        # When / Then
        assert [box.text() for box in boxes] == ["Alpha", "Beta", "Gamma"]
        assert not boxes[2].isEnabled()
        assert boxes[0].isEnabled()

    def test_default_layout_is_vertical_with_gap(self, group):
        # When / Then
        assert group._layout.direction() == QBoxLayout.Direction.TopToBottom
        assert group._layout.spacing() == 8

    def test_horizontal_orientation(self, group):
        # When
        group.set_orientation(Qt.Orientation.Horizontal)
        # Then
        assert group._layout.direction() == QBoxLayout.Direction.LeftToRight
        assert group._layout.spacing() == 16
        # When
        group.set_orientation(Qt.Orientation.Vertical)
        # Then
        assert group._layout.direction() == QBoxLayout.Direction.TopToBottom
        assert group._layout.spacing() == 8

    @pytest.mark.parametrize("target", [box_point, label_point], ids=["box", "label"])
    def test_click_selects_and_emits_once(self, qtbot, boxes, emitted, target):
        # When
        qtbot.mouseClick(boxes[0], Qt.MouseButton.LeftButton, pos=target(boxes[0]))
        # Then
        assert boxes[0].isChecked()
        assert emitted == [(OPTS[0],)]

    def test_second_click_deselects(self, qtbot, boxes, group):
        # Given
        qtbot.mouseClick(boxes[1], Qt.MouseButton.LeftButton, pos=box_point(boxes[1]))
        # When
        qtbot.mouseClick(boxes[1], Qt.MouseButton.LeftButton, pos=box_point(boxes[1]))
        # Then
        assert not boxes[1].isChecked()
        assert group.selected_options == ()

    def test_click_on_disabled_box_does_not_emit(self, qtbot, boxes, group):
        # When / Then
        with qtbot.assertNotEmitted(group.selection_changed):
            qtbot.mouseClick(
                boxes[2], Qt.MouseButton.LeftButton, pos=box_point(boxes[2])
            )
        # Then
        assert not boxes[2].isChecked()

    def test_set_checked_syncs_boxes_and_selection(self, group, boxes):
        # When
        group.set_checked(["b"])
        # Then
        assert [box.isChecked() for box in boxes] == [False, True, False]
        assert group.selected_options == (OPTS[1],)

    def test_set_checked_accepts_options_and_keys(self, group):
        # When
        group.set_checked([OPTS[0], "b"])
        # Then
        assert group.selected_options == (OPTS[0], OPTS[1])

    def test_set_checked_with_same_selection_does_not_emit(self, group, emitted):
        # Given
        group.set_checked(["b"])
        emitted.clear()
        # When
        group.set_checked([OPTS[1]])
        # Then
        assert emitted == []

    def test_set_checked_unknown_key_raises(self, group):
        # When / Then
        with pytest.raises(ValueError):
            group.set_checked(["zz"])

    def test_label_not_clickable_ignores_label_clicks_only(self, qtbot, group, boxes):
        # When
        group.set_label_clickable(False)
        qtbot.mouseClick(boxes[0], Qt.MouseButton.LeftButton, pos=label_point(boxes[0]))
        # Then
        assert not boxes[0].isChecked()
        # When
        qtbot.mouseClick(boxes[0], Qt.MouseButton.LeftButton, pos=box_point(boxes[0]))
        # Then
        assert boxes[0].isChecked()

    def test_label_clickable_again(self, qtbot, group, boxes):
        # Given
        group.set_label_clickable(False)
        group.set_label_clickable(True)
        # When
        qtbot.mouseClick(boxes[0], Qt.MouseButton.LeftButton, pos=label_point(boxes[0]))
        # Then
        assert boxes[0].isChecked()

    def test_set_option_enabled_disables_box(self, group, boxes):
        # When
        group.set_option_enabled("b", False)
        # Then
        assert not boxes[1].isEnabled()
        # When
        group.set_option_enabled(OPTS[1], True)
        # Then
        assert boxes[1].isEnabled()

    def test_single_mode_click_replaces_selection(self, qtbot, group, boxes):
        # Given
        group.set_multiple(False)
        qtbot.mouseClick(boxes[0], Qt.MouseButton.LeftButton, pos=box_point(boxes[0]))
        # When
        qtbot.mouseClick(boxes[1], Qt.MouseButton.LeftButton, pos=box_point(boxes[1]))
        # Then
        assert [box.isChecked() for box in boxes] == [False, True, False]

    def test_without_allow_empty_box_stays_checked(self, qtbot, group, boxes, emitted):
        # Given
        group.set_multiple(False)
        group.set_checked(["b"])
        group.set_allow_empty(False)
        emitted.clear()
        # When
        qtbot.mouseClick(boxes[1], Qt.MouseButton.LeftButton, pos=box_point(boxes[1]))
        # Then
        assert boxes[1].isChecked()
        assert emitted == []

    def test_multiple_to_single_keeps_first_box(self, group, boxes):
        # Given
        group.set_checked(["a", "b"])
        # When
        group.set_multiple(False)
        # Then
        assert [box.isChecked() for box in boxes] == [True, False, False]

    def test_set_palette_reaches_every_box(self, group, boxes):
        # Given
        palette = DSPalette()
        # When
        group.set_palette(palette)
        # Then
        assert group.palette is palette
        assert all(box.palette is palette for box in boxes)

    def test_programmatic_change_emits_once(self, group, emitted):
        # When
        group.set_checked(["a"])
        # Then
        assert len(emitted) == 1


class TestCheckboxIdentifier:
    def test_identifier_names_items_by_key(self, add):
        # When
        group = add(
            DSCheckbox(
                [DSOption(Flag.PAID, "Paid"), DSOption("Late", "Late")],
                identifier="filters",
            )
        )
        # Then
        assert group.objectName() == "filters"
        assert group.findChild(QCheckBox, "filters.item.paid").text() == "Paid"
        assert group.findChild(QCheckBox, "filters.item.late").text() == "Late"

    def test_items_rebuilt_by_set_options_are_named(self, add):
        # Given
        group = add(DSCheckbox([DSOption("a", "A")], identifier="filters"))
        # When
        group.set_options([DSOption("b", "B"), DSOption("c", "C")])
        # Then
        assert group.findChild(QCheckBox, "filters.item.a") is None
        assert group.findChild(QCheckBox, "filters.item.b") is not None
        assert group.findChild(QCheckBox, "filters.item.c") is not None

    def test_named_item_click_toggles(self, add, qtbot):
        # Given
        group = add(DSCheckbox([DSOption("a", "A")], identifier="filters"))
        group.show()
        box = group.findChild(QCheckBox, "filters.item.a")
        # When
        qtbot.mouseClick(box, Qt.MouseButton.LeftButton, pos=box_point(box))
        # Then
        assert group.is_selected("a")

    def test_colliding_keys_raise(self, add):
        # When / Then
        with pytest.raises(ValueError):
            add(
                DSCheckbox([DSOption("A b", "x"), DSOption("a_b", "y")], identifier="f")
            )
