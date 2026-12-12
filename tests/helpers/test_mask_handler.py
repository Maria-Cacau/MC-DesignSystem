from decimal import Decimal

import pytest
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QGuiApplication
from PyQt6.QtWidgets import QLineEdit

from mc_designsystem.components import (
    DSAreaInput,
    DSDateInput,
    DSInputType,
    DSSelectInput,
    DSTextInput,
)
from mc_designsystem.helpers import DSInputMask as M
from mc_designsystem.helpers import DSMaskHandler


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


def test_cpf_typing_formats_and_reports_raw_and_complete(make, type_):
    field = make(M.CPF)
    type_(field, "12345678900")
    assert field.text == "123.456.789-00"
    assert field.raw_text == "12345678900"
    assert field.is_complete


@pytest.mark.parametrize("extra", ["99", "1"])
def test_typing_past_maximum_is_locked(make, type_, extra):
    field = make(M.CPF)
    type_(field, "12345678900")
    type_(field, extra)
    assert field.text == "123.456.789-00"
    assert field.raw_text == "12345678900"
    assert cursor(field) == len(field.text)


def test_progressive_typing_moves_cursor_past_separator(make, type_):
    field = make(M.CPF)
    seen = []
    for digit in "1234":
        type_(field, digit)
        seen.append(field.text)
    assert seen == ["1", "12", "123", "123.4"]
    assert cursor(field) == 5


def test_backspace_at_end(make, type_, key):
    field = make(M.CPF)
    type_(field, "1234")
    key(field, Qt.Key.Key_Backspace)
    assert field.text == "123"
    assert cursor(field) == 3


def test_backspace_right_after_separator_removes_previous_digit(make, type_, key):
    field = make(M.CPF)
    type_(field, "12345")
    field._edit.setCursorPosition(4)
    key(field, Qt.Key.Key_Backspace)
    assert field.text == "124.5"
    assert cursor(field) == 2


def test_backspace_in_the_middle(make, type_, key):
    field = make(M.CPF)
    type_(field, "12345678900")
    field._edit.setCursorPosition(6)
    key(field, Qt.Key.Key_Backspace)
    assert field.text == "123.467.890-0"
    assert cursor(field) == 5


def test_backspace_after_phone_area_code_separator(make, type_, key):
    field = make(M.PHONE)
    type_(field, "1133334444")
    field._edit.setCursorPosition(5)
    key(field, Qt.Key.Key_Backspace)
    assert field.text == "(13) 3334-444"
    assert cursor(field) == 2


def test_delete_over_separator_removes_next_digit(make, type_, key):
    field = make(M.CPF)
    type_(field, "12345")
    field._edit.setCursorPosition(3)
    key(field, Qt.Key.Key_Delete)
    assert field.text == "123.5"
    assert cursor(field) == 3


def test_insert_in_the_middle_keeps_logical_cursor(make, type_):
    field = make(M.CPF)
    type_(field, "123456")
    field._edit.setCursorPosition(2)
    type_(field, "9")
    assert field.text == "129.345.6"
    assert cursor(field) == 3


def test_phone_switches_from_ten_to_eleven_digits(make, type_):
    field = make(M.PHONE)
    type_(field, "1133334444")
    assert field.text == "(11) 3333-4444"
    assert field.is_complete
    type_(field, "5")
    assert field.text == "(11) 33334-4445"


def test_phone_eleven_digits(make, type_):
    field = make(M.PHONE)
    type_(field, "11987654321")
    assert field.text == "(11) 98765-4321"
    assert field.raw_text == "11987654321"


def test_letters_are_ignored(make, type_, qtbot):
    field = make(M.CEP)
    type_(field, "01a31")
    qtbot.keyClicks(field._edit, "bc")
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
def test_paste(make, mask, clipboard, expected):
    field = make(mask)
    paste(field, clipboard)
    assert field.text == expected


def test_pasted_cnpj_is_complete(make):
    field = make(M.CNPJ)
    paste(field, "12.345.678/0001-90")
    assert field.is_complete


def test_cpf_cnpj_grows_from_cpf_to_cnpj_while_typing(make, type_):
    field = make(M.CPF_CNPJ)
    type_(field, "12345678900")
    assert field.text == "123.456.789-00"
    assert field.is_complete
    type_(field, "1")
    assert field.text == "12.345.678/9001"
    assert not field.is_complete
    type_(field, "90")
    assert field.text == "12.345.678/9001-90"
    assert field.raw_text == "12345678900190"
    assert field.is_complete


def test_cpf_cnpj_locks_at_fourteen_digits_and_shrinks_back(make, type_, key):
    field = make(M.CPF_CNPJ)
    type_(field, "12345678000190")
    assert field.text == "12.345.678/0001-90"
    assert field.is_complete
    type_(field, "5")
    assert field.text == "12.345.678/0001-90"
    assert field.raw_text == "12345678000190"
    key(field, Qt.Key.Key_Backspace)
    assert field.text == "12.345.678/0001-9"
    assert not field.is_complete
    key(field, Qt.Key.Key_Backspace)
    key(field, Qt.Key.Key_Backspace)
    assert field.text == "123.456.780-00"
    assert field.is_complete
    assert cursor(field) == len(field.text)
    key(field, Qt.Key.Key_Backspace)
    assert field.text == "123.456.780-0"
    assert not field.is_complete


