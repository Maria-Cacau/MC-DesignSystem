"""Scenarios of DSTable (components/tables/table.py):

TestTableHeight:
- Height mode defaults to fit and accepts fixed
- Height mode fill is rejected and keeps current mode
- Fit height grows with rows
- Fixed height

TestTableContent:
- Set rows fills the model
- To text exports titles rows and footer
- To text uses badge text
- Badge cells are widgets with real badges
- Header titles are uppercase in the model

TestTableWidgetCells:
- Widget cell holds the widget and keeps the model text empty
- Widget cell none is empty
- Widget cell is named like a badge cell
- Widget cell set rows again discards the old containers
- Widget cell to text uses accessible name or empty
- Auto column is at least as wide as the widget
- Widget cell container spans the whole column
- Row height follows the tallest widget
- Row height keeps the normal minimum for a short widget
- Button inside a widget cell receives the click

TestTableColumnStyle:
- Column style overrides the kind style in the font role
- Column without style keeps the kind style
- Bolder column style widens the auto column

TestTableHighlight:
- Row highlight reports status and background
- Row highlight can be cleared
- Column highlight applies to the whole column
- Row highlight wins over column highlight
- Ds table row carries its highlight

TestTableColumns:
- Caller columns are not mutated
- Set column width
- Columns fill the available width
- Show header toggle
- Hiding header shortens fit view

TestTableDecoration:
- Band rows
- Custom slots

TestTableHover:
- Hover row follows entered index and resets
- Set rows resets hover

TestTablePalette:
- Set palette reaches model delegate and view

TestTableIdentifier:
- Identifier names view header bands and slots
- Badge cells are named by row and column key
- Rows set later are named
- Set identifier none clears the parts
- Cell rect locates the cell to click by key
- Cell rect accepts the position of an unkeyed column
- Header rect locates the header to click by key
- Header rect is empty when the header is hidden
- Header rect of unknown column raises
- Cell index of unknown row or column raises
- Duplicate column keys raise
- Colliding column keys raise with identifier
"""

from dataclasses import replace

import pytest
from PyQt6 import sip
from PyQt6.QtCore import QModelIndex, QRect, Qt
from PyQt6.QtGui import QColor
from PyQt6.QtTest import QTest
from PyQt6.QtWidgets import (
    QHeaderView,
    QLabel,
    QProxyStyle,
    QPushButton,
    QStyle,
    QStyleOptionViewItem,
    QTableView,
    QWidget,
)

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
from mc_designsystem.components.tables import table as tables_module
from mc_designsystem.tokens import DSLabelStyle, DSStatusType
from tests.mocks import CallbackRecorderMock, SizedWidgetStub
from tests.support.identifiers import TABLE_COLUMNS, TABLE_ROWS, identified_table


class _TextMarginStyle(QProxyStyle):
    """Style that insets the item text rect by 3px a side, as the Windows style does for an index editor."""

    def subElementRect(self, element, option, widget=None):
        rect = super().subElementRect(element, option, widget)
        if element == QStyle.SubElement.SE_ItemViewItemText:
            return rect.adjusted(3, 0, -3, 0)
        return rect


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


class TestTableHeight:
    def test_height_mode_defaults_to_fit_and_accepts_fixed(self, table):
        # When / Then
        assert table.height_mode is DSSizeMode.FIT
        # When
        table.height_mode = DSSizeMode.FIXED
        # Then
        assert table.height_mode is DSSizeMode.FIXED

    def test_height_mode_fill_is_rejected_and_keeps_current_mode(self, table):
        # When / Then
        with pytest.raises(ValueError, match="FILL"):
            table.height_mode = DSSizeMode.FILL
        # Then
        assert table.height_mode is DSSizeMode.FIT

    def test_fit_height_grows_with_rows(self, make):
        # Given
        table = make(data=rows(2))
        short = table._view.height()
        # When
        table.set_rows(rows(6))
        # Then
        assert table._view.height() > short

    def test_fixed_height(self, table):
        # When
        table.height_mode = DSSizeMode.FIXED
        table.fixed_height = 200
        # Then
        assert table.fixed_height == 200
        assert table._view.height() == 200


