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
- Badge cell is painted and gives its text to the model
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

TestTableWidgetFactory:
- Factory creates widgets only for the visible rows
- Factory receives the row index
- Factory widgets sit in cells with the same geometry as given widgets
- Scrolling creates the entered rows and discards the ones past the margin
- Scrolling back recreates the discarded rows
- Rows inside the margin keep their widget
- Fit table inside a scroll area creates only the rows in the scroll viewport
- Fit table follows the scroll area scrolling
- Set rows resets the factory widgets
- Factory none removes the widgets and falls back to given widgets
- Factory column must be a widget column
- Row height and column width follow the first row widget
- Factory widgets are real children visible to the accessibility tree

TestTableUpdateRow:
- Update row changes only that row
- Update row finds the row by its key
- Update row rejects an unknown key
- Duplicate row keys are rejected
- Key equal to another position is not a duplicate
- Table row changes the highlight and a tuple keeps it
- Update row repaints only its cells
- Wider value widens the automatic column
- Longer wrapped text grows the row
- Update row measures only that row
- Update row replaces the widget of the row

TestTableCustomCell:
- None leaves the custom cell empty
- Custom cell paints and gives its text
- Cell without a text function gives the value as text
- Widget column does not take a cell
- Only the visible rows are painted
- Taller cell grows every row
- Automatic column follows the cell size
- One view paints every row
- Two columns with the same cell do not share the view

TestTableLiveCell:
- Hover puts the real view over the cell
- Button of the hovered row receives the click
- Row highlight follows the mouse over the real view
- The real view moves between rows
- The covered cell is not painted
- The real view hides on leave, scroll, resize, another column, an empty cell and new rows
- Update row refreshes the real view
- The real view looks like the painted one

TestTableColumnStyle:
- Column style overrides the kind style
- Bolder column style widens the auto column

TestTableHighlight:
- Row highlight reaches every column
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
- Parts are created on the first use
- Parts keep their order whatever is set first
- Table has no stylesheet

TestTableHover:
- Hover repaints only the rows that changed
- Hover row follows entered index and resets
- Set rows resets hover

TestTablePalette:
- Set palette reaches delegate and view

TestTableIdentifier:
- Identifier names view header bands and slots
- Widget cells are named by row and column key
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
from PyQt6.QtCore import QModelIndex, QRect, QSize, Qt
from PyQt6.QtGui import QColor
from PyQt6.QtTest import QTest
from PyQt6.QtWidgets import (
    QApplication,
    QHeaderView,
    QLabel,
    QProxyStyle,
    QPushButton,
    QScrollArea,
    QStyle,
    QStyleOptionViewItem,
    QTableView,
    QWidget,
)

from mc_designsystem.components import (
    DSCellKind,
    DSLabel,
    DSPalette,
    DSSizeMode,
    DSTable,
    DSTableBadge,
    DSTableCell,
    DSTableColumn,
    DSTableRow,
    DSViewCell,
)
from mc_designsystem.components.tables._internal import metrics
from mc_designsystem.components.tables._internal.painted_cells import DSTextCell
from mc_designsystem.tokens import DSLabelStyle, DSStatusType
from tests.mocks import CallbackRecorderMock, SizedWidgetStub
from tests.support.identifiers import TABLE_COLUMNS, identified_table, table_rows


class _TextMarginStyle(QProxyStyle):
    """Style that insets the item text rect by 3px a side, as the Windows style does for an index editor."""

    def subElementRect(self, element, option, widget=None):
        rect = super().subElementRect(element, option, widget)
        if element == QStyle.SubElement.SE_ItemViewItemText:
            return rect.adjusted(3, 0, -3, 0)
        return rect


class CellSpy:
    """Gives a cell whose view records the values it paints and the buttons clicked."""

    WIDTH = 150

    def __init__(self, height: int = 10) -> None:
        self.height = height
        self.views = []
        self.painted = []
        self.clicked = []
        self.cell = DSViewCell(self._view, _SpyView.bind, text=lambda v: f"<{v}>")

    def _view(self) -> QWidget:
        view = _SpyView(self)
        self.views.append(view)
        return view


