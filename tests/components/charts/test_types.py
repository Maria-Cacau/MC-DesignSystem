"""Scenarios of DSBarChartItem and DSBarChartStyle (components/charts/types.py):

TestDSBarChartItem
- Explicit text wins over the value
- Integer value shows no decimals
- Float value trims trailing zeros
- Float value keeps two decimals at most

TestDSBarChartStyle
- Each style exposes its bar height and radius
- Rounded radius is a pill
- Square radius keeps its own token
"""

import pytest

from mc_designsystem.components import DSBarChartItem, DSBarChartStyle
from mc_designsystem.tokens import LAYOUT


class TestDSBarChartItem:
    def test_explicit_text_wins_over_the_value(self):
        # Given
        item = DSBarChartItem("Motoboy", 3, text="3 pedidos")
        # When
        text = item.display_text
        # Then
        assert text == "3 pedidos"

    @pytest.mark.parametrize(
        ("value", "expected"), [(3, "3"), (3.0, "3"), (0, "0"), (120.0, "120")]
    )
    def test_integer_value_shows_no_decimals(self, value, expected):
        # Given
        item = DSBarChartItem("Motoboy", value)
        # When
        text = item.display_text
        # Then
        assert text == expected

    @pytest.mark.parametrize(("value", "expected"), [(2.5, "2.5"), (0.1, "0.1")])
    def test_float_value_trims_trailing_zeros(self, value, expected):
        # Given
        item = DSBarChartItem("Motoboy", value)
        # When
        text = item.display_text
        # Then
        assert text == expected

    def test_float_value_keeps_two_decimals_at_most(self):
        # Given
        item = DSBarChartItem("Motoboy", 2.256)
        # When
        text = item.display_text
        # Then
        assert text == "2.26"


class TestDSBarChartStyle:
    @pytest.mark.parametrize(
        ("style", "bar_height"),
        [(DSBarChartStyle.ROUNDED, 7), (DSBarChartStyle.SQUARE, 14)],
    )
    def test_each_style_exposes_its_bar_height_and_radius(self, style, bar_height):
        # Given / When
        height, radius = style.bar_height, style.radius
        # Then
        assert height == bar_height
        assert 0 < radius <= height / 2

    def test_rounded_radius_is_a_pill(self):
        # Given
        style = DSBarChartStyle.ROUNDED
        # When
        radius = style.radius
        # Then
        assert radius == style.bar_height / 2

    def test_square_radius_keeps_its_own_token(self):
        # Given
        style = DSBarChartStyle.SQUARE
        # When
        radius = style.radius
        # Then
        assert radius == LAYOUT.radius4
