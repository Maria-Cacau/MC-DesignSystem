"""Scenarios of DSScrollBar, ds_scrollbar_setup and ds_scrollbar_style (components/scroll/scroll_bar.py):

TestScrollBarHover:
- Hover property starts false
- Hover property follows enter and leave

TestScrollBarSetup:
- Setup replaces both bars
- Setup is idempotent

TestScrollBarStyle:
- Style uses palette roles
- Style hides arrows for both orientations
- Style measures
- Style follows palette

TestScrollBarInComponents:
- Fixed table uses ds scrollbars
- Fixed table view carries scrollbar style
- Area input uses ds scrollbar with style
"""

from dataclasses import replace

import pytest
from PyQt6.QtCore import QCoreApplication, QEvent, QPointF, Qt
from PyQt6.QtGui import QColor, QEnterEvent
from PyQt6.QtWidgets import QPlainTextEdit

from mc_designsystem.components import (
    DSAreaInput,
    DSSizeMode,
    DSTable,
    DSTableColumn,
)
from mc_designsystem.components.scroll import (
    DSScrollBar,
    ds_scrollbar_setup,
    ds_scrollbar_style,
)
from mc_designsystem.tokens import DSPalette, qss_color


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


class TestScrollBarStyle:
    @pytest.mark.parametrize(
        "role",
        ["border", "surface_subtle", "text_subtle", "text_muted", "fill"],
    )
    def test_style_uses_palette_roles(self, role):
        # Given
        palette = DSPalette()
        # When / Then
        assert qss_color(getattr(palette, role)) in ds_scrollbar_style(palette)

    def test_style_hides_arrows_for_both_orientations(self):
        # When
        style = ds_scrollbar_style(DSPalette())
        # Then
        assert "add-line:vertical" in style
        assert "add-line:horizontal" in style
        assert "width: 0" in style
        assert "height: 0" in style

    def test_style_measures(self):
        # When
        style = ds_scrollbar_style(DSPalette())
        # Then
        assert "width: 10px" in style
        assert "height: 10px" in style
        assert "min-height: 24px" in style
        assert "min-width: 24px" in style

    def test_style_follows_palette(self):
        # Given
        custom = QColor("#00FF00")
        palette = replace(DSPalette(), border=custom)
        # When
        style = ds_scrollbar_style(palette)
        # Then
        assert qss_color(custom) in style


class TestScrollBarInComponents:
    def test_fixed_table_uses_a_ds_scrollbar_with_style(self, big_table):
        # Given
        bar = big_table._view.verticalScrollBar()
        # When / Then
        assert isinstance(bar, DSScrollBar)
        assert bar.styleSheet() == ds_scrollbar_style(DSPalette())

    def test_fit_table_creates_no_ds_scrollbar(self, qtbot):
        # Given
        table = DSTable([DSTableColumn("Name")])
        qtbot.addWidget(table)
        # When / Then
        assert table.findChildren(DSScrollBar) == []

    def test_area_input_uses_ds_scrollbar_with_style(self, qtbot):
        # Given
        area = DSAreaInput(label="Notes", height_mode=DSSizeMode.FIXED, min_height=80)
        qtbot.addWidget(area)
        # When / Then
        assert isinstance(area._edit.verticalScrollBar(), DSScrollBar)
        assert ds_scrollbar_style(DSPalette()) in area._editor_qss(DSPalette())