class TestTableContent:
    def test_set_rows_fills_the_model(self, table):
        # When / Then
        assert table._model.rowCount() == 6
        assert table._model.columnCount() == 2
        # When
        table.set_rows(rows(3))
        # Then
        assert table._model.rowCount() == 3

    def test_to_text_exports_titles_rows_and_footer(self, make):
        # Given
        table = make(data=rows(2))
        # When
        table.footer_row = ("Total", "2")
        # Then
        assert table.to_text() == "N\tName\n#0\tRow 0\n#1\tRow 1\nTotal\t2"

    def test_to_text_uses_badge_text(self, make):
        # When
        table = make(
            [DSTableColumn("Status", DSCellKind.BADGE)],
            [(DSTableBadge("Pago", DSStatusType.SUCCESS),)],
        )
        # Then
        assert table.to_text() == "Status\nPago"

    def test_badge_cells_are_widgets_with_real_badges(self, make):
        # Given
        table = make(
            [DSTableColumn("Status", DSCellKind.BADGE)],
            [(DSTableBadge("Pago", DSStatusType.SUCCESS),)],
        )
        index = table._model.index(0, 0)
        # When
        cell = table._view.indexWidget(index)
        # Then
        assert cell.findChild(DSBadge).text == "Pago"
        assert table._model.data(index, Qt.ItemDataRole.DisplayRole) == ""

    def test_header_titles_are_uppercase_in_the_model(self, table):
        # When / Then
        assert table._model.headerData(1, Qt.Orientation.Horizontal) == "NAME"


class TestTableWidgetCells:
    @pytest.fixture
    def button(self):
        widget = QPushButton("Edit")
        widget.setAccessibleName("edit")
        return widget

    def test_widget_cell_holds_the_widget_and_keeps_the_model_text_empty(
        self, make, button
    ):
        # Given
        table = make([DSTableColumn("Actions", DSCellKind.WIDGET)], [(button,)])
        index = table._model.index(0, 0)
        # When
        cell = table._view.indexWidget(index)
        # Then
        assert button.parentWidget() is cell
        assert table._model.data(index, Qt.ItemDataRole.DisplayRole) == ""

    def test_widget_cell_none_is_empty(self, make):
        # When
        table = make([DSTableColumn("Actions", DSCellKind.WIDGET)], [(None,)])
        # Then
        assert table._view.indexWidget(table._model.index(0, 0)) is None
        assert table.to_text() == "Actions\n"

    def test_widget_cell_is_named_like_a_badge_cell(self, add, button):
        # When
        table = add(
            DSTable(
                [DSTableColumn("Actions", DSCellKind.WIDGET, key="actions")],
                identifier="orders",
            )
        )
        table.set_rows([(button,)])
        # Then
        cell = table.findChild(QWidget, "orders.cell.0.actions")
        assert cell is not None
        assert button.parentWidget() is cell

    def test_widget_cell_set_rows_again_discards_the_old_containers(
        self, make, button, qtbot
    ):
        # Given
        table = make([DSTableColumn("Actions", DSCellKind.WIDGET)], [(button,)])
        old = table._view.indexWidget(table._model.index(0, 0))
        # When
        table.set_rows([(QPushButton("New"),)])
        # Then
        assert table._view.indexWidget(table._model.index(0, 0)) is not old
        qtbot.waitUntil(lambda: sip.isdeleted(old))
        assert sip.isdeleted(button)

    def test_widget_cell_to_text_uses_accessible_name_or_empty(self, make, button):
        # Given
        table = make(
            [DSTableColumn("Actions", DSCellKind.WIDGET)],
            [(button,), (QWidget(),), (None,)],
        )
        # When / Then
        assert table.to_text() == "Actions\nedit\n\n"

    def test_auto_column_is_at_least_as_wide_as_the_widget(self, make):
        # Given
        wide = SizedWidgetStub(220, 20)
        table = make(
            [DSTableColumn("Actions", DSCellKind.WIDGET), DSTableColumn("Name")],
            [(wide, "x")],
            show=False,
        )
        table.resize(600, 300)
        table.show()
        # When / Then
        assert table.column_widths()[0] >= wide.sizeHint().width()

    def test_widget_cell_container_spans_the_whole_column(self, make):
        # Given
        table = make([DSTableColumn("Actions", DSCellKind.WIDGET)], [(QWidget(),)])
        view = table._view
        view.setStyle(_TextMarginStyle())
        option = QStyleOptionViewItem()
        option.widget = view
        option.rect = QRect(0, 0, 200, 40)
        editor = QWidget(view.viewport())
        # When
        table._delegate.updateEditorGeometry(editor, option, table._model.index(0, 0))
        # Then
        assert editor.geometry() == option.rect

    def test_row_height_follows_the_tallest_widget(self, make):
        # Given
        tall = SizedWidgetStub(40, 80)
        table = make([DSTableColumn("Actions", DSCellKind.WIDGET)], [(tall,)])
        # When
        height = table._view.verticalHeader().sectionSize(0)
        # Then
        assert (
            height == 80 + 2 * tables_module._CELL_PADDING_V + tables_module._ROW_BORDER
        )

    def test_row_height_keeps_the_normal_minimum_for_a_short_widget(self, make):
        # Given
        short = SizedWidgetStub(40, 4)
        table = make([DSTableColumn("Actions", DSCellKind.WIDGET)], [(short,)])
        # When / Then
        assert (
            table._view.verticalHeader().sectionSize(0) == tables_module._row_height()
        )

    def test_button_inside_a_widget_cell_receives_the_click(self, make, button):
        # Given
        clicks = CallbackRecorderMock()
        button.clicked.connect(clicks)
        table = make([DSTableColumn("Actions", DSCellKind.WIDGET)], [(button,)])
        center = button.mapTo(table, button.rect().center())
        # When
        hit = table.childAt(center)
        QTest.mouseClick(button, Qt.MouseButton.LeftButton)
        # Then
        assert hit is button
        assert len(clicks) == 1


