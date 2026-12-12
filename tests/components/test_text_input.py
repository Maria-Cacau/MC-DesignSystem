import pytest
from PyQt6.QtCore import Qt

from mc_designsystem.components import DSInputType, DSTextInput
from mc_designsystem.tokens import TYPOGRAPHY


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


def test_text_type_accepts_anything(make, typed):
    assert typed(make(), "ab1,.-") == "ab1,.-"


def test_integer_type_keeps_only_digits(make, typed):
    assert typed(make(input_type=DSInputType.INTEGER), "a1b2,3.") == "123"


@pytest.mark.parametrize(
    ("chars", "expected"),
    [("12,345", "12,34"), ("1,2,x", "1,2"), ("1.5", "15")],
    ids=["two-decimals", "single-comma", "dot-rejected"],
)
def test_decimal_type(make, typed, chars, expected):
    assert typed(make(input_type=DSInputType.DECIMAL), chars) == expected


def test_text_changed_emits_on_every_keystroke(make, qtbot):
    field = make()
    values = []
    field.text_changed.connect(values.append)
    qtbot.keyClicks(field._edit, "ab")
    assert values == ["a", "ab"]


def test_submitted_emits_text_on_enter(make, qtbot):
    field = make()
    values = []
    field.submitted.connect(values.append)
    qtbot.keyClicks(field._edit, "ab")
    qtbot.keyClick(field._edit, Qt.Key.Key_Return)
    assert values == ["ab"]


def test_set_text_text_and_placeholder(make):
    field = make()
    field.set_text("x")
    field.set_placeholder("hint")
    assert field.text == "x"
    assert field._edit.placeholderText() == "hint"


def test_disabled_field_ignores_typing(make, qtbot):
    field = make(text="a")
    field.set_enabled(False)
    with qtbot.assertNotEmitted(field.text_changed):
        qtbot.keyClicks(field._edit, "bc")
    assert field.text == "a"


def test_mono_uses_the_mono_family(make):
    field = make(mono=True)
    assert field._edit.font().family() == TYPOGRAPHY.mono.family.value.name


def test_default_font_is_body(make):
    assert make()._edit.font().family() == TYPOGRAPHY.body.family.value.name


def test_alignment_is_applied_to_the_editor(make):
    field = make(alignment=Qt.AlignmentFlag.AlignRight)
    assert field._edit.alignment() & Qt.AlignmentFlag.AlignRight
