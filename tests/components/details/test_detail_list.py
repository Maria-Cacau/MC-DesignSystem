"""Scenarios of DSDetailList (components/details/detail_list.py):

TestDSDetailList
- Empty list without title has zero height
- Height is rows times the row height plus the row spacing
- Title adds its block to the height
- Title setter shows and hides the title
- Label width setter moves the value column
- Row rect stacks the rows with the default spacing
- Row rect starts below the title
- Row rect out of range raises
- Set rows replaces the rows and updates the height
- Row spacing defaults to 8
- Row spacing keyword sets the distance between rows
- Row spacing setter changes the row distance and the total height
- Row height grows when the font is taller than 20 px
- Row height follows the tallest value style

TestDSDetailListPainting
- Success status paints the icon in the success color
- Error status paints the icon in the error color
- Row without status paints no icon
- Any status shifts every label by the icon slot
- Status row label uses the text color and the others the muted color
- Mono value style uses the mono font family
- Mono value style uses the color of its text style
- Muted value style uses the subtle text color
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
from mc_designsystem.components.details import detail_list as detail_list_module
from mc_designsystem.tokens import DSIconSize, DSLabelStyle, DSPalette, DSStatusType
from tests.support.details import region_bounds, render

MIN_ROW_HEIGHT = 20
DEFAULT_SPACING = 8
ICON_SLOT = int(DSIconSize.SM) + 8
ICON_TOLERANCE = (
    16  # diagonal icon strokes are antialiased and rarely reach the pure color
)
BLUE = QColor(0, 0, 255)
GREEN = QColor(0, 160, 0)
RED = QColor(255, 0, 0)
PALETTE = DSPalette(text=BLUE, text_muted=GREEN, text_subtle=RED)
ROWS = [DSDetailRow("Telefone", "11 98359-6878"), DSDetailRow("CEP", "01001-000")]


@pytest.fixture
def make(qtbot):
    def build(rows=ROWS, **kwargs):
        details = DSDetailList(rows, **kwargs)
        qtbot.addWidget(details)
        return details

    return build


def row_height(*value_styles: DSLabelStyle) -> int:
    styles = (DSLabelStyle.body, *value_styles)
    heights = (QFontMetrics(style.text_style.to_qfont()).height() for style in styles)
    return max(MIN_ROW_HEIGHT, *heights)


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

    @pytest.mark.parametrize("count", [1, 2, 3])
    def test_height_is_rows_times_the_row_height_plus_the_row_spacing(
        self, make, count
    ):
        # Given
        expected = count * row_height() + (count - 1) * DEFAULT_SPACING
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

    def test_row_rect_stacks_the_rows_with_the_default_spacing(self, make):
        # Given
        details = make(ROWS + [DSDetailRow("Nome", "Maria")])
        details.resize(300, details.sizeHint().height())
        # When
        rects = [details.row_rect(i) for i in range(3)]
        # Then
        step = row_height() + DEFAULT_SPACING
        assert [rect.top() for rect in rects] == [0, step, 2 * step]
        assert all(rect.height() == row_height() for rect in rects)
        assert all(rect.width() == 300 for rect in rects)

    def test_row_rect_starts_below_the_title(self, make):
        # Given
        details = make(ROWS, title="Dados enviados")
        # When
        first = details.row_rect(0)
        second = details.row_rect(1)
        # Then
        assert first.top() == title_block()
        assert second.top() == title_block() + row_height() + DEFAULT_SPACING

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
        assert details.sizeHint().height() == 4 * row_height() + 3 * DEFAULT_SPACING

    def test_row_spacing_defaults_to_8(self, make):
        # Given
        details = make(ROWS)
        # When
        spacing = details.row_spacing
        # Then
        assert spacing == 8

    def test_row_spacing_keyword_sets_the_distance_between_rows(self, make):
        # Given
        details = make(ROWS, row_spacing=16)
        # When
        distance = details.row_rect(1).top() - details.row_rect(0).top()
        # Then
        assert details.row_spacing == 16
        assert distance == row_height() + 16

    def test_row_spacing_setter_changes_the_row_distance_and_the_total_height(
        self, make
    ):
        # Given
        details = make(ROWS)
        before = details.sizeHint().height()
        # When
        details.row_spacing = 20
        distance = details.row_rect(1).top() - details.row_rect(0).top()
        # Then
        assert details.row_spacing == 20
        assert distance == row_height() + 20
        assert details.sizeHint().height() == before + 20 - DEFAULT_SPACING
        assert details.minimumSizeHint().height() == before + 20 - DEFAULT_SPACING

    def test_row_height_grows_when_the_font_is_taller_than_20_px(
        self, make, monkeypatch
    ):
        # Given
        class TallMetrics:
            def __init__(self, font):
                pass

            def height(self) -> int:
                return 30

            def horizontalAdvance(self, text: str) -> int:
                return 0

        monkeypatch.setattr(detail_list_module, "QFontMetrics", TallMetrics)
        details = make(ROWS)
        details.resize(300, details.sizeHint().height())
        # When
        rects = [details.row_rect(0), details.row_rect(1)]
        # Then
        assert all(rect.height() == 30 for rect in rects)
        assert rects[1].top() - rects[0].top() == 30 + DEFAULT_SPACING
        assert details.sizeHint().height() == 2 * 30 + DEFAULT_SPACING

    def test_row_height_follows_the_tallest_value_style(self, make):
        # Given
        rows = [
            DSDetailRow("A", "1"),
            DSDetailRow("B", "2", value_style=DSLabelStyle.title),
        ]
        details = make(rows)
        details.resize(300, details.sizeHint().height())
        # When
        height = details.row_rect(0).height()
        # Then
        assert height == row_height(DSLabelStyle.title)
        assert height > MIN_ROW_HEIGHT
        assert details.row_rect(1).height() == height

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

    def test_mono_value_style_uses_the_mono_font_family(self, make):
        # Given
        text = "iiiiiiWWWWWW"
        mono = make(
            [DSDetailRow("", text, value_style=DSLabelStyle.mono)], palette=PALETTE
        )
        sans = make([DSDetailRow("", text)], palette=PALETTE)
        # When
        mono_bounds = region_bounds(render(mono), column(mono, 0, 0, 400), GREEN)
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

    def test_mono_value_style_uses_the_color_of_its_text_style(self, make):
        # Given
        details = make(
            [DSDetailRow("", "Maria", value_style=DSLabelStyle.mono)], palette=PALETTE
        )
        image = render(details)
        area = 0, 400
        # When
        role_color = region_bounds(image, column(details, 0, *area), GREEN)
        other_color = region_bounds(image, column(details, 0, *area), BLUE)
        # Then
        assert DSLabelStyle.mono.text_style.role.name == "TEXT_MUTED"
        assert role_color is not None
        assert other_color is None

    def test_muted_value_style_uses_the_subtle_text_color(self, make):
        # Given
        muted = make(
            [DSDetailRow("", "Maria", value_style=DSLabelStyle.body_muted)],
            palette=PALETTE,
        )
        normal = make([DSDetailRow("", "Maria")], palette=PALETTE)
        muted_image = render(muted)
        normal_image = render(normal)
        area = 0, 400
        # When
        muted_red = region_bounds(muted_image, column(muted, 0, *area), RED)
        muted_blue = region_bounds(muted_image, column(muted, 0, *area), BLUE)
        normal_red = region_bounds(normal_image, column(normal, 0, *area), RED)
        normal_blue = region_bounds(normal_image, column(normal, 0, *area), BLUE)
        # Then
        assert muted_red is not None
        assert muted_blue is None
        assert normal_blue is not None
        assert normal_red is None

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