class TestTableColumnStyle:
    def test_column_style_overrides_the_kind_style_in_the_font_role(self, make):
        # Given
        table = make([DSTableColumn("A", style=DSLabelStyle.body_strong)], [("x",)])
        # When
        font = table._model.data(table._model.index(0, 0), Qt.ItemDataRole.FontRole)
        # Then
        assert font == DSLabelStyle.body_strong.text_style.token.to_qfont()
        assert font != DSLabelStyle.body.text_style.token.to_qfont()

    def test_column_without_style_keeps_the_kind_style(self, make):
        # Given
        table = make([DSTableColumn("A", DSCellKind.MONO)], [("x",)])
        # When
        font = table._model.data(table._model.index(0, 0), Qt.ItemDataRole.FontRole)
        # Then
        assert font == DSLabelStyle.mono.text_style.token.to_qfont()

    def test_bolder_column_style_widens_the_auto_column(self, make):
        # Given
        text = "Wide wide wide wide"
        plain = make([DSTableColumn("A")], [(text,)])
        # When
        bold = make([DSTableColumn("A", style=DSLabelStyle.body_strong)], [(text,)])
        # Then
        assert bold._content_widths[0] > plain._content_widths[0]


class TestTableHighlight:
    def test_row_highlight_reports_status_and_background(self, table):
        # When
        table.set_row_highlight(1, DSStatusType.ERROR)
        # Then
        assert table._model.highlight_at(1, 0) is DSStatusType.ERROR
        assert table._model.highlight_at(1, 1) is DSStatusType.ERROR
        assert table._model.highlight_at(0, 0) is None
        # When
        index = table._model.index(1, 0)
        # Then
        assert (
            table._model.data(index, Qt.ItemDataRole.BackgroundRole)
            == DSStatusType.ERROR.background
        )
        assert (
            table._model.data(table._model.index(0, 0), Qt.ItemDataRole.BackgroundRole)
            is None
        )

    def test_row_highlight_can_be_cleared(self, table):
        # Given
        table.set_row_highlight(1, DSStatusType.ERROR)
        # When
        table.set_row_highlight(1, None)
        # Then
        assert table._model.highlight_at(1, 0) is None

    def test_column_highlight_applies_to_the_whole_column(self, table):
        # When
        table.set_column_highlight(1, DSStatusType.WARNING)
        # Then
        assert all(
            table._model.highlight_at(row, 1) is DSStatusType.WARNING
            for row in range(6)
        )
        assert table._model.highlight_at(0, 0) is None
        # When
        table.set_column_highlight(1, None)
        # Then
        assert table._model.highlight_at(0, 1) is None

    def test_row_highlight_wins_over_column_highlight(self, table):
        # Given
        table.set_column_highlight(1, DSStatusType.WARNING)
        # When
        table.set_row_highlight(2, DSStatusType.ERROR)
        # Then
        assert table._model.highlight_at(2, 1) is DSStatusType.ERROR

    def test_ds_table_row_carries_its_highlight(self, make):
        # When
        table = make(data=[DSTableRow(("a", "b"), DSStatusType.INFO), ("c", "d")])
        # Then
        assert table._model.highlight_at(0, 0) is DSStatusType.INFO
        assert table._model.highlight_at(1, 0) is None


