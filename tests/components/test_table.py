from dataclasses import replace

import pytest
from PyQt6.QtCore import QModelIndex, Qt
from PyQt6.QtGui import QColor
from PyQt6.QtWidgets import QLabel

from mc_designsystem.components import (
    DSBadge,
    DSCellKind,
    DSPalette,
    DSSizeMode,
    DSTable,
    DSTableBadge,
    DSTableCell,
    DSTableColumn,
    DSTableRow,
)
from mc_designsystem.tokens import DSLabelStyle, DSStatusType


def columns():
    return [DSTableColumn("N"), DSTableColumn("Name", stretch=True)]


def rows(count=6):
    return [(f"#{i}", f"Row {i}") for i in range(count)]


@pytest.fixture
def make(qtbot):
    def build(cols=None, data=None, show=True):
        table = DSTable(cols or columns())
        qtbot.addWidget(table)
        if data is not None:
            table.set_rows(data)
        if show:
            table.resize(400, 300)
            table.show()
        return table

    return build


@pytest.fixture
def table(make):
    return make(data=rows())


def test_height_mode_defaults_to_fit_and_accepts_fixed(table):
    assert table.height_mode is DSSizeMode.FIT
    table.height_mode = DSSizeMode.FIXED
    assert table.height_mode is DSSizeMode.FIXED


def test_height_mode_fill_is_rejected_and_keeps_current_mode(table):
    with pytest.raises(ValueError, match="FILL"):
        table.height_mode = DSSizeMode.FILL
    assert table.height_mode is DSSizeMode.FIT


def test_fit_height_grows_with_rows(make):
    table = make(data=rows(2))
    short = table._view.height()
    table.set_rows(rows(6))
    assert table._view.height() > short


def test_fixed_height(table):
    table.height_mode = DSSizeMode.FIXED
    table.fixed_height = 200
    assert table.fixed_height == 200
    assert table._view.height() == 200


def test_set_rows_fills_the_model(table):
    assert table._model.rowCount() == 6
    assert table._model.columnCount() == 2
    table.set_rows(rows(3))
    assert table._model.rowCount() == 3


def test_to_text_exports_titles_rows_and_footer(make):
    table = make(data=rows(2))
    table.footer_row = ("Total", "2")
    assert table.to_text() == "N\tName\n#0\tRow 0\n#1\tRow 1\nTotal\t2"


def test_to_text_uses_badge_text(make):
    table = make(
        [DSTableColumn("Status", DSCellKind.BADGE)],
        [(DSTableBadge("Pago", DSStatusType.SUCCESS),)],
    )
    assert table.to_text() == "Status\nPago"


def test_badge_cells_are_widgets_with_real_badges(make):
    table = make(
        [DSTableColumn("Status", DSCellKind.BADGE)],
        [(DSTableBadge("Pago", DSStatusType.SUCCESS),)],
    )
    index = table._model.index(0, 0)
    cell = table._view.indexWidget(index)
    assert cell.findChild(DSBadge).text == "Pago"
    assert table._model.data(index, Qt.ItemDataRole.DisplayRole) == ""


def test_header_titles_are_uppercase_in_the_model(table):
    assert table._model.headerData(1, Qt.Orientation.Horizontal) == "NAME"


@pytest.mark.parametrize(
    ("kind", "style"),
    [
        (DSCellKind.TEXT, DSLabelStyle.body),
        (DSCellKind.MONO, DSLabelStyle.mono),
        (DSCellKind.NUMBER, DSLabelStyle.mono_strong),
        (DSCellKind.BADGE, DSLabelStyle.body),
    ],
    ids=lambda v: v.name,
)
def test_cell_kind_label_style(kind, style):
    assert kind.label_style is style


def test_row_highlight_reports_status_and_background(table):
    table.set_row_highlight(1, DSStatusType.ERROR)
    assert table._model.highlight_at(1, 0) is DSStatusType.ERROR
    assert table._model.highlight_at(1, 1) is DSStatusType.ERROR
    assert table._model.highlight_at(0, 0) is None
    index = table._model.index(1, 0)
    assert (
        table._model.data(index, Qt.ItemDataRole.BackgroundRole)
        == DSStatusType.ERROR.background
    )
    assert (
        table._model.data(table._model.index(0, 0), Qt.ItemDataRole.BackgroundRole)
        is None
    )


