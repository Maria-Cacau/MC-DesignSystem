"""Scenarios of DSBarChart (components/charts/bar_chart.py):

TestDSBarChart
- Default color is the palette fill
- Explicit color wins over the palette
- Set items replaces the items and grows the size hint
- Set items keeps the same widget and repaints
- Maximum defaults to none and has a setter
- Value column grows to the widest display text
- Value column keeps the fixed width when the text fits
- Size hint widens with the value column
- Empty list has zero height and paints nothing
- Row rect stacks the rows with the gap of the style
- Row rect out of range raises
- Label and value styles override the defaults
- Larger label font makes the rows taller
- Style setter changes the geometry

TestDSBarChartPainting
- Highlight max dims the smaller bars
- Without highlight max every bar has the full color
- Fill width is proportional to the value
- Long label is elided inside the label column
- Maximum scales the bars against itself
- Maximum clamps bars above it
- Without maximum the largest item scales the bars
- Highlight max compares with the largest item, not the maximum
- Long value text is fully painted

TestDSBarChartIdentifier
- Identifier names the root
- Set identifier none clears the name

TestDSBarChartHeight:
- Height mode defaults to fit and accepts fixed
- Height mode fill is rejected and keeps current mode
- Fit height grows with rows
- Fixed height locks the widget and scrolls the rows
- Row rect follows the scroll in fixed mode
"""

from itertools import pairwise

import pytest
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QColor, QFontMetrics
from PyQt6.QtWidgets import QWidget

from mc_designsystem.components import (
    DSBarChart,
    DSBarChartItem,
    DSBarChartStyle,
    DSSizeMode,
)
from mc_designsystem.tokens import DSLabelStyle, DSPalette
from tests.support.charts import background, close, colored_run, render

RED = QColor(255, 0, 0)
ITEMS = [DSBarChartItem("Motoboy", 4), DSBarChartItem("SEDEX PLP", 2)]


@pytest.fixture
def make(qtbot):
    def build(items=ITEMS, **kwargs):
        chart = DSBarChart(items, **kwargs)
        qtbot.addWidget(chart)
        return chart

    return build


def track_bounds(chart: DSBarChart) -> tuple[int, int]:
    geometry = chart.style.value
    left = geometry.label_width + geometry.column_gap
    right = chart.width() - chart.value_column_width() - geometry.column_gap
    return left, right