class TestTableColumns:
    def test_caller_columns_are_not_mutated(self, make):
        # Given
        original = columns()
        table = make(original, rows())
        # When
        table.set_column_highlight(1, DSStatusType.ERROR)
        # Then
        assert original[1].highlight is None

    def test_set_column_width(self, table):
        # When
        table.set_column_width(0, 80)
        # Then
        assert table.column_widths()[0] == 80

    def test_columns_fill_the_available_width(self, table):
        # When / Then
        assert sum(table.column_widths()) == table._view.viewport().width()

    def test_show_header_toggle(self, table):
        # When
        header = table._view.horizontalHeader()
        # Then
        assert table.show_header
        # When
        table.show_header = False
        # Then
        assert not table.show_header
        assert not header.isVisibleTo(table._view)
        # When
        table.show_header = True
        # Then
        assert header.isVisibleTo(table._view)

    def test_hiding_header_shortens_fit_view(self, table):
        # Given
        with_header = table._view.height()
        # When
        table.show_header = False
        # Then
        assert table._view.height() < with_header


class TestTableDecoration:
    @pytest.mark.parametrize("name", ["header", "footer"])
    def test_band_rows(self, table, name):
        # When
        band = getattr(table, f"_{name}_band")
        # Then
        assert getattr(table, f"{name}_row") is None
        assert not band.isVisibleTo(table)
        # When
        setattr(table, f"{name}_row", ("a", DSTableCell("b", DSLabelStyle.body_strong)))
        # Then
        assert getattr(table, f"{name}_row")[0] == "a"
        assert band.isVisibleTo(table)
        # When
        setattr(table, f"{name}_row", None)
        # Then
        assert getattr(table, f"{name}_row") is None
        assert not band.isVisibleTo(table)

    @pytest.mark.parametrize("name", ["header", "footer"])
    def test_custom_slots(self, table, name):
        # Given
        slot = getattr(table, f"_{name}_slot")
        widget = QLabel("custom")
        # When / Then
        assert getattr(table, f"custom_{name}") is None
        assert not slot.isVisibleTo(table)
        # When
        setattr(table, f"custom_{name}", widget)
        # Then
        assert getattr(table, f"custom_{name}") is widget
        assert slot.isVisibleTo(table)
        # When
        setattr(table, f"custom_{name}", None)
        # Then
        assert getattr(table, f"custom_{name}") is None
        assert not slot.isVisibleTo(table)


class TestTableHover:
    def test_hover_row_follows_entered_index_and_resets(self, table):
        # When
        table._on_hover(table._model.index(2, 0))
        # Then
        assert table._delegate.hover_row == 2
        # When
        table._on_hover(QModelIndex())
        # Then
        assert table._delegate.hover_row == -1

    def test_set_rows_resets_hover(self, table):
        # Given
        table._on_hover(table._model.index(2, 0))
        # When
        table.set_rows(rows(3))
        # Then
        assert table._delegate.hover_row == -1