def test_cpf_cnpj_backspace_from_cnpj_to_cpf(make, type_, key):
    field = make(M.CPF_CNPJ)
    type_(field, "123456789001")
    assert field.text == "12.345.678/9001"
    key(field, Qt.Key.Key_Backspace)
    assert field.text == "123.456.789-00"
    assert field.is_complete
    assert cursor(field) == len(field.text)


def test_brl_typing_builds_value_from_the_right(make, type_):
    field = make(M.CURRENCY_BRL)
    seen = []
    for digit in "123456":
        type_(field, digit)
        seen.append(field.text)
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


def test_brl_backspace_down_to_empty(make, type_, key):
    field = make(M.CURRENCY_BRL)
    type_(field, "123456")
    key(field, Qt.Key.Key_Backspace)
    assert field.text == "R$ 123,45"
    for _ in range(5):
        key(field, Qt.Key.Key_Backspace)
    assert field.text == ""
    assert field.mask_handler.value is None
    assert not field.is_complete


def test_brl_backspace_with_cursor_at_start_still_drops_last_digit(make, type_, key):
    field = make(M.CURRENCY_BRL)
    type_(field, "123")
    field._edit.setCursorPosition(0)
    key(field, Qt.Key.Key_Backspace)
    assert field.text == "R$ 1,23"


def test_mask_placeholder_when_user_has_none(qtbot):
    field = DSTextInput("a")
    qtbot.addWidget(field)
    field.set_mask(M.CPF)
    assert field._edit.placeholderText() == "000.000.000-00"


def test_user_placeholder_wins_and_is_kept_after_unmask(qtbot):
    field = DSTextInput("a", "Digite")
    qtbot.addWidget(field)
    field.set_mask(M.CPF)
    assert field._edit.placeholderText() == "Digite"
    field.set_mask(None)
    assert field._edit.placeholderText() == "Digite"


def test_mask_placeholder_is_removed_on_unmask(qtbot):
    field = DSTextInput("a")
    qtbot.addWidget(field)
    field.set_mask(M.CPF)
    field.set_mask(None)
    assert field._edit.placeholderText() == ""


def test_mask_placeholder_follows_mask_change(qtbot):
    field = DSTextInput("a")
    qtbot.addWidget(field)
    field.set_mask(M.CPF)
    field.set_mask(M.CEP)
    assert field._edit.placeholderText() == "00000-000"


def test_placeholder_set_after_mask_is_kept_on_unmask(qtbot):
    field = DSTextInput("a")
    qtbot.addWidget(field)
    field.set_mask(M.CPF)
    field.set_placeholder("x")
    field.set_mask(None)
    assert field._edit.placeholderText() == "x"


def test_validator_is_saved_and_restored(qtbot, type_):
    field = DSTextInput("n", input_type=DSInputType.INTEGER)
    qtbot.addWidget(field)
    assert field._edit.validator() is not None
    field.set_mask(M.CPF)
    assert field._edit.validator() is None
    assert field.mask == M.CPF
    field.set_mask(None)
    assert field._edit.validator() is not None
    assert field.mask is None
    assert field.mask_handler is None
    field.show()
    field.setFocus()
    type_(field, "12")
    qtbot.keyClicks(field._edit, "a")
    assert field.text == "12"


def test_without_mask_raw_text_and_complete_follow_text(qtbot):
    filled = DSTextInput("t", text="abc")
    empty = DSTextInput("t")
    qtbot.addWidget(filled)
    qtbot.addWidget(empty)
    assert filled.raw_text == "abc"
    assert filled.is_complete
    assert not empty.is_complete


def test_existing_text_is_reformatted_when_mask_attaches(qtbot):
    field = DSTextInput("t", text="12345678900")
    qtbot.addWidget(field)
    field.set_mask(M.CPF)
    assert field.text == "123.456.789-00"
    field.set_text("98765432100")
    assert field.text == "987.654.321-00"


def test_text_changed_keeps_firing(make, type_):
    field = make(M.CEP)
    emitted = []
    field.text_changed.connect(emitted.append)
    type_(field, "01")
    assert emitted[-1] == "01"


def test_standalone_handler_formats_and_stops_after_detach(qtbot):
    edit = QLineEdit()
    qtbot.addWidget(edit)
    handler = DSMaskHandler(M.CPF, edit)
    assert handler.format("123") == "123"
    edit.show()
    qtbot.keyClicks(edit, "1234")
    assert edit.text() == "123.4"
    handler.detach()
    qtbot.keyClicks(edit, "5")
    assert edit.text() == "123.45"


def test_mask_does_not_change_mono_font_family(qtbot):
    masked = DSTextInput("m", mono=True)
    plain = DSTextInput("m", mono=True)
    qtbot.addWidget(masked)
    qtbot.addWidget(plain)
    masked.set_mask(M.CPF)
    assert masked._edit.font().family() == plain._edit.font().family()


@pytest.mark.parametrize(
    "build",
    [
        lambda: DSDateInput("d"),
        lambda: DSAreaInput("a"),
        lambda: DSSelectInput(label="s"),
    ],
    ids=["date", "area", "select"],
)
def test_only_text_input_is_maskable(qtbot, build):
    widget = build()
    qtbot.addWidget(widget)
    assert not hasattr(widget, "set_mask")
    assert not hasattr(widget, "mask_handler")
