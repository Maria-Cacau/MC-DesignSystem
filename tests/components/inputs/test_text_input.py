"""Scenarios of DSTextInput (components/inputs/text_input.py):

- Text type accepts anything
- Integer type keeps only digits
- Decimal type
- Text changed emits on every keystroke
- Submitted emits text on enter
- Set text text and placeholder
- Disabled field ignores typing
- Mono uses the mono family
- Default font is body
- Alignment is applied to the editor
- Identifier names field label and error
- Typing into the named field changes the text
- Named error shows the status message
- Set identifier none clears the parts
"""

import pytest
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QLabel, QLineEdit

from mc_designsystem.components import DSInputType, DSTextInput
from mc_designsystem.tokens import TYPOGRAPHY, DSStatusType
from tests.mocks import SignalRecorderMock


@pytest.fixture
def make(qtbot):
    def build(*args, **kwargs):
        field = DSTextInput(*args, **kwargs)
        qtbot.addWidget(field)
        return field

    return build


@pytest.fixture
def typed(qtbot):
    def type_text(field, chars):
        field.set_text("")
        qtbot.keyClicks(field._edit, chars)
        return field.text

    return type_text


class TestTextInput:
    def test_text_type_accepts_anything(self, make, typed):
        # When / Then
        assert typed(make(), "ab1,.-") == "ab1,.-"

    def test_integer_type_keeps_only_digits(self, make, typed):
        # When / Then
        assert typed(make(input_type=DSInputType.INTEGER), "a1b2,3.") == "123"

    @pytest.mark.parametrize(
        ("chars", "expected"),
        [("12,345", "12,34"), ("1,2,x", "1,2"), ("1.5", "15")],
        ids=["two-decimals", "single-comma", "dot-rejected"],
    )
    def test_decimal_type(self, make, typed, chars, expected):
        # When / Then
        assert typed(make(input_type=DSInputType.DECIMAL), chars) == expected

    def test_text_changed_emits_on_every_keystroke(self, make, qtbot):
        # Given
        field = make()
        values = SignalRecorderMock(field.text_changed)
        # When
        qtbot.keyClicks(field._edit, "ab")
        # Then
        assert values == ["a", "ab"]

    def test_submitted_emits_text_on_enter(self, make, qtbot):
        # Given
        field = make()
        values = SignalRecorderMock(field.submitted)
        qtbot.keyClicks(field._edit, "ab")
        # When
        qtbot.keyClick(field._edit, Qt.Key.Key_Return)
        # Then
        assert values == ["ab"]

    def test_set_text_text_and_placeholder(self, make):
        # Given
        field = make()
        # When
        field.set_text("x")
        field.set_placeholder("hint")
        # Then
        assert field.text == "x"
        assert field._edit.placeholderText() == "hint"

    def test_disabled_field_ignores_typing(self, make, qtbot):
        # Given
        field = make(text="a")
        # When
        field.set_enabled(False)
        # When / Then
        with qtbot.assertNotEmitted(field.text_changed):
            qtbot.keyClicks(field._edit, "bc")
        # Then
        assert field.text == "a"

    def test_mono_uses_the_mono_family(self, make):
        # When
        field = make(mono=True)
        # Then
        assert field._edit.font().family() == TYPOGRAPHY.mono.family.value.name

    def test_default_font_is_body(self, make):
        # When / Then
        assert make()._edit.font().family() == TYPOGRAPHY.body.family.value.name

    def test_alignment_is_applied_to_the_editor(self, make):
        # When
        field = make(alignment=Qt.AlignmentFlag.AlignRight)
        # Then
        assert field._edit.alignment() & Qt.AlignmentFlag.AlignRight


class TestTextInputIdentifier:
    def test_identifier_names_field_label_and_error(self, add):
        # When
        field = add(DSTextInput("Name", identifier="customer"))
        # Then
        assert field.objectName() == "customer"
        assert field.findChild(QLineEdit, "customer.field") is not None
        assert field.findChild(QLabel, "customer.label").text() != ""
        assert field.findChild(QLabel, "customer.error") is not None

    def test_typing_into_the_named_field_changes_the_text(self, add, qtbot):
        # Given
        field = add(DSTextInput("Name", identifier="customer"))
        field.show()
        # When
        qtbot.keyClicks(field.findChild(QLineEdit, "customer.field"), "abc")
        # Then
        assert field.text == "abc"

    def test_named_error_shows_the_status_message(self, add):
        # Given
        field = add(DSTextInput("Name", identifier="customer"))
        field.show()
        # When
        field.set_status(DSStatusType.ERROR, "Required")
        # Then
        error = field.findChild(QLabel, "customer.error")
        assert error.text() == "Required"
        assert error.isVisible()

    def test_set_identifier_none_clears_the_parts(self, add):
        # Given
        field = add(DSTextInput("Name", identifier="customer"))
        # When
        field.set_identifier(None)
        # Then
        assert field.findChild(QLineEdit, "customer.field") is None
        assert field.findChild(QLabel, "customer.error") is None
