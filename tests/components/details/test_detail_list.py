"""Scenarios of DSDetailList (components/details/detail_list.py):

TestDSDetailList
- Empty list without title has zero height
- Height is rows times 20 plus the 4 px gaps
- Title adds its block to the height
- Title setter shows and hides the title
- Label width setter moves the value column
- Row rect stacks the rows with a 4 px gap
- Row rect starts below the title
- Row rect out of range raises
- Set rows replaces the rows and updates the height

TestDSDetailListPainting
- Success status paints the icon in the success color
- Error status paints the icon in the error color
- Row without status paints no icon
- Any status shifts every label by the icon slot
- Status row label uses the text color and the others the muted color
- Mono value uses the mono font family
- Muted value uses the muted text color
- Long label is elided inside the label column

TestDSDetailListIdentifier
- Identifier names the root
- Set identifier none clears the name
"""

import pytest
from PyQt6.QtCore import QRect, Qt
from PyQt6.QtGui import QColor, QFontMetrics
from PyQt6.QtWidgets import QWidget

from mc_designsystem.components import DSDetailList, DSDetailRow
from mc_designsystem.tokens import DSIconSize, DSLabelStyle, DSPalette, DSStatusType
from tests.support.details import region_bounds, render

ROW_HEIGHT = 20
GAP = 4
ICON_SLOT = int(DSIconSize.SM) + 8
ICON_TOLERANCE = (
    16  # diagonal icon strokes are antialiased and rarely reach the pure color
)
BLUE = QColor(0, 0, 255)
GREEN = QColor(0, 160, 0)
PALETTE = DSPalette(text=BLUE, text_muted=GREEN)
ROWS = [DSDetailRow("Telefone", "11 98359-6878"), DSDetailRow("CEP", "01001-000")]


@pytest.fixture
def make(qtbot):
    def build(rows=ROWS, **kwargs):
        details = DSDetailList(rows, **kwargs)
        qtbot.addWidget(details)
        return details

    return build


def title_block() -> int:
    font = DSLabelStyle.overline.text_style.to_qfont()
    return QFontMetrics(font).height() + 8


def column(details: DSDetailList, index: int, start: int, end: int) -> QRect:
    rect = details.row_rect(index)
    return QRect(start, rect.top(), end - start, rect.height())


