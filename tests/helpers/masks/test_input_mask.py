"""Scenarios of DSInputMask and only_digits (helpers/masks/types.py):

TestOnlyDigits:
- Only digits ignores non ascii digits

TestInputMask:
- Cpf format
- Cnpj format
- Cep format
- Phone format
- Brl format
- Brl keeps only the first twelve digits
- To decimal
- Placeholder
- Phone is complete
- Cpf is complete
- Brl is complete
- Cpf cnpj formats by member
- Cpf cnpj is complete
- Composed mask properties
- Pattern for picks pattern by digit count
"""

from decimal import Decimal

import pytest

from mc_designsystem.helpers import DSInputMask as M
from mc_designsystem.helpers.masks.types import only_digits


class TestOnlyDigits:
    def test_only_digits_ignores_non_ascii_digits(self):
        # When / Then
        assert only_digits("١٢3a") == "3"  # noqa: RUF001  # dígitos árabes de propósito


class TestInputMask:
    @pytest.mark.parametrize(
        ("text", "expected"),
        [
            ("", ""),
            ("1", "1"),
            ("123", "123"),
            ("1234", "123.4"),
            ("123456", "123.456"),
            ("1234567", "123.456.7"),
            ("12345678900", "123.456.789-00"),
            ("123.456.789-0099999", "123.456.789-00"),
        ],
    )
    def test_cpf_format(self, text, expected):
        # When / Then
        assert M.CPF.format(text) == expected

    @pytest.mark.parametrize(
        ("text", "expected"),
        [
            ("12", "12"),
            ("123", "12.3"),
            ("12345678", "12.345.678"),
            ("123456780", "12.345.678/0"),
            ("12345678000190", "12.345.678/0001-90"),
        ],
    )
    def test_cnpj_format(self, text, expected):
        # When / Then
        assert M.CNPJ.format(text) == expected

    @pytest.mark.parametrize(
        ("text", "expected"),
        [("01310", "01310"), ("013101", "01310-1"), ("01310100", "01310-100")],
    )
    def test_cep_format(self, text, expected):
        # When / Then
        assert M.CEP.format(text) == expected

    @pytest.mark.parametrize(
        ("text", "expected"),
        [
            ("1", "(1"),
            ("11", "(11"),
            ("113", "(11) 3"),
            ("1133334", "(11) 3333-4"),
            ("1133334444", "(11) 3333-4444"),
            ("11933334", "(11) 9333-34"),
            ("11987654321", "(11) 98765-4321"),
            ("119876543219999", "(11) 98765-4321"),
        ],
    )
    def test_phone_format(self, text, expected):
        # When / Then
        assert M.PHONE.format(text) == expected

    @pytest.mark.parametrize(
        ("text", "expected"),
        [
            ("", ""),
            ("0", ""),
            ("1", "R$ 0,01"),
            ("12", "R$ 0,12"),
            ("123", "R$ 1,23"),
            ("123456", "R$ 1.234,56"),
            ("12345678", "R$ 123.456,78"),
            ("123456789", "R$ 1.234.567,89"),
            ("R$ 1.234,56", "R$ 1.234,56"),
        ],
    )
    def test_brl_format(self, text, expected):
        # When / Then
        assert M.CURRENCY_BRL.format(text) == expected

    def test_brl_keeps_only_the_first_twelve_digits(self):
        # When / Then
        assert M.CURRENCY_BRL.format("1234567890123") == "R$ 1.234.567.890,12"

    @pytest.mark.parametrize(
        ("mask", "text", "expected"),
        [
            (M.CURRENCY_BRL, "R$ 1.234,56", Decimal("1234.56")),
            (M.CURRENCY_BRL, "", None),
            (M.CPF, "123", None),
        ],
        ids=["brl-value", "brl-empty", "not-currency"],
    )
    def test_to_decimal(self, mask, text, expected):
        # When / Then
        assert mask.to_decimal(text) == expected

    @pytest.mark.parametrize(
        ("mask", "expected"),
        [
            (M.CPF, "000.000.000-00"),
            (M.PHONE, "(00) 00000-0000"),
            (M.CURRENCY_BRL, "R$ 0,00"),
            (M.CPF_CNPJ, "000.000.000-00"),
        ],
        ids=lambda v: v.name if isinstance(v, M) else None,
    )
    def test_placeholder(self, mask, expected):
        # When / Then
        assert mask.placeholder == expected

    @pytest.mark.parametrize(
        ("text", "expected"),
        [
            ("1133334444", True),
            ("11987654321", True),
            ("113333444", False),
            ("119876543", False),
        ],
    )
    def test_phone_is_complete(self, text, expected):
        # When / Then
        assert M.PHONE.is_complete(text) is expected

    @pytest.mark.parametrize(
        ("text", "expected"), [("1234", False), ("12345678900", True)]
    )
    def test_cpf_is_complete(self, text, expected):
        # When / Then
        assert M.CPF.is_complete(text) is expected

    @pytest.mark.parametrize(
        ("text", "expected"), [("1", True), ("", False), ("0", False)]
    )
    def test_brl_is_complete(self, text, expected):
        # When / Then
        assert M.CURRENCY_BRL.is_complete(text) is expected

    @pytest.mark.parametrize(
        ("text", "expected"),
        [
            ("1", "1"),
            ("1234", "123.4"),
            ("12345678900", "123.456.789-00"),
            ("123456789001", "12.345.678/9001"),
            ("12345678000190", "12.345.678/0001-90"),
            ("123456780001909999", "12.345.678/0001-90"),
        ],
    )
    def test_cpf_cnpj_formats_by_member(self, text, expected):
        # When / Then
        assert M.CPF_CNPJ.format(text) == expected

    @pytest.mark.parametrize(
        ("text", "expected"),
        [
            ("12345678900", True),
            ("12345678000190", True),
            ("123456789001", False),
            ("1234567890", False),
            ("1234567800019", False),
        ],
    )
    def test_cpf_cnpj_is_complete(self, text, expected):
        # When / Then
        assert M.CPF_CNPJ.is_complete(text) is expected

    def test_composed_mask_properties(self):
        # When / Then
        assert M.CPF_CNPJ.is_composed
        assert M.CPF_CNPJ.members == (M.CPF, M.CNPJ)
        assert M.CPF_CNPJ.max_digits == 14
        assert not M.CPF_CNPJ.is_currency

    @pytest.mark.parametrize(
        ("digit_count", "expected_index"),
        [(10, 0), (11, 1), (15, 1)],
        ids=["ten-digits", "eleven-digits", "beyond-capacity"],
    )
    def test_pattern_for_picks_pattern_by_digit_count(
        self, digit_count, expected_index
    ):
        # Given
        spec = M.PHONE.spec
        # When / Then
        assert spec.pattern_for(digit_count) == spec.patterns[expected_index]
