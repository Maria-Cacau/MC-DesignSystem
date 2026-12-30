"""Scenarios of DSInputBase (components/inputs/base.py):

- Label row is hidden without label
- Set label none hides row
- Asterisk follows required flag
- Status with message shows it in the status color
- Colors set before the field moves to another window stay
- Long message wraps and the field grows taller
- Clearing status hides message
- Status without message keeps it hidden
- Set enabled reaches wrapper and editor
- Field measures
- Field top is the same for any visible label
- Field top is smaller without label
- Palette is frozen
- Palette is the one given
- Set focus goes to the editor
"""

from dataclasses import FrozenInstanceError

import pytest
from PyQt6.QtGui import QColor, QPalette
from PyQt6.QtWidgets import QVBoxLayout, QWidget

from mc_designsystem.components import (
    DSAreaInput,
    DSDateInput,
    DSPalette,
    DSScrollArea,
    DSSelectInput,
    DSTextInput,
)
from mc_designsystem.tokens import COLORS, DSStatusType
from tests.support.text_color import text_color


@pytest.fixture
def make(qtbot):
    def build(*args, **kwargs):
        field = DSTextInput(*args, **kwargs)
        qtbot.addWidget(field)
        return field

    return build


def foreground(label):
    label.ensurePolished()
    return QWidget.palette(label).color(QPalette.ColorRole.WindowText)


class TestInputBase:
    def test_label_row_is_hidden_without_label(self, make):
        # When / Then
        assert make()._label_row.isHidden()

    def test_set_label_none_hides_row(self, make):
        # When
        field = make("Name")
        # Then
        assert not field._label_row.isHidden()
        # When
        field.set_label(None)
        # Then
        assert field._label_row.isHidden()

    def test_asterisk_follows_required_flag(self, make):
        # When
        field = make("Name")
        # Then
        assert field._mark.isHidden()
        # When
        field.set_required(True)
        # Then
        assert not field._mark.isHidden()
        assert foreground(field._mark) == COLORS.status_error_fg
        # When
        field.set_required(False)
        # Then
        assert field._mark.isHidden()

    def test_status_with_message_shows_it_in_the_status_color(self, make):
        # When
        field = make("Name")
        # Then
        assert field._message.isHidden()
        # When
        field.set_status(DSStatusType.ERROR, "bad")
        # Then
        assert not field._message.isHidden()
        assert field._message.text() == "bad"
        assert text_color(field._message) == DSStatusType.ERROR.color

    @pytest.mark.parametrize("build", [DSTextInput, DSAreaInput])
    def test_colors_set_before_the_field_moves_to_another_window_stay(
        self, qtbot, build
    ):
        # Given
        field = build("Name", placeholder="Placeholder")
        area = DSScrollArea(field)
        field.set_status(DSStatusType.ERROR, "bad")
        field.set_palette(DSPalette())
        window = QWidget()
        qtbot.addWidget(window)
        QVBoxLayout(window).addWidget(area)
        # When
        window.show()
        # Then
        placeholder = field._edit.palette().color(QPalette.ColorRole.PlaceholderText)
        assert text_color(field._message) == DSStatusType.ERROR.color
        assert foreground(field._label) == field.palette.text_muted
        assert placeholder == field.palette.text_subtle

    def test_long_message_wraps_and_the_field_grows_taller(self, qtbot):
        # Given
        long_message = (
            "copie o endereço completo da barra do navegador e cole aqui " * 3
        )
        heights = {}
        for key, message in (("short", "bad"), ("long", long_message)):
            field = DSTextInput("Name")
            window = QWidget()
            qtbot.addWidget(window)
            QVBoxLayout(window).addWidget(field)
            window.setFixedWidth(300)
            # When
            field.set_status(DSStatusType.ERROR, message)
            window.show()
            qtbot.wait(10)
            heights[key] = (field.height(), field._message.text())
        # Then
        assert heights["long"][0] > heights["short"][0]
        assert heights["long"][1] == long_message

    def test_clearing_status_hides_message(self, make):
        # Given
        field = make("Name")
        field.set_status(DSStatusType.ERROR, "bad")
        # When
        field.set_status(None)
        # Then
        assert field._message.isHidden()

    def test_status_without_message_keeps_it_hidden(self, make):
        # Given
        field = make("Name")
        # When
        field.set_status(DSStatusType.ERROR)
        # Then
        assert field._message.isHidden()

    def test_set_enabled_reaches_wrapper_and_editor(self, make):
        # Given
        field = make("X", text="a")
        # When
        field.set_enabled(False)
        # Then
        assert not field.isEnabled()
        assert not field._edit.isEnabled()
        # When
        field.set_enabled(True)
        # Then
        assert field._edit.isEnabled()

    def test_field_measures(self, make):
        # When
        field = make()
        # Then
        assert field._frame.height() == 34
        assert field.minimumWidth() == 142

    def test_field_top_is_the_same_for_any_visible_label(self, make):
        # When / Then
        assert make("Name").field_top == make(" ").field_top

    def test_field_top_is_smaller_without_label(self, make):
        # When / Then
        assert make().field_top < make("Name").field_top

    def test_palette_is_frozen(self, make):
        # Given
        field = make(palette=DSPalette())
        # When / Then
        with pytest.raises(FrozenInstanceError):
            field.palette.fill = QColor("red")

    def test_palette_is_the_one_given(self, make):
        # Given
        custom = DSPalette(fill=QColor("red"))
        # When / Then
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
    def test_set_focus_goes_to_the_editor(self, qtbot, build):
        # Given
        field = build()
        qtbot.addWidget(field)
        field.show()
        field.activateWindow()
        qtbot.waitUntil(field.isActiveWindow)
        # When
        field.setFocus()
        # Then
        qtbot.waitUntil(field._editor.hasFocus)