class TestDSBarChart:
    def test_default_color_is_the_palette_fill(self, make):
        # Given
        palette = DSPalette(fill=QColor("#abcdef"))
        chart = make(palette=palette)
        # When / Then
        assert chart.color == palette.fill

    def test_explicit_color_wins_over_the_palette(self, make):
        # Given
        chart = make(color=RED, palette=DSPalette(fill=QColor("#abcdef")))
        # When / Then
        assert chart.color == RED
        # When
        chart.color = None
        # Then
        assert chart.color == QColor("#abcdef")

    def test_set_items_replaces_the_items_and_grows_the_size_hint(self, make):
        # Given
        chart = make([DSBarChartItem("A", 1)])
        before = chart.sizeHint().height()
        # When
        chart.set_items([*ITEMS, DSBarChartItem("C", 1)])
        # Then
        assert [item.label for item in chart.items] == ["Motoboy", "SEDEX PLP", "C"]
        assert chart.sizeHint().height() > before

    def test_empty_list_has_zero_height_and_paints_nothing(self, make):
        # Given
        chart = make([])
        # When
        image = render(chart)
        # Then
        assert chart.sizeHint().height() == 0
        assert all(
            image.pixelColor(x, y) == background(image)
            for x in range(image.width())
            for y in range(image.height())
        )

    @pytest.mark.parametrize("style", list(DSBarChartStyle))
    def test_row_rect_stacks_the_rows_with_the_gap_of_the_style(
        self, make, style, qtbot
    ):
        # Given
        chart = make([*ITEMS, DSBarChartItem("C", 1)], style=style)
        chart.resize(400, chart.sizeHint().height())
        chart.show()
        qtbot.waitExposed(chart)
        # When
        rows = [chart.row_rect(index) for index in range(3)]
        # Then
        assert rows[0].top() == 0
        assert all(row.width() == 400 for row in rows)
        for above, below in pairwise(rows):
            assert below.top() - (above.top() + above.height()) == style.value.row_gap
        assert rows[-1].top() + rows[-1].height() == chart.sizeHint().height()

    @pytest.mark.parametrize("index", [-1, 2, 10])
    def test_row_rect_out_of_range_raises(self, make, index):
        # Given
        chart = make()
        # When / Then
        with pytest.raises(ValueError, match="Unknown row"):
            chart.row_rect(index)

    def test_label_and_value_styles_override_the_defaults(self, make):
        # Given
        chart = make()
        default_label, default_value = chart.label_style, chart.value_style
        # When
        chart.label_style = DSLabelStyle.title
        chart.value_style = DSLabelStyle.body
        # Then
        assert default_label is DSBarChartStyle.ROUNDED.value.label_style
        assert default_value is DSBarChartStyle.ROUNDED.value.value_style
        assert chart.label_style is DSLabelStyle.title
        assert chart.value_style is DSLabelStyle.body
        # When
        chart.label_style = None
        chart.value_style = None
        # Then
        assert chart.label_style is default_label
        assert chart.value_style is default_value

    def test_larger_label_font_makes_the_rows_taller(self, make):
        # Given
        chart = make()
        chart.resize(400, chart.sizeHint().height())
        before = chart.row_rect(0).height()
        font_height = QFontMetrics(DSLabelStyle.title.text_style.to_qfont()).height()
        # When
        chart.label_style = DSLabelStyle.title
        # Then
        assert font_height > before
        assert chart.row_rect(0).height() == font_height

    def test_style_setter_changes_the_geometry(self, make):
        # Given
        chart = make()
        chart.resize(400, chart.sizeHint().height())
        before_height, before_width = (
            chart.sizeHint().height(),
            chart.sizeHint().width(),
        )
        before_row = chart.row_rect(1)
        # When
        chart.style = DSBarChartStyle.SQUARE
        # Then
        assert chart.style is DSBarChartStyle.SQUARE
        assert chart.sizeHint().height() != before_height
        assert chart.sizeHint().width() != before_width
        assert chart.row_rect(1) != before_row


class TestDSBarChartMaximumAndValueColumn:
    def test_set_items_keeps_the_same_widget_and_repaints(self, make):
        # Given
        chart = make(color=RED)
        before = render(chart)
        widget_id = id(chart)
        # When
        chart.set_items([DSBarChartItem("A", 1), DSBarChartItem("B", 1)])
        after = render(chart)
        # Then
        assert id(chart) == widget_id
        assert [item.label for item in chart.items] == ["A", "B"]
        assert before != after

    def test_maximum_defaults_to_none_and_has_a_setter(self, make):
        # Given
        chart = make()
        # When
        initial = chart.maximum
        chart.maximum = 7
        # Then
        assert initial is None
        assert chart.maximum == 7

    def test_maximum_setter_repaints_the_bars(self, make):
        # Given
        chart = make(color=RED)
        before = render(chart)
        # When
        chart.maximum = 100
        # Then
        assert render(chart) != before

    def test_value_column_grows_to_the_widest_display_text(self, make):
        # Given
        chart = make([DSBarChartItem("Produto", 6300, "6.300 un")])
        metrics = QFontMetrics(chart.value_style.text_style.to_qfont())
        # When / Then
        assert chart.value_column_width() == metrics.horizontalAdvance("6.300 un")
        assert chart.value_column_width() > chart.style.value.value_width

    def test_value_column_keeps_the_fixed_width_when_the_text_fits(self, make):
        # Given
        chart = make([DSBarChartItem("A", 3), DSBarChartItem("B", 1)])
        # When / Then
        assert chart.value_column_width() == chart.style.value.value_width

    def test_size_hint_widens_with_the_value_column(self, make):
        # Given
        short = make([DSBarChartItem("A", 3)])
        long = make([DSBarChartItem("A", 3, "6.300 unidades")])
        # When / Then
        extra = long.value_column_width() - long.style.value.value_width
        assert extra > 0
        assert long.sizeHint().width() == short.sizeHint().width() + extra

    def test_value_style_change_recomputes_the_column(self, make):
        # Given
        chart = make([DSBarChartItem("A", 3, "6.300 un")])
        before = chart.value_column_width()
        # When
        chart.value_style = DSLabelStyle.caption
        # Then
        assert chart.value_column_width() != before


