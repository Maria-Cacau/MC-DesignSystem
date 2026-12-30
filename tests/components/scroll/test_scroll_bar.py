"""Scenarios of DSScrollBar and ds_scrollbar_setup (components/scroll/scroll_bar.py):

TestScrollBarHover:
- Hover property starts false
- Hover property follows enter and leave

TestScrollBarSetup:
- Setup replaces both bars
- Setup is idempotent
- Setup again changes the colors
- Setup of an area that scrolls one way adds no stylesheet
- Corner between the bars is not painted
- Hidden bar has no stylesheet but the same thickness
- Palette set while hidden is used when the bar shows

TestScrollBarStyle:
- Style uses palette roles
- Style hides the arrows
- Style measures
- Style follows palette

TestScrollBarInComponents:
- Fixed table uses a ds scrollbar in its palette
- Fit table creates no ds scrollbar
- Area input scrollbar follows the palette
"""

from dataclasses import replace

import pytest
from PyQt6.QtCore import QCoreApplication, QEvent, QPointF, Qt
from PyQt6.QtGui import QColor, QEnterEvent, QPalette
from PyQt6.QtWidgets import QPlainTextEdit

from mc_designsystem.components import (
    DSAreaInput,
    DSSizeMode,
    DSTable,
    DSTableColumn,
)
from mc_designsystem.components.scroll import DSScrollBar, ds_scrollbar_setup
from mc_designsystem.tokens import DSPalette, qss_color

GREEN = QColor("#00FF00")


def send_enter(bar):
    point = QPointF(1, 1)
    QCoreApplication.sendEvent(bar, QEnterEvent(point, point, point))


def send_leave(bar):
    QCoreApplication.sendEvent(bar, QEvent(QEvent.Type.Leave))


@pytest.fixture
def big_table(qtbot):
    table = DSTable([DSTableColumn("N"), DSTableColumn("Name", stretch=True)])
    qtbot.addWidget(table)
    table.height_mode = DSSizeMode.FIXED
    table.fixed_height = 160
    table.set_rows([(f"#{i}", f"Row {i}") for i in range(30)])
    table.resize(300, 200)
    table.show()
    return table


class TestScrollBarHover:
    def test_hover_property_starts_false(self, qtbot):
        # Given
        bar = DSScrollBar(Qt.Orientation.Vertical)
        qtbot.addWidget(bar)
        # When / Then
        assert bar.property("dsHover") is False

    def test_hover_property_follows_enter_and_leave(self, qtbot):
        # Given
        bar = DSScrollBar(Qt.Orientation.Vertical)
        qtbot.addWidget(bar)
        # When
        send_enter(bar)
        # Then
        assert bar.property("dsHover") is True
        # When
        send_leave(bar)
        # Then
        assert bar.property("dsHover") is False


class TestScrollBarSetup:
    def test_setup_replaces_both_bars(self, qtbot):
        # Given
        area = QPlainTextEdit()
        qtbot.addWidget(area)
        # When
        ds_scrollbar_setup(area)
        # Then
        assert isinstance(area.verticalScrollBar(), DSScrollBar)
        assert isinstance(area.horizontalScrollBar(), DSScrollBar)

    def test_setup_is_idempotent(self, qtbot):
        # Given
        area = QPlainTextEdit()
        qtbot.addWidget(area)
        ds_scrollbar_setup(area)
        vertical, horizontal = area.verticalScrollBar(), area.horizontalScrollBar()
        # When
        ds_scrollbar_setup(area)
        # Then
        assert area.verticalScrollBar() is vertical
        assert area.horizontalScrollBar() is horizontal

    def test_setup_again_changes_the_colors(self, qtbot):
        # Given
        area = QPlainTextEdit()
        qtbot.addWidget(area)
        ds_scrollbar_setup(area)
        area.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOn)
        area.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOn)
        area.show()
        # When
        ds_scrollbar_setup(area, replace(DSPalette(), border=GREEN))
        # Then
        for bar in (area.verticalScrollBar(), area.horizontalScrollBar()):
            assert qss_color(GREEN) in bar.styleSheet()

    def test_setup_of_an_area_that_scrolls_one_way_adds_no_stylesheet(self, qtbot):
        # Given
        area = QPlainTextEdit()
        qtbot.addWidget(area)
        area.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        # When
        ds_scrollbar_setup(area)
        # Then
        assert area.styleSheet() == ""

    def test_corner_between_the_bars_is_not_painted(self, qtbot):
        # Given
        area = QPlainTextEdit()
        qtbot.addWidget(area)
        area.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOn)
        area.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOn)
        area.setFrameShape(QPlainTextEdit.Shape.NoFrame)
        colors = area.palette()
        colors.setColor(QPalette.ColorRole.Window, GREEN)
        area.setPalette(colors)
        area.resize(200, 200)
        # When
        ds_scrollbar_setup(area)
        area.show()
        # Then
        assert area.grab().toImage().pixelColor(195, 195) == GREEN


