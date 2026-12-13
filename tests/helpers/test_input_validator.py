"""Scenarios of DSInputValidator (helpers/validators.py):

- Patterns
- Integer validation
- Decimal validation
- Create returns regex validator with parent
- Input type validator
"""

import pytest
from PyQt6.QtCore import QObject
from PyQt6.QtGui import QRegularExpressionValidator, QValidator

from mc_designsystem.components import DSInputType
from mc_designsystem.helpers import DSInputValidator


def accepts(validator, text):
    return validator.validate(text, 0)[0] == QValidator.State.Acceptable


class TestInputValidator:
    def test_patterns(self):
        # When / Then
        assert DSInputValidator.INTEGER.pattern == r"^\d*$"
        assert DSInputValidator.DECIMAL.pattern == r"^\d*(,\d{0,2})?$"

    @pytest.mark.parametrize(
        ("text", "expected"),
        [("123", True), ("", True), ("a", False), ("1,5", False)],
    )
    def test_integer_validation(self, text, expected):
        # When / Then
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
    def test_decimal_validation(self, text, expected):
        # When / Then
        assert accepts(DSInputValidator.DECIMAL.create(), text) is expected

    def test_create_returns_regex_validator_with_parent(self):
        # Given
        parent = QObject()
        # When
        validator = DSInputValidator.INTEGER.create(parent)
        # Then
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
    def test_input_type_validator(self, input_type, expected):
        # When / Then
        assert input_type.validator is expected
