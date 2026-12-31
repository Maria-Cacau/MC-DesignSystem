"""Scenarios of the table sections (DSTable.set_sections, components/tables/_internal/sections.py):

TestTableSections:
- Sections and bands become the content of one table
- Set rows goes back to a plain table
- Text has one line per header and per row
- Header cells give the section text in the first column only
- Show header repeats the column titles in each section
- Set rows keeps the margins set by the caller
- Duplicate section keys are rejected
- Invalid row keeps the current content
- Update row moves the cards below it
- Rows keep their keys when the titles are toggled
- Rows are found by position and by key across the sections
- Highlight and hover skip the headers
- Empty table has no cards

TestTableSectionCards:
- Section rect covers the header and the rows
- Cards are separated by the gap
- Cards have the page between them
- Only the visible sections are painted
- Fixed height scrolls the cards

TestTableSectionHeader:
- Section cell of the app replaces the header
- Section cell size sets the header height
- Section cell none restores the header
- Section cell without text uses the section texts
- Changing the header keeps the updated rows
- Header fills the width past the last column
- Column titles fill the width past the last column
- Error in the section cell releases the painter
- Long header texts stay inside the header

TestTableSectionLimits:
- Bands slots and factories are rejected
- Widget cells work inside sections
- Wrapped text grows its row

TestTableSectionLiveCell:
- Button of a row inside a section receives the click
- Section header under the mouse shows no view
"""

import pytest
from PyQt6.QtCore import QModelIndex, QRect, QSize, Qt
from PyQt6.QtGui import QColor, QPaintEvent, QPalette
from PyQt6.QtWidgets import QApplication, QLabel, QPushButton, QWidget

from mc_designsystem.components import (
    DSCellKind,
    DSSizeMode,
    DSTable,
    DSTableBadge,
    DSTableBand,
    DSTableColumn,
    DSTableRow,
    DSTableSection,
    DSViewCell,
)
from mc_designsystem.components.tables._internal import metrics
from mc_designsystem.components.tables._internal.sections import SECTION_GAP
from mc_designsystem.tokens import DSPalette, DSStatusType
from tests.support.values import BLUE


def sections() -> list:
    return [
        DSTableBand("day", "01/12/2026", "2 orders"),
        DSTableSection(
            "a", "#1", [("3", "Cake"), ("1", "Candy")], DSTableBadge("Courier"), "555"
        ),
        DSTableSection("b", "#2", [("9", "Truffle")]),
    ]


class HeaderSpy:
    """Section header made from a view, recording the sections it is filled with."""

    def __init__(self, height: int = 50) -> None:
        self.painted = []
        self.cell = DSViewCell(
            lambda: self._view(height), self.bind, lambda value: f"<{value.key}>"
        )

    @staticmethod
    def _view(height: int) -> QWidget:
        view = QWidget()
        view.setMinimumSize(1, height)
        view.sizeHint = lambda: QSize(1, height)
        return view

    def bind(self, view, value) -> None:  # DSViewCell signature
        self.painted.append(value.key)


@pytest.fixture
def make(qtbot):
    def build(content=None, columns=None, show_header=False):
        table = DSTable(
            columns
            or [DSTableColumn("N", width=60), DSTableColumn("Name", stretch=True)]
        )
        qtbot.addWidget(table)
        table.show_header = show_header
        table.set_sections(sections() if content is None else content)
        table.resize(400, table.sizeHint().height())
        table.show()
        QApplication.processEvents()
        return table

    return build


@pytest.fixture
def table(make):
    return make()


