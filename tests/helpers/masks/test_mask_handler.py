"""Scenarios of DSMaskHandler (helpers/masks/handler.py):

- Cpf typing formats and reports raw and complete
- Typing past maximum is locked
- Progressive typing moves cursor past separator
- Backspace at end
- Backspace right after separator removes previous digit
- Backspace in the middle
- Backspace after phone area code separator
- Delete over separator removes next digit
- Insert in the middle keeps logical cursor
- Phone switches from ten to eleven digits
- Phone eleven digits
- Letters are ignored
- Paste
- Pasted cnpj is complete
- Cpf cnpj grows from cpf to cnpj while typing
- Cpf cnpj locks at fourteen digits and shrinks back
- Cpf cnpj backspace from cnpj to cpf
- Brl typing builds value from the right
- Brl backspace down to empty
- Brl backspace with cursor at start still drops last digit
- Mask placeholder when user has none
- User placeholder wins and is kept after unmask
- Mask placeholder is removed on unmask
- Mask placeholder follows mask change
- Placeholder set after mask is kept on unmask
- Validator is saved and restored
- Without mask raw text and complete follow text
- Existing text is reformatted when mask attaches
- Text changed keeps firing
- Standalone handler formats and stops after detach
- Mask does not change mono font family
"""

from decimal import Decimal

import pytest
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QGuiApplication
from PyQt6.QtWidgets import QLineEdit

from mc_designsystem.components import (
    DSInputType,
    DSTextInput,
)
from mc_designsystem.helpers import DSInputMask as M
from mc_designsystem.helpers import DSMaskHandler
from tests.mocks import SignalRecorderMock


@pytest.fixture
def make(qtbot):
    def build(mask, **kwargs):
        field = DSTextInput("x", **kwargs)
        qtbot.addWidget(field)
        field.set_mask(mask)
        field.show()
        field.setFocus()
        return field

    return build


@pytest.fixture
def type_(qtbot):
    def type_digits(field, digits):
        for digit in digits:
            qtbot.keyClick(field._edit, Qt.Key(ord(digit)))

    return type_digits


@pytest.fixture
def key(qtbot):
    def press(field, which):
        qtbot.keyClick(field._edit, which)

    return press


def paste(field, text):
    QGuiApplication.clipboard().setText(text)
    field._edit.paste()


def cursor(field):
    return field._edit.cursorPosition()


