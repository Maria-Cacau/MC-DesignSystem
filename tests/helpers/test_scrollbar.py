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
from mc_designsystem.helpers import DSScrollBar, ds_scrollbar_setup, ds_scrollbar_style
from mc_designsystem.tokens import DSPalette, qss_color


def send_enter(bar):
    point = QPointF(1, 1)
    QCoreApplication.sendEvent(bar, QEnterEvent(point, point, point))


def send_leave(bar):
    QCoreApplication.sendEvent(bar, QEvent(QEvent.Type.Leave))


def test_hover_property_starts_false(qtbot):
    bar = DSScrollBar(Qt.Orientation.Vertical)
    qtbot.addWidget(bar)
    assert bar.property("dsHover") is False


def test_hover_property_follows_enter_and_leave(qtbot):
    bar = DSScrollBar(Qt.Orientation.Vertical)
    qtbot.addWidget(bar)
    send_enter(bar)
    assert bar.property("dsHover") is True
    send_leave(bar)
    assert bar.property("dsHover") is False


def test_setup_replaces_both_bars(qtbot):
    area = QPlainTextEdit()
    qtbot.addWidget(area)
    ds_scrollbar_setup(area)
    assert isinstance(area.verticalScrollBar(), DSScrollBar)
    assert isinstance(area.horizontalScrollBar(), DSScrollBar)


def test_setup_is_idempotent(qtbot):
    area = QPlainTextEdit()
    qtbot.addWidget(area)
    ds_scrollbar_setup(area)
    vertical, horizontal = area.verticalScrollBar(), area.horizontalScrollBar()
    ds_scrollbar_setup(area)
    assert area.verticalScrollBar() is vertical
    assert area.horizontalScrollBar() is horizontal


@pytest.mark.parametrize(
    "role",
    ["border", "surface_subtle", "text_subtle", "text_muted", "fill"],
)
def test_style_uses_palette_roles(role):
    palette = DSPalette()
    assert qss_color(getattr(palette, role)) in ds_scrollbar_style(palette)


def test_style_hides_arrows_for_both_orientations():
    style = ds_scrollbar_style(DSPalette())
    assert "add-line:vertical" in style
    assert "add-line:horizontal" in style
    assert "width: 0" in style
    assert "height: 0" in style


def test_style_measures():
    style = ds_scrollbar_style(DSPalette())
    assert "width: 10px" in style
    assert "height: 10px" in style
    assert "min-height: 24px" in style
    assert "min-width: 24px" in style


def test_style_follows_palette():
    custom = QColor("#00FF00")
    palette = replace(DSPalette(), border=custom)
    assert qss_color(custom) in ds_scrollbar_style(palette)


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


def test_fixed_table_uses_ds_scrollbars(big_table):
    view = big_table._view
    assert isinstance(view.verticalScrollBar(), DSScrollBar)
    assert isinstance(view.horizontalScrollBar(), DSScrollBar)


def test_fixed_table_view_carries_scrollbar_style(big_table):
    assert ds_scrollbar_style(DSPalette()) in big_table._view.styleSheet()


def test_area_input_uses_ds_scrollbar_with_style(qtbot):
    area = DSAreaInput(label="Notes", height_mode=DSSizeMode.FIXED, min_height=80)
    qtbot.addWidget(area)
    assert isinstance(area._edit.verticalScrollBar(), DSScrollBar)
    assert ds_scrollbar_style(DSPalette()) in area._editor_qss(DSPalette())
