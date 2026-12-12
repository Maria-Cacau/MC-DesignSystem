from dataclasses import FrozenInstanceError

import pytest
from PyQt6.QtGui import QColor, QPalette

from mc_designsystem.components import (
    DSAreaInput,
    DSDateInput,
    DSPalette,
    DSSelectInput,
    DSTextInput,
)
from mc_designsystem.tokens import COLORS, DSStatusType


@pytest.fixture
def make(qtbot):
    def build(*args, **kwargs):
        field = DSTextInput(*args, **kwargs)
        qtbot.addWidget(field)
        return field

    return build


def foreground(label):
    return label.palette().color(QPalette.ColorRole.WindowText)


def test_label_row_is_hidden_without_label(make):
    assert make()._label_row.isHidden()


def test_set_label_none_hides_row(make):
    field = make("Name")
    assert not field._label_row.isHidden()
    field.set_label(None)
    assert field._label_row.isHidden()


def test_asterisk_follows_required_flag(make):
    field = make("Name")
    assert field._mark.isHidden()
    field.set_required(True)
    assert not field._mark.isHidden()
    assert foreground(field._mark) == COLORS.status_error_fg
    field.set_required(False)
    assert field._mark.isHidden()


def test_status_with_message_shows_it_in_the_status_color(make):
    field = make("Name")
    assert field._message.isHidden()
    field.set_status(DSStatusType.ERROR, "bad")
    assert not field._message.isHidden()
    assert field._message.text() == "bad"
    assert foreground(field._message) == DSStatusType.ERROR.color


def test_clearing_status_hides_message(make):
    field = make("Name")
    field.set_status(DSStatusType.ERROR, "bad")
    field.set_status(None)
    assert field._message.isHidden()


def test_status_without_message_keeps_it_hidden(make):
    field = make("Name")
    field.set_status(DSStatusType.ERROR)
    assert field._message.isHidden()


def test_set_enabled_reaches_wrapper_and_editor(make):
    field = make("X", text="a")
    field.set_enabled(False)
    assert not field.isEnabled()
    assert not field._edit.isEnabled()
    field.set_enabled(True)
    assert field._edit.isEnabled()


def test_field_measures(make):
    field = make()
    assert field._frame.height() == 34
    assert field.minimumWidth() == 142


def test_field_top_is_the_same_for_any_visible_label(make):
    assert make("Name").field_top == make(" ").field_top


def test_field_top_is_smaller_without_label(make):
    assert make().field_top < make("Name").field_top


def test_palette_is_frozen(make):
    field = make(palette=DSPalette())
    with pytest.raises(FrozenInstanceError):
        field.palette.fill = QColor("red")


def test_palette_is_the_one_given(make):
    custom = DSPalette(fill=QColor("red"))
    assert make(palette=custom).palette is custom


@pytest.mark.parametrize(
    "build",
    [
        lambda: DSTextInput("t"),
        lambda: DSDateInput("d"),
        lambda: DSAreaInput("a"),
        lambda: DSSelectInput(label="s"),
    ],
    ids=["text", "date", "area", "select"],
)
def test_set_focus_goes_to_the_editor(qtbot, build):
    field = build()
    qtbot.addWidget(field)
    field.show()
    field.activateWindow()
    qtbot.waitUntil(field.isActiveWindow)
    field.setFocus()
    qtbot.waitUntil(field._editor.hasFocus)