class TestDSBarChartPainting:
    def test_highlight_max_dims_the_smaller_bars(self, make):
        # Given
        chart = make(color=RED, highlight_max=True)
        image = render(chart)
        left, right = track_bounds(chart)
        # When
        max_pixel = image.pixelColor(left + 6, chart.row_rect(0).center().y())
        smaller_pixel = image.pixelColor(left + 6, chart.row_rect(1).center().y())
        track_pixel = image.pixelColor(right - 6, chart.row_rect(1).center().y())
        blended = QColor(
            *(
                round(0.7 * bar + 0.3 * track)
                for bar, track in zip(
                    RED.getRgb()[:3], track_pixel.getRgb()[:3], strict=True
                )
            )
        )
        # Then
        assert max_pixel == RED
        assert smaller_pixel != RED
        assert close(smaller_pixel, blended)

    def test_without_highlight_max_every_bar_has_the_full_color(self, make):
        # Given
        chart = make(color=RED)
        image = render(chart)
        left, _ = track_bounds(chart)
        # When / Then
        for index in range(2):
            assert image.pixelColor(left + 6, chart.row_rect(index).center().y()) == RED

    def test_fill_width_is_proportional_to_the_value(self, make):
        # Given
        chart = make(
            [DSBarChartItem("A", 4), DSBarChartItem("B", 2), DSBarChartItem("C", 1)],
            color=RED,
        )
        image = render(chart)
        left, right = track_bounds(chart)
        # When
        widths = [
            colored_run(image, chart.row_rect(index).center().y(), RED, left, right)
            for index in range(3)
        ]
        # Then
        assert abs(widths[0] - (right - left)) <= 2
        assert abs(widths[1] - widths[0] / 2) <= 2
        assert abs(widths[2] - widths[0] / 4) <= 2

    def test_maximum_scales_the_bars_against_itself(self, make):
        # Given
        chart = make(
            [DSBarChartItem("A", 3), DSBarChartItem("B", 1)], color=RED, maximum=6
        )
        image = render(chart)
        left, right = track_bounds(chart)
        # When
        widths = [
            colored_run(image, chart.row_rect(index).center().y(), RED, left, right)
            for index in range(2)
        ]
        # Then
        assert abs(widths[0] - (right - left) / 2) <= 2
        assert abs(widths[1] - (right - left) / 6) <= 2

    def test_maximum_clamps_the_bars_above_it(self, make):
        # Given
        chart = make(
            [DSBarChartItem("A", 9), DSBarChartItem("B", 3)], color=RED, maximum=6
        )
        image = render(chart)
        left, right = track_bounds(chart)
        # When
        widths = [
            colored_run(image, chart.row_rect(index).center().y(), RED, left, right)
            for index in range(2)
        ]
        # Then
        assert abs(widths[0] - (right - left)) <= 2
        assert abs(widths[1] - (right - left) / 2) <= 2

    def test_without_maximum_the_largest_item_scales_the_bars(self, make):
        # Given
        chart = make(color=RED)
        image = render(chart)
        left, right = track_bounds(chart)
        # When
        widths = [
            colored_run(image, chart.row_rect(index).center().y(), RED, left, right)
            for index in range(2)
        ]
        # Then
        assert chart.maximum is None
        assert abs(widths[0] - (right - left)) <= 2
        assert abs(widths[1] - (right - left) / 2) <= 2

    def test_highlight_max_compares_with_the_largest_item_not_the_maximum(self, make):
        # Given
        chart = make(
            [DSBarChartItem("A", 3), DSBarChartItem("B", 1)],
            color=RED,
            highlight_max=True,
            maximum=7,
        )
        image = render(chart)
        left, _ = track_bounds(chart)
        # When
        largest = image.pixelColor(left + 6, chart.row_rect(0).center().y())
        smaller = image.pixelColor(left + 6, chart.row_rect(1).center().y())
        # Then
        assert largest == RED
        assert smaller != RED

    def test_long_value_text_is_fully_painted(self, make):
        # Given
        text = "6.300 un"
        chart = make([DSBarChartItem("Produto", 6300, text)], color=RED)
        image = render(chart)
        metrics = QFontMetrics(chart.value_style.text_style.to_qfont())
        _, right = track_bounds(chart)
        value_left = right + chart.style.value.column_gap
        row = chart.row_rect(0)
        plain = background(image)
        # When
        ink = [
            x
            for x in range(value_left, image.width())
            for y in range(row.top(), row.bottom() + 1)
            if not close(image.pixelColor(x, y), plain, 30)
        ]
        # Then
        assert chart.value_column_width() >= metrics.horizontalAdvance(text)
        assert value_left <= min(ink) < value_left + metrics.horizontalAdvance("6") + 1
        assert max(ink) >= image.width() - 4

    def test_long_label_is_elided_inside_the_label_column(self, make):
        # Given
        geometry = DSBarChartStyle.ROUNDED.value
        long_label = "Transportadora com um nome muito longo para a coluna"
        metrics = QFontMetrics(geometry.label_style.text_style.to_qfont())
        elided = metrics.elidedText(
            long_label, Qt.TextElideMode.ElideRight, geometry.label_width
        )
        long_chart = make([DSBarChartItem(long_label, 1)], color=RED)
        elided_chart = make([DSBarChartItem(elided, 1)], color=RED)
        # When
        long_image = render(long_chart)
        elided_image = render(elided_chart)
        # Then
        assert elided.endswith("…")
        assert elided != long_label
        assert long_image == elided_image
        gap_start = geometry.label_width + 1
        gap_end = geometry.label_width + geometry.column_gap
        assert all(
            long_image.pixelColor(x, y) == background(long_image)
            for x in range(gap_start, gap_end)
            for y in range(long_image.height())
        )