class TestDSDetailList:
    def test_empty_list_without_title_has_zero_height(self, make):
        # Given
        details = make([])
        # When
        height = details.sizeHint().height()
        # Then
        assert height == 0
        assert details.minimumSizeHint().height() == 0

    @pytest.mark.parametrize(
        ("count", "expected"),
        [(1, ROW_HEIGHT), (2, 2 * ROW_HEIGHT + GAP), (3, 3 * ROW_HEIGHT + 2 * GAP)],
    )
    def test_height_is_rows_times_20_plus_the_gaps(self, make, count, expected):
        # Given
        rows = [DSDetailRow(f"Item {i}", "x") for i in range(count)]
        details = make(rows)
        # When
        height = details.sizeHint().height()
        # Then
        assert height == expected
        assert details.minimumSizeHint().height() == expected

    def test_title_adds_its_block_to_the_height(self, make):
        # Given
        without = make(ROWS)
        with_title = make(ROWS, title="Dados enviados")
        # When
        difference = with_title.sizeHint().height() - without.sizeHint().height()
        # Then
        assert difference == title_block()
        assert difference > 0

    def test_title_alone_has_the_title_block_height(self, make):
        # Given
        details = make([], title="Dados enviados")
        # When
        height = details.sizeHint().height()
        # Then
        assert height == title_block()

    def test_title_setter_shows_and_hides_the_title(self, make):
        # Given
        details = make(ROWS)
        plain = details.sizeHint().height()
        # When
        details.title = "Dados enviados"
        shown = details.sizeHint().height()
        details.title = None
        hidden = details.sizeHint().height()
        # Then
        assert details.title is None
        assert shown == plain + title_block()
        assert hidden == plain

    def test_label_width_setter_moves_the_value_column(self, make):
        # Given
        details = make([DSDetailRow("", "Mm")], palette=PALETTE)
        details.label_width = 100
        near = region_bounds(render(details), column(details, 0, 0, 400), BLUE)
        # When
        details.label_width = 200
        far = region_bounds(render(details), column(details, 0, 0, 400), BLUE)
        # Then
        assert details.label_width == 200
        assert near is not None
        assert far is not None
        assert 100 <= near[0] <= 103
        assert 200 <= far[0] <= 203

    def test_label_width_setter_changes_the_size_hint(self, make):
        # Given
        details = make(ROWS)
        before = details.sizeHint().width()
        # When
        details.label_width = details.label_width + 40
        # Then
        assert details.sizeHint().width() == before + 40

    def test_row_rect_stacks_the_rows_with_a_4_px_gap(self, make):
        # Given
        details = make(ROWS + [DSDetailRow("Nome", "Maria")])
        details.resize(300, details.sizeHint().height())
        # When
        rects = [details.row_rect(i) for i in range(3)]
        # Then
        assert [rect.top() for rect in rects] == [0, 24, 48]
        assert all(rect.height() == ROW_HEIGHT for rect in rects)
        assert all(rect.width() == 300 for rect in rects)

    def test_row_rect_starts_below_the_title(self, make):
        # Given
        details = make(ROWS, title="Dados enviados")
        # When
        first = details.row_rect(0)
        second = details.row_rect(1)
        # Then
        assert first.top() == title_block()
        assert second.top() == title_block() + ROW_HEIGHT + GAP

    @pytest.mark.parametrize("index", [-1, 2, 10])
    def test_row_rect_out_of_range_raises(self, make, index):
        # Given
        details = make(ROWS)
        # When / Then
        with pytest.raises(ValueError, match="Unknown row"):
            details.row_rect(index)

    def test_set_rows_replaces_the_rows_and_updates_the_height(self, make):
        # Given
        details = make(ROWS)
        new_rows = [DSDetailRow(f"Item {i}") for i in range(4)]
        # When
        details.set_rows(new_rows)
        # Then
        assert details.rows == tuple(new_rows)
        assert details.sizeHint().height() == 4 * ROW_HEIGHT + 3 * GAP

    def test_set_rows_to_empty_collapses_the_height(self, make):
        # Given
        details = make(ROWS)
        # When
        details.set_rows([])
        # Then
        assert details.rows == ()
        assert details.sizeHint().height() == 0