def test_row_highlight_can_be_cleared(table):
    table.set_row_highlight(1, DSStatusType.ERROR)
    table.set_row_highlight(1, None)
    assert table._model.highlight_at(1, 0) is None


def test_column_highlight_applies_to_the_whole_column(table):
    table.set_column_highlight(1, DSStatusType.WARNING)
    assert all(
        table._model.highlight_at(row, 1) is DSStatusType.WARNING for row in range(6)
    )
    assert table._model.highlight_at(0, 0) is None
    table.set_column_highlight(1, None)
    assert table._model.highlight_at(0, 1) is None


def test_row_highlight_wins_over_column_highlight(table):
    table.set_column_highlight(1, DSStatusType.WARNING)
    table.set_row_highlight(2, DSStatusType.ERROR)
    assert table._model.highlight_at(2, 1) is DSStatusType.ERROR


def test_ds_table_row_carries_its_highlight(make):
    table = make(data=[DSTableRow(("a", "b"), DSStatusType.INFO), ("c", "d")])
    assert table._model.highlight_at(0, 0) is DSStatusType.INFO
    assert table._model.highlight_at(1, 0) is None


def test_caller_columns_are_not_mutated(make):
    original = columns()
    table = make(original, rows())
    table.set_column_highlight(1, DSStatusType.ERROR)
    assert original[1].highlight is None


def test_set_column_width(table):
    table.set_column_width(0, 80)
    assert table.column_widths()[0] == 80


def test_columns_fill_the_available_width(table):
    assert sum(table.column_widths()) == table._view.viewport().width()


def test_show_header_toggle(table):
    header = table._view.horizontalHeader()
    assert table.show_header
    table.show_header = False
    assert not table.show_header
    assert not header.isVisibleTo(table._view)
    table.show_header = True
    assert header.isVisibleTo(table._view)


def test_hiding_header_shortens_fit_view(table):
    with_header = table._view.height()
    table.show_header = False
    assert table._view.height() < with_header


@pytest.mark.parametrize("name", ["header", "footer"])
def test_band_rows(table, name):
    band = getattr(table, f"_{name}_band")
    assert getattr(table, f"{name}_row") is None
    assert not band.isVisibleTo(table)
    setattr(table, f"{name}_row", ("a", DSTableCell("b", DSLabelStyle.body_strong)))
    assert getattr(table, f"{name}_row")[0] == "a"
    assert band.isVisibleTo(table)
    setattr(table, f"{name}_row", None)
    assert getattr(table, f"{name}_row") is None
    assert not band.isVisibleTo(table)


@pytest.mark.parametrize("name", ["header", "footer"])
def test_custom_slots(table, name):
    slot = getattr(table, f"_{name}_slot")
    widget = QLabel("custom")
    assert getattr(table, f"custom_{name}") is None
    assert not slot.isVisibleTo(table)
    setattr(table, f"custom_{name}", widget)
    assert getattr(table, f"custom_{name}") is widget
    assert slot.isVisibleTo(table)
    setattr(table, f"custom_{name}", None)
    assert getattr(table, f"custom_{name}") is None
    assert not slot.isVisibleTo(table)


def test_hover_row_follows_entered_index_and_resets(table):
    table._on_hover(table._model.index(2, 0))
    assert table._delegate.hover_row == 2
    table._on_hover(QModelIndex())
    assert table._delegate.hover_row == -1


def test_set_rows_resets_hover(table):
    table._on_hover(table._model.index(2, 0))
    table.set_rows(rows(3))
    assert table._delegate.hover_row == -1


def test_set_palette_reaches_model_delegate_and_view(table):
    custom = replace(DSPalette(), canvas=QColor("#112233"))
    table.set_palette(custom)
    assert table._model.palette == custom
    assert table._delegate.palette == custom
    assert table.palette == custom