class _SpyView(QWidget):
    def __init__(self, spy: CellSpy) -> None:
        super().__init__()
        self.spy = spy
        self.value = None
        self.button = QPushButton("Go", self)
        self.button.clicked.connect(lambda: spy.clicked.append(self.value))

    def bind(self, value) -> None:
        self.value = value

    def sizeHint(self) -> QSize:
        return QSize(CellSpy.WIDTH, self.spy.height)

    def paintEvent(self, event) -> None:
        self.spy.painted.append(self.value)


def columns():
    return [DSTableColumn("N"), DSTableColumn("Name", stretch=True)]


def rows(count=6):
    return [(f"#{i}", f"Row {i}") for i in range(count)]


@pytest.fixture
def make(qtbot):
    def build(cols=None, data=None, show=True, identifier=None):
        table = DSTable(cols or columns(), identifier=identifier)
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

    def test_badge_cell_is_painted_and_gives_its_text_to_the_model(self, make):
        # Given
        table = make(
            [DSTableColumn("Status", DSCellKind.BADGE)],
            [(DSTableBadge("Pago", DSStatusType.SUCCESS),)],
        )
        index = table._model.index(0, 0)
        # When / Then
        assert table._view.indexWidget(index) is None
        assert table._model.data(index, Qt.ItemDataRole.DisplayRole) == "Pago"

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
        assert height == 80 + 2 * metrics.CELL_PADDING_V + metrics.ROW_BORDER

    def test_row_height_keeps_the_normal_minimum_for_a_short_widget(self, make):
        # Given
        short = SizedWidgetStub(40, 4)
        table = make([DSTableColumn("Actions", DSCellKind.WIDGET)], [(short,)])
        # When / Then
        assert table._view.verticalHeader().sectionSize(0) == metrics.row_height()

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