class TestTableSections:
    def test_sections_and_bands_become_the_content_of_one_table(self, table):
        # When / Then
        assert [section.key for section in table.sections] == ["day", "a", "b"]
        assert table._model.rows == [["3", "Cake"], ["1", "Candy"], ["9", "Truffle"]]

    def test_set_rows_goes_back_to_a_plain_table(self, table):
        # When
        table.show_header = True
        table.set_rows([("1", "x")])
        # Then
        assert table.sections == ()
        assert table._view.horizontalHeader().isVisibleTo(table)
        assert table.to_text() == "N\tName\n1\tx"
        assert table._view.rowHeight(0) == metrics.row_height()

    def test_text_has_one_line_per_header_and_per_row(self, table):
        # When / Then
        assert table.to_text().splitlines() == [
            "N\tName",
            "01/12/2026 · 2 orders",
            "#1 · Courier · 555",
            "3\tCake",
            "1\tCandy",
            "#2",
            "9\tTruffle",
        ]

    def test_header_cells_give_the_section_text_in_the_first_column_only(self, table):
        # Given
        model = table._model
        # When
        texts = [model.data(model.index(1, column)) for column in (0, 1)]
        # Then
        assert texts == ["#1 · Courier · 555", ""]

    def test_show_header_repeats_the_column_titles_in_each_section(self, make):
        # Given
        table = make(show_header=True)
        model = table._model
        # When
        texts = [model.data(model.index(row, 1)) for row in range(model.rowCount())]
        # Then
        assert texts == ["", "", "NAME", "Cake", "Candy", "", "NAME", "Truffle"]
        assert "NAME" not in table.to_text()
        assert not table._view.horizontalHeader().isVisibleTo(table)
        # When
        table.show_header = False
        # Then
        assert model.rowCount() == 6

    def test_set_rows_keeps_the_margins_set_by_the_caller(self, qtbot):
        # Given
        table = DSTable([DSTableColumn("A")])
        qtbot.addWidget(table)
        table.setContentsMargins(10, 10, 10, 10)
        # When
        table.set_rows([("x",)])
        # Then
        assert table.contentsMargins().left() == 10

    def test_duplicate_section_keys_are_rejected(self, table):
        # Given
        before = table.sections
        # When / Then
        with pytest.raises(ValueError, match="section keys"):
            table.set_sections([DSTableSection("a", "1", [])] * 2)
        assert table.sections == before

    def test_invalid_row_keeps_the_current_content(self, table):
        # Given
        before = table.to_text()
        # When
        with pytest.raises(TypeError):
            table.set_rows([("1", "x"), None])
        # Then
        assert table.to_text() == before

    def test_update_row_moves_the_cards_below_it(self, make):
        # Given
        table = make(columns=[DSTableColumn("N"), DSTableColumn("Name", wrap=True)])
        before = table.section_rect("b").top()
        # When
        table.update_row(0, ("3", "word " * 60))
        QApplication.processEvents()
        # Then
        card = table.section_rect("b")
        assert card.top() > before
        image = table.grab().toImage()
        gap = card.top() - SECTION_GAP // 2
        assert image.pixelColor(200, gap) != DSPalette().surface
        assert image.pixelColor(200, card.bottom() - 10) == DSPalette().surface

    def test_rows_keep_their_keys_when_the_titles_are_toggled(self, make):
        # Given
        table = make([DSTableSection("a", "#1", [DSTableRow(("1", "x"), key="k")])])
        # When
        table.show_header = True
        table.update_row("k", ("2", "y"))
        # Then
        assert "2\ty" in table.to_text()

    def test_rows_are_found_by_position_and_by_key_across_the_sections(self, make):
        # Given
        table = make(
            [
                DSTableSection("a", "#1", [DSTableRow(("1", "x"), key="first")]),
                DSTableSection("b", "#2", [DSTableRow(("2", "y"), key="second")]),
            ]
        )
        # When
        table.update_row("second", ("2", "new"))
        # Then
        index = table.cell_index(1, 1)
        assert table._model.data(index) == "new"
        with pytest.raises(ValueError, match="Unknown row"):
            table.cell_index(2, 0)

    def test_highlight_and_hover_skip_the_headers(self, table):
        # When
        table.set_row_highlight(2, DSStatusType.ERROR)
        # Then
        row = table.cell_index(2, 0).row()
        assert table._model.highlight_at(row, 0) is DSStatusType.ERROR
        # When
        table._on_hover(table._model.index(row, 0))
        assert table._delegate.hover_row == row
        table._on_hover(table._model.index(1, 0))
        # Then
        assert table._delegate.hover_row == -1
        table._on_hover(QModelIndex())

    def test_empty_table_has_no_cards(self, make):
        # When
        table = make([])
        # Then
        assert table.grab().toImage().width() > 0
        assert table.sections == ()