class TestMaskHandler:
    def test_cpf_typing_formats_and_reports_raw_and_complete(self, make, type_):
        # Given
        field = make(M.CPF)
        # When
        type_(field, "12345678900")
        # Then
        assert field.text == "123.456.789-00"
        assert field.raw_text == "12345678900"
        assert field.is_complete

    @pytest.mark.parametrize("extra", ["99", "1"])
    def test_typing_past_maximum_is_locked(self, make, type_, extra):
        # Given
        field = make(M.CPF)
        type_(field, "12345678900")
        # When
        type_(field, extra)
        # Then
        assert field.text == "123.456.789-00"
        assert field.raw_text == "12345678900"
        assert cursor(field) == len(field.text)

    def test_progressive_typing_moves_cursor_past_separator(self, make, type_):
        # Given
        field = make(M.CPF)
        seen = []
        # When
        for digit in "1234":
            type_(field, digit)
            seen.append(field.text)
        # Then
        assert seen == ["1", "12", "123", "123.4"]
        assert cursor(field) == 5

    def test_backspace_at_end(self, make, type_, key):
        # Given
        field = make(M.CPF)
        type_(field, "1234")
        # When
        key(field, Qt.Key.Key_Backspace)
        # Then
        assert field.text == "123"
        assert cursor(field) == 3

    def test_backspace_right_after_separator_removes_previous_digit(
        self, make, type_, key
    ):
        # Given
        field = make(M.CPF)
        type_(field, "12345")
        field._edit.setCursorPosition(4)
        # When
        key(field, Qt.Key.Key_Backspace)
        # Then
        assert field.text == "124.5"
        assert cursor(field) == 2

    def test_backspace_in_the_middle(self, make, type_, key):
        # Given
        field = make(M.CPF)
        type_(field, "12345678900")
        field._edit.setCursorPosition(6)
        # When
        key(field, Qt.Key.Key_Backspace)
        # Then
        assert field.text == "123.467.890-0"
        assert cursor(field) == 5

    def test_backspace_after_phone_area_code_separator(self, make, type_, key):
        # Given
        field = make(M.PHONE)
        type_(field, "1133334444")
        field._edit.setCursorPosition(5)
        # When
        key(field, Qt.Key.Key_Backspace)
        # Then
        assert field.text == "(13) 3334-444"
        assert cursor(field) == 2

    def test_delete_over_separator_removes_next_digit(self, make, type_, key):
        # Given
        field = make(M.CPF)
        type_(field, "12345")
        field._edit.setCursorPosition(3)
        # When
        key(field, Qt.Key.Key_Delete)
        # Then
        assert field.text == "123.5"
        assert cursor(field) == 3

    def test_insert_in_the_middle_keeps_logical_cursor(self, make, type_):
        # Given
        field = make(M.CPF)
        type_(field, "123456")
        field._edit.setCursorPosition(2)
        # When
        type_(field, "9")
        # Then
        assert field.text == "129.345.6"
        assert cursor(field) == 3

    def test_phone_switches_from_ten_to_eleven_digits(self, make, type_):
        # Given
        field = make(M.PHONE)
        # When
        type_(field, "1133334444")
        # Then
        assert field.text == "(11) 3333-4444"
        assert field.is_complete
        # When
        type_(field, "5")
        # Then
        assert field.text == "(11) 33334-4445"

    def test_phone_eleven_digits(self, make, type_):
        # Given
        field = make(M.PHONE)
        # When
        type_(field, "11987654321")
        # Then
        assert field.text == "(11) 98765-4321"
        assert field.raw_text == "11987654321"

    def test_letters_are_ignored(self, make, type_, qtbot):
        # Given
        field = make(M.CEP)
        type_(field, "01a31")
        # When
        qtbot.keyClicks(field._edit, "bc")
        # Then
        assert field.text == "0131"

    @pytest.mark.parametrize(
        ("mask", "clipboard", "expected"),
        [
            (M.CNPJ, "12.345.678/0001-90", "12.345.678/0001-90"),
            (M.PHONE, "+55 (11) 98765-4321 ext", "(55) 11987-6543"),
            (M.CPF, "12345678900", "123.456.789-00"),
            (M.CPF, "123456789001234", "123.456.789-00"),
            (M.CNPJ, "1234567800019099", "12.345.678/0001-90"),
            (M.CPF_CNPJ, "12.345.678/0001-90999", "12.345.678/0001-90"),
            (M.CPF_CNPJ, "12345678900", "123.456.789-00"),
            (M.CPF_CNPJ, "1234567800019099", "12.345.678/0001-90"),
            (M.CURRENCY_BRL, "R$ 1.234,56", "R$ 1.234,56"),
        ],
        ids=[
            "cnpj-formatted",
            "phone-dirty",
            "cpf-plain",
            "cpf-too-long",
            "cnpj-too-long",
            "cpf-cnpj-too-long-formatted",
            "cpf-cnpj-as-cpf",
            "cpf-cnpj-too-long",
            "brl-formatted",
        ],
    )
    def test_paste(self, make, mask, clipboard, expected):
        # Given
        field = make(mask)
        # When
        paste(field, clipboard)
        # Then
        assert field.text == expected

    def test_pasted_cnpj_is_complete(self, make):
        # Given
        field = make(M.CNPJ)
        # When
        paste(field, "12.345.678/0001-90")
        # Then
        assert field.is_complete

    def test_cpf_cnpj_grows_from_cpf_to_cnpj_while_typing(self, make, type_):
        # Given
        field = make(M.CPF_CNPJ)
        # When
        type_(field, "12345678900")
        # Then
        assert field.text == "123.456.789-00"
        assert field.is_complete
        # When
        type_(field, "1")
        # Then
        assert field.text == "12.345.678/9001"
        assert not field.is_complete
        # When
        type_(field, "90")
        # Then
        assert field.text == "12.345.678/9001-90"
        assert field.raw_text == "12345678900190"
        assert field.is_complete

    def test_cpf_cnpj_locks_at_fourteen_digits_and_shrinks_back(self, make, type_, key):
        # Given
        field = make(M.CPF_CNPJ)
        # When
        type_(field, "12345678000190")
        # Then
        assert field.text == "12.345.678/0001-90"
        assert field.is_complete
        # When
        type_(field, "5")
        # Then
        assert field.text == "12.345.678/0001-90"
        assert field.raw_text == "12345678000190"
        # When
        key(field, Qt.Key.Key_Backspace)
        # Then
        assert field.text == "12.345.678/0001-9"
        assert not field.is_complete
        # When
        key(field, Qt.Key.Key_Backspace)
        key(field, Qt.Key.Key_Backspace)
        # Then
        assert field.text == "123.456.780-00"
        assert field.is_complete
        assert cursor(field) == len(field.text)
        # When
        key(field, Qt.Key.Key_Backspace)
        # Then
        assert field.text == "123.456.780-0"
        assert not field.is_complete

    def test_cpf_cnpj_backspace_from_cnpj_to_cpf(self, make, type_, key):
        # Given
        field = make(M.CPF_CNPJ)
        # When
        type_(field, "123456789001")
        # Then
        assert field.text == "12.345.678/9001"
        # When
        key(field, Qt.Key.Key_Backspace)
        # Then
        assert field.text == "123.456.789-00"
        assert field.is_complete
        assert cursor(field) == len(field.text)

    def test_brl_typing_builds_value_from_the_right(self, make, type_):
        # Given
        field = make(M.CURRENCY_BRL)
        seen = []
        # When
        for digit in "123456":
            type_(field, digit)
            seen.append(field.text)
        # Then
        assert seen == [
            "R$ 0,01",
            "R$ 0,12",
            "R$ 1,23",
            "R$ 12,34",
            "R$ 123,45",
            "R$ 1.234,56",
        ]
        assert cursor(field) == len(field.text)
        assert field.raw_text == "123456"
        assert field.mask_handler.value == Decimal("1234.56")
        assert field.is_complete

    def test_brl_backspace_down_to_empty(self, make, type_, key):
        # Given
        field = make(M.CURRENCY_BRL)
        # When
        type_(field, "123456")
        key(field, Qt.Key.Key_Backspace)
        # Then
        assert field.text == "R$ 123,45"
        # When
        for _ in range(5):
            key(field, Qt.Key.Key_Backspace)
        # Then
        assert field.text == ""
        assert field.mask_handler.value is None
        assert not field.is_complete

    def test_brl_backspace_with_cursor_at_start_still_drops_last_digit(
        self, make, type_, key
    ):
        # Given
        field = make(M.CURRENCY_BRL)
        type_(field, "123")
        field._edit.setCursorPosition(0)
        # When
        key(field, Qt.Key.Key_Backspace)
        # Then
        assert field.text == "R$ 1,23"

    def test_mask_placeholder_when_user_has_none(self, qtbot):
        # Given
        field = DSTextInput("a")
        qtbot.addWidget(field)
        # When
        field.set_mask(M.CPF)
        # Then
        assert field._edit.placeholderText() == "000.000.000-00"

    def test_user_placeholder_wins_and_is_kept_after_unmask(self, qtbot):
        # Given
        field = DSTextInput("a", "Digite")
        qtbot.addWidget(field)
        # When
        field.set_mask(M.CPF)
        # Then
        assert field._edit.placeholderText() == "Digite"
        # When
        field.set_mask(None)
        # Then
        assert field._edit.placeholderText() == "Digite"

    def test_mask_placeholder_is_removed_on_unmask(self, qtbot):
        # Given
        field = DSTextInput("a")
        qtbot.addWidget(field)
        field.set_mask(M.CPF)
        # When
        field.set_mask(None)
        # Then
        assert field._edit.placeholderText() == ""

    def test_mask_placeholder_follows_mask_change(self, qtbot):
        # Given
        field = DSTextInput("a")
        qtbot.addWidget(field)
        field.set_mask(M.CPF)
        # When
        field.set_mask(M.CEP)
        # Then
        assert field._edit.placeholderText() == "00000-000"

    def test_placeholder_set_after_mask_is_kept_on_unmask(self, qtbot):
        # Given
        field = DSTextInput("a")
        qtbot.addWidget(field)
        field.set_mask(M.CPF)
        field.set_placeholder("x")
        # When
        field.set_mask(None)
        # Then
        assert field._edit.placeholderText() == "x"

    def test_validator_is_saved_and_restored(self, qtbot, type_):
        # Given
        field = DSTextInput("n", input_type=DSInputType.INTEGER)
        qtbot.addWidget(field)
        # When / Then
        assert field._edit.validator() is not None
        # When
        field.set_mask(M.CPF)
        # Then
        assert field._edit.validator() is None
        assert field.mask == M.CPF
        # When
        field.set_mask(None)
        # Then
        assert field._edit.validator() is not None
        assert field.mask is None
        assert field.mask_handler is None
        # When
        field.show()
        field.setFocus()
        type_(field, "12")
        qtbot.keyClicks(field._edit, "a")
        # Then
        assert field.text == "12"

    def test_without_mask_raw_text_and_complete_follow_text(self, qtbot):
        # Given
        filled = DSTextInput("t", text="abc")
        empty = DSTextInput("t")
        qtbot.addWidget(filled)
        qtbot.addWidget(empty)
        # When / Then
        assert filled.raw_text == "abc"
        assert filled.is_complete
        assert not empty.is_complete

    def test_existing_text_is_reformatted_when_mask_attaches(self, qtbot):
        # Given
        field = DSTextInput("t", text="12345678900")
        qtbot.addWidget(field)
        # When
        field.set_mask(M.CPF)
        # Then
        assert field.text == "123.456.789-00"
        # When
        field.set_text("98765432100")
        # Then
        assert field.text == "987.654.321-00"

    def test_text_changed_keeps_firing(self, make, type_):
        # Given
        field = make(M.CEP)
        emitted = SignalRecorderMock(field.text_changed)
        # When
        type_(field, "01")
        # Then
        assert emitted[-1] == "01"

    def test_standalone_handler_formats_and_stops_after_detach(self, qtbot):
        # Given
        edit = QLineEdit()
        qtbot.addWidget(edit)
        handler = DSMaskHandler(M.CPF, edit)
        # When / Then
        assert handler.format("123") == "123"
        # When
        edit.show()
        qtbot.keyClicks(edit, "1234")
        # Then
        assert edit.text() == "123.4"
        # When
        handler.detach()
        qtbot.keyClicks(edit, "5")
        # Then
        assert edit.text() == "123.45"

    def test_mask_does_not_change_mono_font_family(self, qtbot):
        # Given
        masked = DSTextInput("m", mono=True)
        plain = DSTextInput("m", mono=True)
        qtbot.addWidget(masked)
        qtbot.addWidget(plain)
        # When
        masked.set_mask(M.CPF)
        # Then
        assert masked._edit.font().family() == plain._edit.font().family()