class TestDSDetailListPainting:
    def test_success_status_paints_the_icon_in_the_success_color(self, make):
        # Given
        details = make([DSDetailRow("Telefone", "1", DSStatusType.SUCCESS)])
        image = render(details)
        # When
        bounds = region_bounds(
            image,
            column(details, 0, 0, ICON_SLOT),
            DSStatusType.SUCCESS.color,
            ICON_TOLERANCE,
        )
        # Then
        assert bounds is not None

    def test_error_status_paints_the_icon_in_the_error_color(self, make):
        # Given
        details = make([DSDetailRow("CEP", "1", DSStatusType.ERROR)])
        image = render(details)
        # When
        bounds = region_bounds(
            image,
            column(details, 0, 0, ICON_SLOT),
            DSStatusType.ERROR.color,
            ICON_TOLERANCE,
        )
        # Then
        assert bounds is not None

    def test_success_and_error_icons_do_not_share_a_color(self, make):
        # Given
        details = make([DSDetailRow("Telefone", "1", DSStatusType.SUCCESS)])
        image = render(details)
        # When
        bounds = region_bounds(
            image,
            column(details, 0, 0, ICON_SLOT),
            DSStatusType.ERROR.color,
            ICON_TOLERANCE,
        )
        # Then
        assert bounds is None

    def test_row_without_status_paints_no_icon(self, make):
        # Given
        details = make([DSDetailRow("Telefone", "1")], palette=PALETTE)
        image = render(details)
        # When
        success = region_bounds(
            image,
            column(details, 0, 0, ICON_SLOT),
            DSStatusType.SUCCESS.color,
            ICON_TOLERANCE,
        )
        error = region_bounds(
            image,
            column(details, 0, 0, ICON_SLOT),
            DSStatusType.ERROR.color,
            ICON_TOLERANCE,
        )
        # Then
        assert success is None
        assert error is None

    def test_any_status_shifts_every_label_by_the_icon_slot(self, make):
        # Given
        plain = make([DSDetailRow("Telefone"), DSDetailRow("CEP")], palette=PALETTE)
        marked = make(
            [DSDetailRow("Telefone", status=DSStatusType.SUCCESS), DSDetailRow("CEP")],
            palette=PALETTE,
        )
        plain_image = render(plain)
        marked_image = render(marked)
        # When
        plain_left = region_bounds(plain_image, column(plain, 1, 0, 160), GREEN)
        marked_left = region_bounds(marked_image, column(marked, 1, 0, 160), GREEN)
        # Then
        assert plain_left is not None
        assert marked_left is not None
        assert marked_left[0] - plain_left[0] == ICON_SLOT

    def test_status_row_label_uses_the_text_color_and_the_others_the_muted_color(
        self, make
    ):
        # Given
        details = make(
            [DSDetailRow("Telefone", status=DSStatusType.SUCCESS), DSDetailRow("CEP")],
            palette=PALETTE,
        )
        image = render(details)
        label_area = ICON_SLOT, 160
        # When
        status_text = region_bounds(image, column(details, 0, *label_area), BLUE)
        status_muted = region_bounds(image, column(details, 0, *label_area), GREEN)
        plain_text = region_bounds(image, column(details, 1, *label_area), BLUE)
        plain_muted = region_bounds(image, column(details, 1, *label_area), GREEN)
        # Then
        assert status_text is not None
        assert status_muted is None
        assert plain_text is None
        assert plain_muted is not None

    def test_mono_value_uses_the_mono_font_family(self, make):
        # Given
        text = "iiiiiiWWWWWW"
        mono = make([DSDetailRow("", text, mono=True)], palette=PALETTE)
        sans = make([DSDetailRow("", text)], palette=PALETTE)
        # When
        mono_bounds = region_bounds(render(mono), column(mono, 0, 0, 400), BLUE)
        sans_bounds = region_bounds(render(sans), column(sans, 0, 0, 400), BLUE)
        # Then
        mono_family = DSLabelStyle.mono.text_style.to_qfont().family()
        assert mono_family != DSLabelStyle.body.text_style.to_qfont().family()
        assert mono_bounds is not None
        assert sans_bounds is not None
        mono_width = mono_bounds[2] - mono_bounds[0]
        sans_width = sans_bounds[2] - sans_bounds[0]
        assert mono_width != sans_width
        assert mono.sizeHint().width() != sans.sizeHint().width()

    def test_muted_value_uses_the_muted_text_color(self, make):
        # Given
        muted = make([DSDetailRow("", "Maria", muted=True)], palette=PALETTE)
        normal = make([DSDetailRow("", "Maria")], palette=PALETTE)
        muted_image = render(muted)
        normal_image = render(normal)
        area = 0, 400
        # When
        muted_green = region_bounds(muted_image, column(muted, 0, *area), GREEN)
        muted_blue = region_bounds(muted_image, column(muted, 0, *area), BLUE)
        normal_green = region_bounds(normal_image, column(normal, 0, *area), GREEN)
        normal_blue = region_bounds(normal_image, column(normal, 0, *area), BLUE)
        # Then
        assert muted_green is not None
        assert muted_blue is None
        assert normal_blue is not None
        assert normal_green is None

    def test_long_label_is_elided_inside_the_label_column(self, make):
        # Given
        width = 100
        long_label = "Transportadora com um nome muito longo para a coluna"
        metrics = QFontMetrics(DSLabelStyle.body.text_style.to_qfont())
        elided = metrics.elidedText(long_label, Qt.TextElideMode.ElideRight, width)
        long_list = make([DSDetailRow(long_label)], label_width=width, palette=PALETTE)
        elided_list = make([DSDetailRow(elided)], label_width=width, palette=PALETTE)
        # When
        long_image = render(long_list)
        elided_image = render(elided_list)
        # Then
        assert elided.endswith("…")
        assert elided != long_label
        assert long_image == elided_image
        bounds = region_bounds(long_image, column(long_list, 0, 0, 400), GREEN)
        assert bounds is not None
        assert bounds[2] < width


class TestDSDetailListIdentifier:
    def test_identifier_names_the_root(self, add):
        # Given
        host = add(QWidget())
        # When
        widget = DSDetailList(ROWS, identifier="details", parent=host)
        # Then
        assert widget.identifier == "details"
        assert host.findChild(DSDetailList, "details") is widget

    def test_set_identifier_none_clears_the_name(self, add):
        # Given
        widget = add(DSDetailList(ROWS, identifier="details"))
        # When
        widget.set_identifier(None)
        # Then
        assert widget.identifier is None
        assert widget.objectName() == ""
