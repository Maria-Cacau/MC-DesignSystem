"""Scenarios of read only in DSTextInput and DSAreaInput; the mixin itself is in tests/helpers/read_only:

- Field starts editable
- Read only reads back and reverts
- Person cannot type, delete or paste, and nothing is emitted
- Person can select with the keyboard (all or a part) or the mouse, and copy
- Program still sets the value and it is emitted
- Turning it off lets the person edit again
- Frame uses the subtle surface and does not highlight focus, and gets both back
- Status border stays on a read only field
- Text keeps the normal color, and the disabled one when disabled
- Read only and disabled are independent: undoing one keeps the other

Left out: the blocking of context menu, undo and drag, done by Qt, and the pixels of the radius
(snapshots).
"""

from dataclasses import replace

import pytest
from PyQt6.QtCore import QPoint, Qt
from PyQt6.QtGui import QColor
from PyQt6.QtWidgets import QApplication

from mc_designsystem.components import DSAreaInput, DSTextInput
from mc_designsystem.tokens import DSPalette, DSStatusType
from tests.mocks import SignalRecorderMock

VALUE = "Maria 1.250"
SURFACE = QColor("#00ff00")
SUBTLE = QColor("#0000ff")
BORDER = QColor("#000000")
BORDER_FOCUS = QColor("#ff0000")
RING = QColor("#ff00ff")
TEXT = QColor("#ff8800")
TEXT_DISABLED = QColor("#00ffff")
PALETTE = replace(
    DSPalette(),
    surface=SURFACE,
    surface_subtle=SUBTLE,
    border=BORDER,
    border_focus=BORDER_FOCUS,
    accent=RING,
    text=TEXT,
    text_disabled=TEXT_DISABLED,
)
CTRL = Qt.KeyboardModifier.ControlModifier


@pytest.fixture(params=[DSTextInput, DSAreaInput], ids=["text", "area"])
def field(request, qtbot):
    widget = request.param(text=VALUE, palette=PALETTE)
    qtbot.addWidget(widget)
    widget.resize(300, widget.sizeHint().height())
    widget.show()
    return widget


@pytest.fixture
def clipboard(qapp):
    board = QApplication.clipboard()
    board.clear()
    yield board
    board.clear()


def focus(qtbot, widget):
    widget.activateWindow()
    widget.setFocus()
    qtbot.waitUntil(widget.focusProxy().hasFocus)


def pixel(widget, x):
    return widget.grab().toImage().pixelColor(x, widget.field_top + 15)


def closest(color, *candidates):
    def distance(other):
        return (
            abs(color.red() - other.red())
            + abs(color.green() - other.green())
            + abs(color.blue() - other.blue())
        )

    return min(candidates, key=distance).name()


def fill(widget):
    return closest(pixel(widget, 6), SURFACE, SUBTLE)


def border(widget, *others):
    return closest(pixel(widget, 2), BORDER, BORDER_FOCUS, *others)


def has_ring(widget):
    color = pixel(widget, 1)
    return min(color.red(), color.blue()) - color.green() > 20


def has_text_in(widget, color):
    image = widget.grab().toImage()
    return any(
        closest(image.pixelColor(x, y), color, SURFACE, SUBTLE, BORDER) == color.name()
        for x in range(12, 150)
        for y in range(6, image.height() - 6)
    )