class TestTablePalette:
    def test_set_palette_reaches_model_delegate_and_view(self, table):
        # Given
        custom = replace(DSPalette(), canvas=QColor("#112233"))
        # When
        table.set_palette(custom)
        # Then
        assert table._model.palette == custom
        assert table._delegate.palette == custom
        assert table.palette == custom


class TestTableIdentifier:
    def test_identifier_names_view_header_bands_and_slots(self, add):
        # When
        orders = add(identified_table("orders"))
        # Then
        assert orders.objectName() == "orders"
        assert orders.findChild(QTableView, "orders.table") is not None
        assert orders.findChild(QHeaderView, "orders.header") is not None
        assert orders.findChild(QWidget, "orders.header_row") is not None
        assert orders.findChild(QWidget, "orders.footer_row") is not None
        assert orders.findChild(QWidget, "orders.custom_header") is not None
        assert orders.findChild(QWidget, "orders.custom_footer") is not None

    def test_badge_cells_are_named_by_row_and_column_key(self, add):
        # When
        orders = add(identified_table("orders"))
        # Then
        assert orders.findChild(DSBadge, "orders.cell.0.status").text == "Paid"
        assert orders.findChild(DSBadge, "orders.cell.1.status").text == "Late"

    def test_rows_set_later_are_named(self, add):
        # Given
        orders = add(DSTable(TABLE_COLUMNS, identifier="orders"))
        # When
        orders.set_rows(TABLE_ROWS)
        # Then
        assert orders.findChild(DSBadge, "orders.cell.1.status") is not None

    def test_set_identifier_none_clears_the_parts(self, add):
        # Given
        orders = add(identified_table("orders"))
        # When
        orders.set_identifier(None)
        # Then
        assert orders.findChild(QTableView, "orders.table") is None
        assert orders.findChild(DSBadge, "orders.cell.0.status") is None

    def test_cell_rect_locates_the_cell_to_click_by_key(self, add):
        # Given
        orders = add(identified_table("orders"))
        orders.resize(400, 300)
        orders.show()
        view = orders.findChild(QTableView, "orders.table")
        # When
        rect = orders.cell_rect(1, "order")
        # Then
        assert rect != QRect()
        assert view.indexAt(rect.center()) == orders.cell_index(1, "order")
        assert orders.cell_index(1, "order").data() == "#2"

    def test_cell_rect_accepts_the_position_of_an_unkeyed_column(self, add):
        # Given
        orders = add(DSTable([DSTableColumn("A"), DSTableColumn("B")]))
        orders.set_rows([("a1", "b1")])
        # When / Then
        assert orders.cell_index(0, 1).data() == "b1"

    def test_header_rect_locates_the_header_to_click_by_key(self, add):
        # Given
        orders = add(identified_table("orders"))
        orders.resize(400, 300)
        orders.show()
        header = orders._view.horizontalHeader()
        # When
        rect = orders.header_rect("status")
        # Then
        assert header.logicalIndexAt(rect.center()) == 1
        assert header.logicalIndexAt(orders.header_rect("order").center()) == 0
        assert rect.height() == header.height()

    def test_header_rect_is_empty_when_the_header_is_hidden(self, add):
        # Given
        orders = add(identified_table("orders"))
        orders.show_header = False
        # When / Then
        assert orders.header_rect("order").isEmpty()

    def test_header_rect_of_unknown_column_raises(self, add):
        # Given
        orders = add(identified_table("orders"))
        # When / Then
        with pytest.raises(ValueError):
            orders.header_rect("missing")

    def test_cell_index_of_unknown_row_or_column_raises(self, add):
        # Given
        orders = add(identified_table("orders"))
        # When / Then
        with pytest.raises(ValueError):
            orders.cell_index(5, "order")
        with pytest.raises(ValueError):
            orders.cell_index(0, "missing")

    def test_duplicate_column_keys_raise(self):
        # When / Then
        with pytest.raises(ValueError):
            DSTable([DSTableColumn("A", key="x"), DSTableColumn("B", key="x")])

    def test_colliding_column_keys_raise_with_identifier(self):
        # When / Then
        with pytest.raises(ValueError):
            DSTable(
                [DSTableColumn("A", key="A b"), DSTableColumn("B", key="a_b")],
                identifier="orders",
            )
