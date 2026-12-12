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
"""

import pytest
from PyQt6.QtCore import Qt

from mc_designsystem.components import DSInputType, DSTextInput
from mc_designsystem.tokens import TYPOGRAPHY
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
        # When
        qtbot.keyClicks(field._edit, "ab")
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