class TestReadOnly:
    def test_field_starts_editable(self, field):
        # When / Then
        assert not field.read_only

    def test_read_only_reads_back_and_reverts(self, field):
        # When
        field.set_read_only(True)
        # Then
        assert field.read_only
        # When
        field.set_read_only(False)
        # Then
        assert not field.read_only

    def test_person_cannot_edit(self, field, qtbot, clipboard):
        # Given
        clipboard.setText("pasted")
        field.set_read_only(True)
        focus(qtbot, field)
        editor = field.focusProxy()
        changes = SignalRecorderMock(field.text_changed)
        # When
        qtbot.keyClicks(editor, "xyz")
        qtbot.keyClick(editor, Qt.Key.Key_Backspace)
        qtbot.keyClick(editor, Qt.Key.Key_Delete)
        qtbot.keyClick(editor, Qt.Key.Key_V, CTRL)
        qtbot.keyClick(editor, Qt.Key.Key_X, CTRL)
        # Then
        assert field.text == VALUE
        assert changes == []

    def test_person_can_select_all_and_copy(self, field, qtbot, clipboard):
        # Given
        field.set_read_only(True)
        focus(qtbot, field)
        # When
        qtbot.keyClick(field.focusProxy(), Qt.Key.Key_A, CTRL)
        qtbot.keyClick(field.focusProxy(), Qt.Key.Key_C, CTRL)
        # Then
        assert clipboard.text() == VALUE

    def test_person_can_select_with_the_mouse_and_copy(self, field, qtbot, clipboard):
        # Given
        field.set_read_only(True)
        focus(qtbot, field)
        editor = field.focusProxy()
        target = getattr(editor, "viewport", lambda: editor)()
        position = QPoint(8, editor.cursorRect().center().y())
        # When
        qtbot.mouseDClick(target, Qt.MouseButton.LeftButton, pos=position)
        qtbot.keyClick(editor, Qt.Key.Key_C, CTRL)
        # Then
        assert clipboard.text() == "Maria"

    def test_program_still_sets_the_value(self, field):
        # Given
        field.set_read_only(True)
        changes = SignalRecorderMock(field.text_changed)
        # When
        field.set_text("Cacau 3.400")
        # Then
        assert field.text == "Cacau 3.400"
        assert changes == ["Cacau 3.400"]

    def test_turning_it_off_lets_the_person_edit_again(self, field, qtbot):
        # Given
        field.set_read_only(True)
        field.set_text("")
        # When
        field.set_read_only(False)
        focus(qtbot, field)
        qtbot.keyClicks(field.focusProxy(), "xyz")
        # Then
        assert field.text == "xyz"

    def test_frame_uses_the_subtle_surface_and_reverts(self, field):
        # Given
        assert fill(field) == SURFACE.name()
        # When
        field.set_read_only(True)
        # Then
        assert fill(field) == SUBTLE.name()
        # When
        field.set_read_only(False)
        # Then
        assert fill(field) == SURFACE.name()

    def test_keyboard_selects_part_of_the_text(self, field, qtbot):
        # Given
        field.set_read_only(True)
        focus(qtbot, field)
        editor = field.focusProxy()
        qtbot.keyClick(editor, Qt.Key.Key_Home)
        # When
        qtbot.keyClick(editor, Qt.Key.Key_Right, Qt.KeyboardModifier.ShiftModifier)
        # Then
        selected = (
            editor.selectedText()
            if isinstance(field, DSTextInput)
            else editor.textCursor().selectedText()
        )
        assert selected == VALUE[0]

    def test_focus_is_not_highlighted_while_read_only(self, field, qtbot):
        # Given
        focus(qtbot, field)
        assert border(field) == BORDER_FOCUS.name()
        assert has_ring(field)
        # When
        field.set_read_only(True)
        # Then
        assert border(field) == BORDER.name()
        assert not has_ring(field)
        # When
        field.set_read_only(False)
        # Then
        assert border(field) == BORDER_FOCUS.name()
        assert has_ring(field)

    def test_status_border_stays_on_a_read_only_field(self, field):
        # Given
        status = DSStatusType.ERROR.color
        field.set_status(DSStatusType.ERROR)
        # When
        field.set_read_only(True)
        # Then
        assert border(field, status) == status.name()
        assert fill(field) == SUBTLE.name()

    def test_text_keeps_the_normal_color(self, field):
        # When
        field.set_read_only(True)
        # Then
        assert has_text_in(field, TEXT)
        assert not has_text_in(field, TEXT_DISABLED)

    def test_disabled_read_only_field_uses_the_disabled_color(self, field):
        # Given
        field.set_read_only(True)
        # When
        field.set_enabled(False)
        # Then
        assert has_text_in(field, TEXT_DISABLED)

    def test_enabling_again_keeps_it_read_only(self, field, qtbot):
        # Given
        field.set_read_only(True)
        field.set_enabled(False)
        # When
        field.set_enabled(True)
        focus(qtbot, field)
        qtbot.keyClicks(field.focusProxy(), "xyz")
        # Then
        assert field.read_only
        assert field.text == VALUE
        assert fill(field) == SUBTLE.name()

    def test_leaving_read_only_keeps_a_disabled_field_disabled(self, field, qtbot):
        # Given
        field.set_read_only(True)
        field.set_enabled(False)
        # When
        field.set_read_only(False)
        qtbot.keyClicks(field.focusProxy(), "xyz")
        # Then
        assert not field.focusProxy().isEnabled()
        assert field.text == VALUE
        assert fill(field) == SUBTLE.name()