class TestTableSectionCards:
    def test_section_rect_covers_the_header_and_the_rows(self, table):
        # When
        card = table.section_rect("a")
        # Then
        for row in (0, 1):
            assert card.contains(table.cell_rect(row, 0))
        assert not card.intersects(table.cell_rect(2, 0))
        assert card.top() < table.cell_rect(0, 0).top()
        with pytest.raises(ValueError, match="Unknown section"):
            table.section_rect("x")

    def test_cards_are_separated_by_the_gap(self, table):
        # Given
        day, first, second = (table.section_rect(key) for key in ("day", "a", "b"))
        # When / Then
        assert first.top() - day.bottom() - 1 == SECTION_GAP
        assert second.top() - first.bottom() - 1 == SECTION_GAP

    def test_cards_have_the_page_between_them(self, qtbot, table):
        # Given
        page = QWidget()
        qtbot.addWidget(page)
        palette = page.palette()
        palette.setColor(QPalette.ColorRole.Window, BLUE)
        page.setPalette(palette)
        table.setParent(page)
        table.show()
        page.resize(table.size())
        page.show()
        # When
        image = page.grab().toImage()
        # Then
        card = table.section_rect("a").translated(
            table._view.viewport().mapTo(page, table.rect().topLeft())
        )
        assert (
            image.pixelColor(card.center().x(), card.top() - SECTION_GAP // 2) == BLUE
        )
        border = image.pixelColor(card.center().x(), card.top())
        assert border == QColor(DSPalette().border_subtle)
        table.setParent(None)

    def test_only_the_visible_sections_are_painted(self, make):
        # Given
        table = make([DSTableSection(i, f"#{i}", [("1", "x")]) for i in range(500)])
        table.height_mode = DSSizeMode.FIXED
        table.fixed_height = 300
        spy = HeaderSpy()
        # When
        table.section_cell = spy.cell
        table.resize(400, 300)
        table.grab()
        # Then
        assert 0 in spy.painted
        assert max(spy.painted) < 10

    def test_fixed_height_scrolls_the_cards(self, make):
        # Given
        table = make([DSTableSection(i, f"#{i}", [("1", "x")]) for i in range(50)])
        table.height_mode = DSSizeMode.FIXED
        table.fixed_height = 300
        before = table.section_rect(40).top()
        # When
        table._view.verticalScrollBar().setValue(500)
        # Then
        assert table.section_rect(40).top() == before - 500


class TestTableSectionHeader:
    def test_section_cell_of_the_app_replaces_the_header(self, table):
        # Given
        spy = HeaderSpy()
        # When
        table.section_cell = spy.cell
        table.grab()
        # Then
        assert set(spy.painted) == {"day", "a", "b"}
        assert table.to_text().splitlines()[1:3] == ["<day>", "<a>"]

    def test_section_cell_size_sets_the_header_height(self, table):
        # Given
        table.section_cell = HeaderSpy(40).cell
        before = table.section_rect("a").height()
        # When
        table.section_cell = HeaderSpy(90).cell
        # Then
        assert table.section_rect("a").height() == before + 50

    def test_section_cell_none_restores_the_header(self, table):
        # Given
        before = table.grab().toImage()
        table.section_cell = HeaderSpy(90).cell
        # When
        table.section_cell = None
        # Then
        assert table.section_cell is None
        assert table.grab().toImage() == before

    def test_section_cell_without_text_uses_the_section_texts(self, table):
        # Given
        before = table.to_text()
        # When
        table.section_cell = DSViewCell(QWidget, lambda view, value: None)
        # Then
        assert table.to_text() == before

    def test_changing_the_header_keeps_the_updated_rows(self, table):
        # Given
        table.update_row(0, ("3", "New"))
        table.set_row_highlight(1, DSStatusType.ERROR)
        # When
        table.section_cell = HeaderSpy().cell
        table.show_header = True
        # Then
        assert table._model.rows[0] == ["3", "New"]
        row = table.cell_index(1, 0).row()
        assert table._model.highlight_at(row, 0) is DSStatusType.ERROR

    def test_header_fills_the_width_past_the_last_column(self, make):
        # Given
        table = make(
            columns=[DSTableColumn("N", width=60), DSTableColumn("A", width=80)]
        )
        # When
        image = table.grab().toImage()
        # Then
        y = table.section_rect("b").top() + 10
        assert image.pixelColor(350, y) == DSPalette().surface_subtle

    def test_column_titles_fill_the_width_past_the_last_column(self, make):
        # Given
        table = make(
            columns=[DSTableColumn("N", width=60), DSTableColumn("A", width=80)],
            show_header=True,
        )
        # When
        image = table.grab().toImage()
        # Then
        titles = table.cell_rect(0, 0).top() - metrics.header_height() // 2
        assert image.pixelColor(350, titles) == DSPalette().surface_subtle
        assert image.pixelColor(350, titles + metrics.header_height()) == (
            DSPalette().surface
        )

    def test_error_in_the_section_cell_releases_the_painter(self, table, monkeypatch):
        # Given
        painters = []

        def broken_paint(painter, box, value, option):  # cell signature
            painters.append(painter)
            raise RuntimeError

        view = table._view
        table.section_cell = HeaderSpy().cell
        monkeypatch.setattr(table._model.section_cell, "paint", broken_paint)
        monkeypatch.setattr(view, "paintEvent", lambda event: None)
        # When
        with pytest.raises(RuntimeError):
            type(view).paintEvent(view, QPaintEvent(view.viewport().rect()))
        # Then
        assert not painters[0].isActive()

    @pytest.mark.parametrize(
        "section",
        [
            DSTableSection("a", "word " * 40, [], DSTableBadge("Courier")),
            DSTableSection("a", "#1", [], DSTableBadge("Courier"), "word " * 40),
        ],
        ids=["title", "trailing"],
    )
    def test_long_header_texts_stay_inside_the_header(self, make, section):
        # Given
        table = make([section])
        # When
        image = table.grab().toImage()
        # Then
        card = table.section_rect("a")
        assert image.pixelColor(6, card.top() + 8) == DSPalette().surface_subtle
        assert image.pixelColor(394, card.top() + 8) == DSPalette().surface_subtle


class TestTableSectionLimits:
    @pytest.mark.parametrize(
        ("name", "value"),
        [
            ("header_row", ("a",)),
            ("footer_row", ("a",)),
            ("custom_header", None),
            ("custom_footer", None),
        ],
    )
    def test_bands_and_slots_are_rejected(self, table, make, name, value):
        # Given
        part = QLabel("x") if value is None else value
        # When / Then
        with pytest.raises(ValueError, match="Sections"):
            setattr(table, name, part)
        # Given
        plain = make([])
        plain.set_rows([])
        setattr(plain, name, part)
        # When / Then
        with pytest.raises(ValueError, match="Sections"):
            plain.set_sections(sections())

    def test_factories_are_rejected(self, make):
        # Given
        table = make([], [DSTableColumn("Actions", DSCellKind.WIDGET)])
        # When / Then
        with pytest.raises(ValueError, match="Sections"):
            table.set_widget_factory(0, lambda row: QWidget())

    def test_widget_cells_work_inside_sections(self, make):
        # Given
        first, second = QPushButton("A"), QPushButton("B")
        columns = [DSTableColumn("Actions", DSCellKind.WIDGET, key="actions")]
        table = make(
            [
                DSTableSection("a", "#1", [(first,)]),
                DSTableSection("b", "#2", [(second,)]),
            ],
            columns,
        )
        # When
        table.set_identifier("orders")
        # Then
        assert second.isVisible()
        assert second.parentWidget().objectName() == "orders.cell.1.actions"
        # When
        table.show_header = True
        # Then
        assert second.isVisible()

    def test_wrapped_text_grows_its_row(self, make):
        # When
        table = make(
            [DSTableSection("a", "#1", [("word " * 60,), ("x",)])],
            [DSTableColumn("A", wrap=True)],
        )
        # Then
        tall: QRect = table.cell_rect(0, 0)
        assert tall.height() > table.cell_rect(1, 0).height()
        assert table.section_rect("a").contains(table.cell_rect(1, 0))


class TestTableSectionLiveCell:
    @pytest.fixture
    def clicks(self):
        return []

    @pytest.fixture
    def table(self, make, clicks):
        class ActionView(QPushButton):
            def bind(self, value):
                self.setText(value)

        def view():
            button = ActionView()
            button.clicked.connect(lambda: clicks.append(button.text()))
            return button

        return make(
            [
                DSTableSection("a", "#1", [("1", "Cake")]),
                DSTableSection("b", "#2", [("2", "Candy")]),
            ],
            [
                DSTableColumn("N", width=60),
                DSTableColumn(
                    "A", stretch=True, cell=DSViewCell(view, ActionView.bind)
                ),
            ],
        )

    def test_button_of_a_row_inside_a_section_receives_the_click(
        self, table, clicks, qtbot
    ):
        # Given
        index = table.cell_index(1, 1)
        point = table._view.visualRect(index).center()
        # When
        table._view.entered.emit(index)
        target = table._view.viewport().childAt(point)
        qtbot.mouseClick(target, Qt.MouseButton.LeftButton)
        # Then
        assert clicks == ["Candy"]

    def test_section_header_under_the_mouse_shows_no_view(self, table):
        # Given
        table._view.entered.emit(table.cell_index(0, 1))
        # When
        table._view.entered.emit(table._model.index(0, 1))
        # Then
        assert table._delegate.live_cell is None
