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
- Help text shows under every kind of field without status, and is removed by none or empty
- Status message takes the place of the help text, which returns when the status goes away
- Status without message, or message without status, keeps the help text
- Help text set during a status shows only after it
- Help text color follows the palette and a long one makes the field taller
- Status image goes with the message, in the status color, and leaves with it

Left out: the icon painting and sizes (DSLabel) and how the texts look (snapshots).
"""

from dataclasses import FrozenInstanceError, replace

import pytest
from PyQt6.QtGui import QColor, QPalette
from PyQt6.QtWidgets import QLabel, QVBoxLayout, QWidget

from mc_designsystem.components import (
    DSAreaInput,
    DSDateInput,
    DSImage,
    DSPalette,
    DSScrollArea,
    DSSelectInput,
    DSTextInput,
)
from mc_designsystem.tokens import COLORS, DSIcon, DSStatusType
from tests.support.pixels import ink_bounds
from tests.support.values import BLUE, RED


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
        assert foreground(field._message) == DSStatusType.ERROR.color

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
        assert foreground(field._message) == DSStatusType.ERROR.color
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


@pytest.fixture(
    params=[DSTextInput, DSAreaInput, DSDateInput, DSSelectInput],
    ids=["text", "area", "date", "select"],
)
def any_field(request, qtbot):
    field = request.param(identifier="field")
    qtbot.addWidget(field)
    return field


def message_of(field):
    return field.findChild(QLabel, "field.error")


def shown_message(field):
    label = message_of(field)
    return label.text() if label.isVisibleTo(field) else None


class TestInputBaseHelpText:
    def test_field_starts_without_help_text(self, any_field):
        # When / Then
        assert any_field.help_text is None
        assert shown_message(any_field) is None

    def test_help_text_shows_without_status(self, any_field):
        # When
        any_field.set_help_text("Use 11 digits")
        # Then
        assert any_field.help_text == "Use 11 digits"
        assert shown_message(any_field) == "Use 11 digits"
        assert foreground(message_of(any_field)) == COLORS.fg_muted

    @pytest.mark.parametrize("empty", [None, ""], ids=["none", "empty"])
    def test_none_or_empty_removes_the_help_text(self, any_field, empty):
        # Given
        any_field.set_help_text("Use 11 digits")
        # When
        any_field.set_help_text(empty)
        # Then
        assert shown_message(any_field) is None

    def test_removed_with_none_reads_as_none(self, make):
        # Given
        field = make()
        field.set_help_text("Use 11 digits")
        # When
        field.set_help_text(None)
        # Then
        assert field.help_text is None

    @pytest.mark.xfail(
        strict=True,
        raises=AssertionError,
        reason="set_help_text('') removes the text but help_text returns ''",
    )
    def test_removed_with_empty_text_reads_as_none(self, make):
        # Given
        field = make()
        field.set_help_text("Use 11 digits")
        # When
        field.set_help_text("")
        # Then
        assert field.help_text is None

    def test_status_message_replaces_the_help_text_until_the_status_goes(
        self, any_field
    ):
        # Given
        any_field.set_help_text("Use 11 digits")
        # When
        any_field.set_status(DSStatusType.ERROR, "Invalid phone")
        # Then
        assert shown_message(any_field) == "Invalid phone"
        assert foreground(message_of(any_field)) == DSStatusType.ERROR.color
        assert any_field.help_text == "Use 11 digits"
        # When
        any_field.set_status(None)
        # Then
        assert shown_message(any_field) == "Use 11 digits"
        assert foreground(message_of(any_field)) == COLORS.fg_muted

    @pytest.mark.parametrize(
        ("status", "message"),
        [
            (DSStatusType.ERROR, None),
            (DSStatusType.ERROR, ""),
            (None, "Invalid phone"),
        ],
        ids=["status-only", "status-empty-message", "message-only"],
    )
    def test_help_text_stays_without_both_status_and_message(
        self, make, status, message
    ):
        # Given
        field = make(identifier="field")
        field.set_help_text("Use 11 digits")
        # When
        field.set_status(status, message)
        # Then
        assert shown_message(field) == "Use 11 digits"
        assert foreground(message_of(field)) == COLORS.fg_muted

    def test_help_text_set_during_a_status_shows_after_it(self, make):
        # Given
        field = make(identifier="field")
        field.set_status(DSStatusType.ERROR, "Invalid phone")
        # When
        field.set_help_text("Use 11 digits")
        # Then
        assert shown_message(field) == "Invalid phone"
        # When
        field.set_status(None)
        # Then
        assert shown_message(field) == "Use 11 digits"

    def test_help_text_color_follows_the_palette(self, make):
        # Given
        field = make(identifier="field")
        field.set_help_text("Use 11 digits")
        # When
        field.set_palette(replace(DSPalette(), text_muted=BLUE))
        # Then
        assert foreground(message_of(field)) == BLUE

    def test_long_help_text_makes_the_field_taller_until_removed(self, qtbot):
        # Given
        window = QWidget()
        qtbot.addWidget(window)
        field = DSTextInput("Name")
        layout = QVBoxLayout(window)
        layout.addWidget(field)
        layout.addStretch(1)
        window.resize(300, 400)
        window.show()
        qtbot.wait(10)
        bare = field.height()
        # When
        field.set_help_text("Use the full address of the browser bar " * 4)
        # Then
        qtbot.waitUntil(lambda: field.height() > bare + 20)
        # When
        field.set_help_text(None)
        # Then
        qtbot.waitUntil(lambda: field.height() == bare)


class TestInputBaseStatusImage:
    @pytest.mark.parametrize(
        "status", [DSStatusType.ERROR, DSStatusType.SUCCESS], ids=lambda s: s.name
    )
    def test_image_is_painted_with_the_message_in_the_status_color(self, qtbot, status):
        # Given
        field = DSTextInput(identifier="field")
        qtbot.addWidget(field)
        image = DSImage.from_icon(DSIcon.WARNING)
        field.show()
        # When
        field.set_status(status, "Invalid phone", image)
        qtbot.wait(10)
        # Then
        label = message_of(field)
        assert label.image is image
        column = label.grab().toImage().copy(2, 0, 13, label.height())
        expected = status.color

        def is_status(color):
            return (
                abs(color.red() - expected.red())
                + abs(color.green() - expected.green())
                + abs(color.blue() - expected.blue())
                < 60
            )

        assert ink_bounds(column, is_status)

    @pytest.mark.parametrize(
        ("status", "message"),
        [(None, None), (DSStatusType.ERROR, None), (DSStatusType.ERROR, "Other")],
        ids=["status-cleared", "status-without-message", "message-without-image"],
    )
    def test_image_leaves_with_its_message(self, make, status, message):
        # Given
        field = make(identifier="field")
        field.set_help_text("Use 11 digits")
        field.set_status(DSStatusType.ERROR, "Invalid", DSImage.from_icon(DSIcon.INFO))
        # When
        field.set_status(status, message)
        # Then
        assert message_of(field).image is None

    def test_image_without_message_does_not_reach_the_help_text(self, make):
        # Given
        field = make(identifier="field")
        field.set_help_text("Use 11 digits")
        # When
        field.set_status(DSStatusType.ERROR, None, DSImage.from_icon(DSIcon.INFO))
        # Then
        assert message_of(field).image is None

    def test_image_survives_a_palette_change(self, make):
        # Given
        field = make(identifier="field")
        image = DSImage.from_icon(DSIcon.INFO, color=RED)
        field.set_status(DSStatusType.ERROR, "Invalid", image)
        # When
        field.set_palette(DSPalette())
        # Then
        assert message_of(field).image is image
        assert foreground(message_of(field)) == DSStatusType.ERROR.color
