import pytest
from PyQt6.QtCore import QPoint, Qt
from PyQt6.QtWidgets import QBoxLayout

from mc_designsystem.components import DSCheckbox, DSOption, DSPalette
from mc_designsystem.helpers import DSSelectable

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
    values = []
    group.selection_changed.connect(values.append)
    return values


def test_is_selectable(group):
    assert isinstance(group, DSSelectable)


def test_one_box_per_option(boxes):
    assert [box.text() for box in boxes] == ["Alpha", "Beta", "Gamma"]
    assert not boxes[2].isEnabled()
    assert boxes[0].isEnabled()


def test_default_layout_is_vertical_with_gap(group):
    assert group._layout.direction() == QBoxLayout.Direction.TopToBottom
    assert group._layout.spacing() == 8


def test_horizontal_orientation(group):
    group.set_orientation(Qt.Orientation.Horizontal)
    assert group._layout.direction() == QBoxLayout.Direction.LeftToRight
    assert group._layout.spacing() == 16
    group.set_orientation(Qt.Orientation.Vertical)
    assert group._layout.direction() == QBoxLayout.Direction.TopToBottom
    assert group._layout.spacing() == 8


@pytest.mark.parametrize("target", [box_point, label_point], ids=["box", "label"])
def test_click_selects_and_emits_once(qtbot, boxes, emitted, target):
    qtbot.mouseClick(boxes[0], Qt.MouseButton.LeftButton, pos=target(boxes[0]))
    assert boxes[0].isChecked()
    assert emitted == [(OPTS[0],)]


def test_second_click_deselects(qtbot, boxes, group):
    qtbot.mouseClick(boxes[1], Qt.MouseButton.LeftButton, pos=box_point(boxes[1]))
    qtbot.mouseClick(boxes[1], Qt.MouseButton.LeftButton, pos=box_point(boxes[1]))
    assert not boxes[1].isChecked()
    assert group.selected_options == ()


def test_click_on_disabled_box_does_not_emit(qtbot, boxes, group):
    with qtbot.assertNotEmitted(group.selection_changed):
        qtbot.mouseClick(boxes[2], Qt.MouseButton.LeftButton, pos=box_point(boxes[2]))
    assert not boxes[2].isChecked()


def test_set_checked_syncs_boxes_and_selection(group, boxes):
    group.set_checked(["b"])
    assert [box.isChecked() for box in boxes] == [False, True, False]
    assert group.selected_options == (OPTS[1],)


def test_set_checked_accepts_options_and_keys(group):
    group.set_checked([OPTS[0], "b"])
    assert group.selected_options == (OPTS[0], OPTS[1])


def test_set_checked_with_same_selection_does_not_emit(group, emitted):
    group.set_checked(["b"])
    emitted.clear()
    group.set_checked([OPTS[1]])
    assert emitted == []


def test_set_checked_unknown_key_raises(group):
    with pytest.raises(ValueError):
        group.set_checked(["zz"])


def test_label_not_clickable_ignores_label_clicks_only(qtbot, group, boxes):
    group.set_label_clickable(False)
    qtbot.mouseClick(boxes[0], Qt.MouseButton.LeftButton, pos=label_point(boxes[0]))
    assert not boxes[0].isChecked()
    qtbot.mouseClick(boxes[0], Qt.MouseButton.LeftButton, pos=box_point(boxes[0]))
    assert boxes[0].isChecked()


def test_label_clickable_again(qtbot, group, boxes):
    group.set_label_clickable(False)
    group.set_label_clickable(True)
    qtbot.mouseClick(boxes[0], Qt.MouseButton.LeftButton, pos=label_point(boxes[0]))
    assert boxes[0].isChecked()


def test_set_option_enabled_disables_box(group, boxes):
    group.set_option_enabled("b", False)
    assert not boxes[1].isEnabled()
    group.set_option_enabled(OPTS[1], True)
    assert boxes[1].isEnabled()


def test_single_mode_click_replaces_selection(qtbot, group, boxes):
    group.set_multiple(False)
    qtbot.mouseClick(boxes[0], Qt.MouseButton.LeftButton, pos=box_point(boxes[0]))
    qtbot.mouseClick(boxes[1], Qt.MouseButton.LeftButton, pos=box_point(boxes[1]))
    assert [box.isChecked() for box in boxes] == [False, True, False]


def test_without_allow_empty_box_stays_checked(qtbot, group, boxes, emitted):
    group.set_multiple(False)
    group.set_checked(["b"])
    group.set_allow_empty(False)
    emitted.clear()
    qtbot.mouseClick(boxes[1], Qt.MouseButton.LeftButton, pos=box_point(boxes[1]))
    assert boxes[1].isChecked()
    assert emitted == []


def test_multiple_to_single_keeps_first_box(group, boxes):
    group.set_checked(["a", "b"])
    group.set_multiple(False)
    assert [box.isChecked() for box in boxes] == [True, False, False]


def test_set_palette_reaches_every_box(group, boxes):
    palette = DSPalette()
    group.set_palette(palette)
    assert group.palette is palette
    assert all(box.palette is palette for box in boxes)


def test_programmatic_change_emits_once(group, emitted):
    group.set_checked(["a"])
    assert len(emitted) == 1