class TestTableWidgetFactory:
    @pytest.fixture
    def calls(self):
        return []

    @pytest.fixture
    def factory(self, calls):
        def build(row):
            calls.append(row)
            widget = QPushButton(f"Edit {row}")
            widget.setAccessibleName(f"edit-{row}")
            return widget

        return build

    @pytest.fixture
    def fixed(self, make, factory):
        table = make([DSTableColumn("Actions", DSCellKind.WIDGET)], show=False)
        table.height_mode = DSSizeMode.FIXED
        table.fixed_height = 200
        table.set_widget_factory(0, factory)
        table.set_rows([(None,)] * 200)
        table.resize(400, 300)
        table.show()
        return table

    @pytest.fixture
    def scrolled(self, qtbot, factory):
        table = DSTable([DSTableColumn("Actions", DSCellKind.WIDGET)])
        table.set_widget_factory(0, factory)
        table.set_rows([(None,)] * 200)
        area = QScrollArea()
        area.setWidgetResizable(True)
        area.setWidget(table)
        qtbot.addWidget(area)
        area.resize(400, 300)
        area.show()
        qtbot.waitExposed(area)
        return area, table

    @staticmethod
    def live(table):
        return sorted(r for r, _ in table._cells.widgets)

    @staticmethod
    def visible_rows(table):
        view = table._view
        return range(view.rowAt(0), view.rowAt(view.viewport().height() - 1) + 1)

    def test_factory_creates_widgets_only_for_the_visible_rows(self, fixed):
        # When
        live = self.live(fixed)
        # Then
        assert live == list(self.visible_rows(fixed))
        assert 0 < len(live) < 20

    def test_factory_receives_the_row_index(self, fixed, calls):
        # Then
        assert calls == [0, *self.live(fixed)]
        assert fixed._cells.widgets[(2, 0)].text() == "Edit 2"

    def test_factory_widgets_sit_in_cells_with_the_same_geometry_as_given_widgets(
        self, make, fixed
    ):
        # Given
        given = make(
            [DSTableColumn("Actions", DSCellKind.WIDGET)],
            [(QPushButton("Edit 0"),)] * 3,
        )
        # When
        widget = fixed._cells.widgets[(1, 0)]
        reference = given._cells.widgets[(1, 0)]
        # Then
        assert widget.parentWidget().size().height() == given._view.rowHeight(1)
        assert widget.parentWidget().size().width() == fixed.column_widths()[0]
        assert widget.geometry().left() == reference.geometry().left()
        assert widget.geometry().height() == reference.geometry().height()

    def test_scrolling_creates_the_entered_rows_and_discards_the_ones_past_the_margin(
        self, fixed, qtbot
    ):
        # Given
        before = self.live(fixed)
        old = fixed._cells.widgets[(0, 0)]
        # When
        fixed._view.verticalScrollBar().setValue(60 * fixed._view.rowHeight(0))
        qtbot.waitUntil(lambda: 0 not in self.live(fixed))
        # Then
        live = self.live(fixed)
        assert set(self.visible_rows(fixed)) <= set(live)
        assert not set(before) & set(live)
        qtbot.waitUntil(lambda: sip.isdeleted(old))

    def test_scrolling_back_recreates_the_discarded_rows(self, fixed, qtbot):
        # Given
        bar = fixed._view.verticalScrollBar()
        bar.setValue(bar.maximum())
        qtbot.waitUntil(lambda: 0 not in self.live(fixed))
        # When
        bar.setValue(0)
        qtbot.waitUntil(lambda: 0 in self.live(fixed))
        # Then
        assert fixed._cells.widgets[(0, 0)].isVisible()

    def test_rows_inside_the_margin_keep_their_widget(self, fixed, qtbot):
        # Given
        kept = fixed._cells.widgets[(0, 0)]
        row_height = fixed._view.rowHeight(0)
        # When
        fixed._view.verticalScrollBar().setValue(2 * row_height)
        qtbot.waitUntil(lambda: 5 in self.live(fixed))
        # Then
        assert fixed._cells.widgets[(0, 0)] is kept

    def test_fit_table_inside_a_scroll_area_creates_only_the_rows_in_the_scroll_viewport(
        self, scrolled
    ):
        # Given
        area, table = scrolled
        # When
        live = self.live(table)
        # Then
        assert len(table._view.model().rows) == 200
        assert 0 < len(live) < 20
        assert table.height() > area.viewport().height()

    def test_fit_table_follows_the_scroll_area_scrolling(self, scrolled, qtbot):
        # Given
        area, table = scrolled
        # When
        area.verticalScrollBar().setValue(area.verticalScrollBar().maximum())
        qtbot.waitUntil(lambda: 199 in self.live(table))
        # Then
        live = self.live(table)
        assert 0 not in live
        assert 199 in live
        assert len(live) < 30

    def test_set_rows_resets_the_factory_widgets(self, fixed, qtbot):
        # Given
        old = fixed._cells.widgets[(0, 0)]
        # When
        fixed.set_rows([(None,)] * 3)
        # Then
        assert self.live(fixed) == [0, 1, 2]
        assert fixed._cells.widgets[(0, 0)] is not old
        qtbot.waitUntil(lambda: sip.isdeleted(old))

    def test_factory_none_removes_the_widgets_and_falls_back_to_given_widgets(
        self, fixed, qtbot
    ):
        # Given
        old = fixed._cells.widgets[(0, 0)]
        # When
        fixed.set_widget_factory(0, None)
        # Then
        assert self.live(fixed) == []
        qtbot.waitUntil(lambda: sip.isdeleted(old))
        # When
        button = QPushButton("Given")
        fixed.set_rows([(button,)])
        # Then
        assert fixed._cells.widgets[(0, 0)] is button

    def test_factory_column_must_be_a_widget_column(self, make):
        # Given
        table = make()
        # When / Then
        with pytest.raises(ValueError, match="WIDGET"):
            table.set_widget_factory(0, lambda row: QWidget())

    def test_row_height_and_column_width_follow_the_first_row_widget(self, make):
        # Given
        table = make(
            [DSTableColumn("Actions", DSCellKind.WIDGET)], [(None,)] * 3, show=False
        )
        table.set_widget_factory(0, lambda row: SizedWidgetStub(220, 80))
        table.set_rows([(None,)] * 3)
        # When
        table.resize(600, 300)
        table.show()
        # Then
        extra = 2 * metrics.CELL_PADDING_V + metrics.ROW_BORDER
        assert table._view.verticalHeader().sectionSize(2) == 80 + extra
        assert table.column_widths()[0] >= 220

    def test_factory_widgets_are_real_children_visible_to_the_accessibility_tree(
        self, fixed
    ):
        # When
        widget = fixed._cells.widgets[(0, 0)]
        # Then
        assert widget.isVisible()
        assert widget.accessibleName() == "edit-0"
        assert widget in fixed.findChildren(QPushButton)


