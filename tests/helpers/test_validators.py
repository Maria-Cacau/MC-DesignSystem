import pytest
from PyQt6.QtCore import QObject
from PyQt6.QtGui import QRegularExpressionValidator, QValidator

from mc_designsystem.components import DSInputType
from mc_designsystem.helpers import DSInputValidator


def accepts(validator, text):
    return validator.validate(text, 0)[0] == QValidator.State.Acceptable


def test_patterns():
    assert DSInputValidator.INTEGER.pattern == r"^\d*$"
    assert DSInputValidator.DECIMAL.pattern == r"^\d*(,\d{0,2})?$"


@pytest.mark.parametrize(
    ("text", "expected"),
    [("123", True), ("", True), ("a", False), ("1,5", False)],
)
def test_integer_validation(text, expected):
    assert accepts(DSInputValidator.INTEGER.create(), text) is expected


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("12,5", True),
        ("12,55", True),
        ("12,555", False),
        ("a", False),
        ("12.5", False),
    ],
)
def test_decimal_validation(text, expected):
    assert accepts(DSInputValidator.DECIMAL.create(), text) is expected


def test_create_returns_regex_validator_with_parent():
    parent = QObject()
    validator = DSInputValidator.INTEGER.create(parent)
    assert isinstance(validator, QRegularExpressionValidator)
    assert validator.parent() is parent


@pytest.mark.parametrize(
    ("input_type", "expected"),
    [
        (DSInputType.TEXT, None),
        (DSInputType.INTEGER, DSInputValidator.INTEGER),
        (DSInputType.DECIMAL, DSInputValidator.DECIMAL),
    ],
    ids=lambda v: getattr(v, "name", None),
)
def test_input_type_validator(input_type, expected):
    assert input_type.validator is expected