class TestScrollBarStyle:
    @pytest.fixture(params=list(Qt.Orientation), ids=lambda value: value.name)
    def orientation(self, request):
        return request.param

    @pytest.fixture
    def shown(self, add):
        def show(bar):
            add(bar).show()
            return bar

        return show

    def test_hidden_bar_has_no_stylesheet_but_the_same_thickness(
        self, add, orientation
    ):
        # When
        bar = add(DSScrollBar(orientation))
        # Then
        is_vertical = orientation is Qt.Orientation.Vertical
        hint = bar.sizeHint()
        assert bar.styleSheet() == ""
        assert (hint.width() if is_vertical else hint.height()) == 10

    def test_palette_set_while_hidden_is_used_when_the_bar_shows(
        self, add, orientation
    ):
        # Given
        bar = add(DSScrollBar(orientation))
        bar.set_palette(replace(DSPalette(), border=GREEN))
        # When
        bar.show()
        # Then
        assert qss_color(GREEN) in bar.styleSheet()

    @pytest.mark.parametrize(
        "role",
        ["border", "surface_subtle", "text_subtle", "text_muted", "fill"],
    )
    def test_style_uses_palette_roles(self, shown, role, orientation):
        # When
        bar = shown(DSScrollBar(orientation))
        # Then
        assert qss_color(getattr(DSPalette(), role)) in bar.styleSheet()

    def test_style_hides_the_arrows(self, shown, orientation):
        # When
        style = shown(DSScrollBar(orientation)).styleSheet()
        # Then
        assert f"add-line:{orientation.name.lower()}" in style

    def test_style_measures(self, shown, orientation):
        # When
        bar = shown(DSScrollBar(orientation))
        # Then
        is_vertical = orientation is Qt.Orientation.Vertical
        thickness = bar.sizeHint().width() if is_vertical else bar.sizeHint().height()
        assert thickness == 10
        assert "24px" in bar.styleSheet()

    def test_style_follows_palette(self, shown, orientation):
        # Given
        bar = shown(DSScrollBar(orientation))
        # When
        bar.set_palette(replace(DSPalette(), border=GREEN))
        # Then
        assert qss_color(GREEN) in bar.styleSheet()


class TestScrollBarInComponents:
    def test_fixed_table_uses_a_ds_scrollbar_in_its_palette(self, big_table):
        # Given
        bar = big_table._view.verticalScrollBar()
        # When
        big_table.set_palette(replace(DSPalette(), border=GREEN))
        bar.show()
        # Then
        assert isinstance(bar, DSScrollBar)
        assert qss_color(GREEN) in bar.styleSheet()

    def test_fit_table_creates_no_ds_scrollbar(self, qtbot):
        # Given
        table = DSTable([DSTableColumn("Name")])
        qtbot.addWidget(table)
        # When / Then
        assert table.findChildren(DSScrollBar) == []

    def test_area_input_scrollbar_follows_the_palette(self, qtbot):
        # Given
        area = DSAreaInput(label="Notes", height_mode=DSSizeMode.FIXED, min_height=80)
        qtbot.addWidget(area)
        area.set_text("line\n" * 20)
        area.show()
        # When
        area.set_palette(replace(DSPalette(), border=GREEN))
        # Then
        bar = area._edit.verticalScrollBar()
        assert isinstance(bar, DSScrollBar)
        assert qss_color(GREEN) in bar.styleSheet()