class TestTableUpdateRow:
    def test_update_row_changes_only_that_row(self, table):
        # When
        table.update_row(1, ("#9", "New"))
        # Then
        assert table.to_text().splitlines()[1:4] == [
            "#0\tRow 0",
            "#9\tNew",
            "#2\tRow 2",
        ]

    def test_update_row_finds_the_row_by_its_key(self, make):
        # Given
        table = make(data=[DSTableRow(row, key=row[0]) for row in rows(3)])
        # When
        table.update_row("#2", ("#2", "New"))
        # Then
        assert table.to_text().splitlines()[3] == "#2\tNew"

    def test_update_row_rejects_an_unknown_key(self, table):
        # When / Then
        with pytest.raises(ValueError, match="Unknown row"):
            table.update_row("x", ("a", "b"))

    def test_duplicate_row_keys_are_rejected(self, table):
        # When / Then
        with pytest.raises(ValueError, match="Duplicate row keys"):
            table.set_rows([DSTableRow(("a", "b"), key=1)] * 2)
        # Then
        assert table._model.rowCount() == 6

    def test_key_equal_to_another_position_is_not_a_duplicate(self, table):
        # Given
        table.set_rows([DSTableRow(("a", "b"), key=1), ("c", "d")])
        # When
        table.update_row(1, ("new", "b"))
        # Then
        assert table.to_text().splitlines()[1:] == ["new\tb", "c\td"]

    def test_table_row_changes_the_highlight_and_a_tuple_keeps_it(self, table):
        # When
        table.update_row(1, DSTableRow(("a", "b"), DSStatusType.ERROR))
        # Then
        assert table._model.highlight_at(1, 0) is DSStatusType.ERROR
        # When
        table.update_row(1, ("c", "d"))
        # Then
        assert table._model.highlight_at(1, 0) is DSStatusType.ERROR

    def test_update_row_repaints_only_its_cells(self, make, qtbot):
        # Given
        spy = CellSpy()
        table = make(
            [DSTableColumn("A", width=200, cell=spy.cell)], [(i,) for i in range(6)]
        )
        qtbot.waitUntil(lambda: bool(spy.painted))
        QApplication.processEvents()
        spy.painted.clear()
        # When
        table.update_row(3, ("new",))
        qtbot.waitUntil(lambda: bool(spy.painted))
        # Then
        assert spy.painted == ["new"]

    def test_wider_value_widens_the_automatic_column(self, make):
        # Given
        table = make(
            [DSTableColumn("A"), DSTableColumn("B", stretch=True)], [("x", "y")]
        )
        before = table.column_widths()[0]
        # When
        table.update_row(0, ("a much longer value", "y"))
        # Then
        assert table.column_widths()[0] > before

    def test_longer_wrapped_text_grows_the_row(self, make):
        # Given
        table = make([DSTableColumn("A", wrap=True)], [("x",)])
        before = table._view.rowHeight(0)
        # When
        table.update_row(0, ("word " * 60,))
        # Then
        assert table._view.rowHeight(0) > before
        assert table._view.height() > before

    def test_update_row_measures_only_that_row(self, make, monkeypatch):
        # Given
        table = make([DSTableColumn("A", wrap=True)], [("x",)] * 50)
        measured = []
        monkeypatch.setattr(
            DSTextCell,
            "wrapped_height",
            lambda self, value, width: measured.append(value) or 20,
        )
        # When
        table.update_row(3, ("new",))
        # Then
        assert measured == ["new"]

    def test_update_row_replaces_the_widget_of_the_row(self, make, qtbot):
        # Given
        old, new = QPushButton("Old"), QPushButton("New")
        table = make(
            [DSTableColumn("A"), DSTableColumn("B", DSCellKind.WIDGET)], [("x", old)]
        )
        # When
        table.update_row(0, ("y", old))
        # Then
        assert old.isVisible()
        # When
        table.update_row(0, ("y", new))
        # Then
        assert new.isVisible()
        qtbot.waitUntil(lambda: sip.isdeleted(old))