class TestDSBarChartIdentifier:
    def test_identifier_names_the_root(self, add):
        # Given
        host = add(QWidget())
        # When
        widget = DSBarChart(ITEMS, identifier="orders", parent=host)
        # Then
        assert widget.identifier == "orders"
        assert host.findChild(DSBarChart, "orders") is widget

    def test_set_identifier_none_clears_the_name(self, add):
        # Given
        widget = add(DSBarChart(ITEMS, identifier="orders"))
        # When
        widget.set_identifier(None)
        # Then
        assert widget.identifier is None
        assert widget.objectName() == ""


def numbered_items(count: int) -> list[DSBarChartItem]:
    return [DSBarChartItem(f"Item {i}", i + 1) for i in range(count)]


@pytest.fixture
def make_rows(qtbot):
    def build(count: int = 8, **kwargs) -> DSBarChart:
        chart = DSBarChart(numbered_items(count), **kwargs)
        qtbot.addWidget(chart)
        chart.resize(chart.sizeHint())
        chart.show()
        return chart

    return build


class TestDSBarChartHeight:
    def test_height_mode_defaults_to_fit_and_accepts_fixed(self, make_rows):
        # Given
        chart = make_rows()
        # When / Then
        assert chart.height_mode is DSSizeMode.FIT
        # When
        chart.height_mode = DSSizeMode.FIXED
        # Then
        assert chart.height_mode is DSSizeMode.FIXED

    def test_height_mode_fill_is_rejected_and_keeps_current_mode(self, make_rows):
        # Given
        chart = make_rows()
        # When / Then
        with pytest.raises(ValueError, match="FILL"):
            chart.height_mode = DSSizeMode.FILL
        # Then
        assert chart.height_mode is DSSizeMode.FIT

    def test_fit_height_grows_with_rows(self, make_rows):
        # Given
        chart = make_rows(2)
        short = chart.sizeHint().height()
        # When
        chart.set_items(numbered_items(6))
        # Then
        assert chart.sizeHint().height() > short

    def test_fixed_height_locks_the_widget_and_scrolls_the_rows(self, make_rows):
        # Given
        chart = make_rows(height_mode=DSSizeMode.FIXED, fixed_height=100)
        # When
        chart.resize(chart.sizeHint())
        # Then
        assert chart.fixed_height == 100
        assert chart.sizeHint().height() == 100
        assert chart._scroll.verticalScrollBar().maximum() > 0

    def test_row_rect_follows_the_scroll_in_fixed_mode(self, make_rows):
        # Given
        chart = make_rows(height_mode=DSSizeMode.FIXED, fixed_height=100)
        top = chart.row_rect(3).top()
        # When
        chart._scroll.verticalScrollBar().setValue(10)
        # Then
        assert chart.row_rect(3).top() == top - 10