class TestTableCustomCell:
    def test_none_leaves_the_custom_cell_empty(self, make):
        # Given
        percent = DSViewCell(
            QLabel,
            bind=lambda view, value: view.setNum(value),
            text=lambda value: f"{value:.0f}%",
        )
        # When
        table = make(
            [DSTableColumn("A"), DSTableColumn("B", cell=percent)],
            [("a", 10), ("b", None)],
        )
        # Then
        assert table.to_text() == "A\tB\na\t10%\nb\t"
        assert table.cell_index(1, 1).data() == ""

    def test_custom_cell_paints_and_gives_its_text(self, make, qtbot):
        # Given
        spy = CellSpy()
        # When
        table = make([DSTableColumn("A", cell=spy.cell)], [(1,), (2,)])
        qtbot.waitUntil(lambda: bool(spy.painted))
        # Then
        assert sorted(set(spy.painted)) == [1, 2]
        assert table.to_text() == "A\n<1>\n<2>"
        index = table._model.index(0, 0)
        assert table._model.data(index, Qt.ItemDataRole.DisplayRole) == "<1>"

    def test_widget_column_does_not_take_a_cell(self):
        # When / Then
        with pytest.raises(ValueError, match="WIDGET"):
            DSTable([DSTableColumn("A", DSCellKind.WIDGET, cell=CellSpy().cell)])

    def test_only_the_visible_rows_are_painted(self, make, qtbot):
        # Given
        spy = CellSpy()
        table = make([DSTableColumn("A", width=200, cell=spy.cell)], show=False)
        table.height_mode = DSSizeMode.FIXED
        table.fixed_height = 200
        table.set_rows([(i,) for i in range(5000)])
        # When
        table.resize(300, 250)
        table.show()
        qtbot.waitUntil(lambda: bool(spy.painted))
        # Then
        assert max(spy.painted) < 10

    def test_taller_cell_grows_every_row(self, make):
        # Given
        spy = CellSpy(height=60)
        # When
        table = make([DSTableColumn("A", cell=spy.cell)], [(1,), (2,)])
        # Then
        expected = 60 + 2 * metrics.CELL_PADDING_V + metrics.ROW_BORDER
        assert [table._view.rowHeight(row) for row in (0, 1)] == [expected] * 2

    def test_automatic_column_follows_the_cell_size(self, make):
        # When
        table = make(
            [DSTableColumn("A", cell=CellSpy().cell), DSTableColumn("B", stretch=True)],
            [(1, "x")],
        )
        # Then
        assert table.column_widths()[0] >= CellSpy.WIDTH

    def test_cell_without_a_text_function_gives_the_value_as_text(self, make):
        # When
        table = make(
            [DSTableColumn("A", cell=DSViewCell(QLabel, QLabel.setNum))], [(7,)]
        )
        # Then
        assert table.to_text() == "A\n7"

    def test_one_view_paints_every_row(self, make, qtbot):
        # Given
        spy = CellSpy()
        # When
        make([DSTableColumn("A", cell=spy.cell)], [(i,) for i in range(6)])
        qtbot.waitUntil(lambda: set(spy.painted) == set(range(6)))
        # Then
        assert len(spy.views) == 1

    def test_two_columns_with_the_same_cell_do_not_share_the_view(self, make):
        # Given
        spy = CellSpy()
        # When
        make(
            [DSTableColumn("A", cell=spy.cell), DSTableColumn("B", cell=spy.cell)],
            [(1, 2)],
        )
        # Then
        assert len(spy.views) == 2


class TestTableLiveCell:
    @staticmethod
    def hover(table, row, column=0):
        table._view.entered.emit(table._model.index(row, column))

    @pytest.fixture
    def spied(self, make):
        spy = CellSpy()
        table = make(
            [DSTableColumn("A", key="a", cell=spy.cell), DSTableColumn("B")],
            [("one", "x"), ("two", "y"), (None, "z")],
            identifier="orders",
        )
        return table, spy

    def test_hover_puts_the_real_view_over_the_cell(self, spied):
        # Given
        table, spy = spied
        # When
        self.hover(table, 1)
        # Then
        live = spy.views[-1]
        assert live.isVisible()
        assert live.value == "two"
        assert live.geometry() == metrics.cell_content_rect(table.cell_rect(1, "a"), 0)
        assert live.objectName() == "orders.cell.1.a"

    def test_button_of_the_hovered_row_receives_the_click(self, spied, qtbot):
        # Given
        table, spy = spied
        self.hover(table, 0)
        self.hover(table, 1)
        # When
        qtbot.mouseClick(spy.views[-1].button, Qt.MouseButton.LeftButton)
        # Then
        assert spy.clicked == ["two"]

    def test_row_highlight_follows_the_mouse_over_the_real_view(self, spied):
        # Given
        table, _ = spied
        viewport, window = table._view.viewport(), table.windowHandle()
        # When / Then
        for row in (0, 1):
            center = table.cell_rect(row, "a").center()
            QTest.mouseMove(window, viewport.mapTo(table, center))
            QApplication.processEvents()
            assert table._delegate.hover_row == row
            assert table._delegate.live_cell == (row, 0)

    def test_the_real_view_moves_between_rows(self, spied):
        # Given
        table, spy = spied
        # When
        self.hover(table, 0)
        self.hover(table, 1)
        # Then
        assert len(spy.views) == 2

    def test_the_covered_cell_is_not_painted(self, spied, qtbot):
        # Given
        table, spy = spied
        self.hover(table, 1)
        QApplication.processEvents()
        painting = spy.views[0]
        painting.bind("untouched")
        # When
        table._view.update_row(1)
        QApplication.processEvents()
        # Then
        assert painting.value == "untouched"

    @pytest.mark.parametrize(
        "leave",
        [
            lambda table: table._view.left.emit(),
            lambda table: table._view.scrolled.emit(),
            lambda table: table.resize(table.width() + 50, table.height()),
            lambda table: table._view.entered.emit(table._model.index(1, 1)),
            lambda table: table._view.entered.emit(table._model.index(2, 0)),
            lambda table: table.set_rows([("new", "x")]),
            lambda table: table.update_row(1, (None, "y")),
        ],
        ids=["left", "scroll", "resize", "other-column", "empty", "rows", "emptied"],
    )
    def test_the_real_view_hides(self, spied, leave):
        # Given
        table, spy = spied
        self.hover(table, 1)
        # When
        leave(table)
        QApplication.processEvents()
        # Then
        assert not spy.views[-1].isVisible()
        assert table._delegate.live_cell is None

    def test_update_row_refreshes_the_real_view(self, spied):
        # Given
        table, spy = spied
        self.hover(table, 1)
        # When
        table.update_row(1, ("changed", "y"))
        # Then
        assert spy.views[-1].isVisible()
        assert spy.views[-1].value == "changed"

    def test_the_real_view_looks_like_the_painted_one(self, make):
        # Given
        def bind(view, value):
            view.setText(value)

        cell = DSViewCell(lambda: DSLabel("", DSLabelStyle.body_strong), bind)
        table = make([DSTableColumn("A", cell=cell)], [("one",), ("two",)])
        before = table.grab().toImage()
        # When
        self.hover(table, 0)
        # Then
        table._delegate.hover_row = -1
        assert table.grab().toImage() == before


class TestTableColumnStyle:
    def test_column_style_overrides_the_kind_style(self, make):
        # Given
        kind = make([DSTableColumn("A", DSCellKind.MONO)], [("x",)])
        # When
        styled = make(
            [DSTableColumn("A", DSCellKind.MONO, style=DSLabelStyle.body_strong)],
            [("x",)],
        )
        # Then
        assert kind._delegate._cells[0].style is DSLabelStyle.mono
        assert styled._delegate._cells[0].style is DSLabelStyle.body_strong

    def test_bolder_column_style_widens_the_auto_column(self, make):
        # Given
        text = "Wide wide wide wide"
        plain = make([DSTableColumn("A")], [(text,)])
        # When
        bold = make([DSTableColumn("A", style=DSLabelStyle.body_strong)], [(text,)])
        # Then
        assert bold._sizing.content_widths[0] > plain._sizing.content_widths[0]


class TestTableHighlight:
    def test_row_highlight_reaches_every_column(self, table):
        # When
        table.set_row_highlight(1, DSStatusType.ERROR)
        # Then
        assert table._model.highlight_at(1, 0) is DSStatusType.ERROR
        assert table._model.highlight_at(1, 1) is DSStatusType.ERROR
        assert table._model.highlight_at(0, 0) is None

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
        setattr(table, f"{name}_row", ("a", DSTableCell("b", DSLabelStyle.body_strong)))
        # Then
        band = getattr(table, f"_{name}_band")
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
        widget = QLabel("custom")
        # When
        setattr(table, f"custom_{name}", widget)
        # Then
        slot = getattr(table, f"_{name}_slot")
        assert getattr(table, f"custom_{name}") is widget
        assert slot.isVisibleTo(table)
        # When
        setattr(table, f"custom_{name}", None)
        # Then
        assert getattr(table, f"custom_{name}") is None
        assert not slot.isVisibleTo(table)

    def test_parts_are_created_on_the_first_use(self, table):
        # Given
        before = len(table.findChildren(QWidget))
        # When
        table.header_row = table.footer_row = None
        table.custom_header = table.custom_footer = None
        # Then
        assert table.header_row is None
        assert table.footer_row is None
        assert table.custom_header is None
        assert table.custom_footer is None
        assert len(table.findChildren(QWidget)) == before

    def test_parts_keep_their_order_whatever_is_set_first(self, table):
        # When
        table.custom_footer = QLabel("custom footer")
        table.footer_row = ("a",)
        table.header_row = ("b",)
        table.custom_header = QLabel("custom header")
        # Then
        layout = table.layout()
        parts = [layout.itemAt(i).widget() for i in range(layout.count())]
        assert parts == [
            table._header_slot,
            table._header_band,
            table._view,
            table._footer_band,
            table._footer_slot,
        ]

    def test_table_has_no_stylesheet(self, table):
        # Given
        table.header_row = table.footer_row = ("a",)
        table.custom_header = QLabel("custom")
        # When
        sheets = [w.styleSheet() for w in (table._view, table._header_slot)]
        sheets += [table.styleSheet(), table._view.horizontalHeader().styleSheet()]
        # Then
        assert sheets == ["", "", "", ""]


class TestTableHover:
    def test_hover_repaints_only_the_rows_that_changed(self, table, monkeypatch):
        # Given
        updated = []
        monkeypatch.setattr(table._view, "update_row", updated.append)
        # When
        table._on_hover(table._model.index(0, 0))
        table._on_hover(table._model.index(2, 0))
        table._on_hover(QModelIndex())
        # Then
        assert updated == [0, 0, 2, 2]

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
    def test_set_palette_reaches_delegate_and_view(self, table):
        # Given
        custom = replace(DSPalette(), canvas=QColor("#112233"))
        # When
        table.set_palette(custom)
        # Then
        assert table._delegate.palette == custom
        assert table._view.palette == custom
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

    def test_widget_cells_are_named_by_row_and_column_key(self, add):
        # When
        orders = add(identified_table("orders"))
        # Then
        for row, text in ((0, "Paid"), (1, "Late")):
            cell = orders.findChild(QWidget, f"orders.cell.{row}.actions")
            assert cell.findChild(QLabel).text() == text

    def test_rows_set_later_are_named(self, add):
        # Given
        orders = add(DSTable(TABLE_COLUMNS, identifier="orders"))
        # When
        orders.set_rows(table_rows())
        # Then
        assert orders.findChild(QWidget, "orders.cell.1.actions") is not None

    def test_set_identifier_none_clears_the_parts(self, add):
        # Given
        orders = add(identified_table("orders"))
        # When
        orders.set_identifier(None)
        # Then
        assert orders.findChild(QTableView, "orders.table") is None
        assert orders.findChild(QWidget, "orders.cell.0.actions") is None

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
        rect = orders.header_rect("actions")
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
