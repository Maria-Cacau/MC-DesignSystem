"""Scenarios of DSLabel (components/label/label.py):

- Color comes from style role
- Set palette recolors
- Color override wins after reapply
- Nav style on dark brand uses on brand color
- Uppercase styles convert text
- Single line label elides long text
- Multi line label keeps full text
- Single line label does not wrap
- Alignment flag setter
- Font matches text style
- Identifier names the root
- Set identifier none clears the name
- Without image the size is the one of a plain label, also after the image is removed
- Image adds its size plus the gap to the width, and its height when taller than the text
- Image asked in the constructor or in the setter is the one exposed
- Label with image shown with free space keeps the whole text when the image is added or the
  text grows, also in uppercase styles
- Wrapped label with image is not measured as a single line
- Margins read and set by the caller do not include the image space
- Single line label with image elides inside the space left, and again when the image changes
- Image is painted before the text: left, centered and right alignment, wrapped or not
- Image stays on the first line of a wrapped text
- Icon is painted at its own size, and a non square pixmap is centered in its space
- Icon takes the text color (role or override), keeps its own color and vertical offset
- Image is loaded once, however many times the label is painted
- Icon cleared after being set is no longer painted
- Image that fails to load keeps its space and the text

Left out: exact pixels of the glyphs (snapshots) and the text layout done by Qt itself.
"""

from dataclasses import replace

import pytest
from PyQt6.QtCore import QMargins, Qt
from PyQt6.QtGui import QColor, QPixmap
from PyQt6.QtWidgets import QHBoxLayout, QLabel, QWidget

from mc_designsystem.components import DSImage, DSLabel
from mc_designsystem.tokens import (
    COLORS,
    DSIcon,
    DSLabelStyle,
    DSPalette,
    qss_color,
)
from tests.support.pixels import ink_bounds
from tests.support.values import BLUE, RED


@pytest.fixture
def make(qtbot):
    def build(*args, **kwargs):
        label = DSLabel(*args, **kwargs)
        qtbot.addWidget(label)
        return label

    return build


class TestLabel:
    def test_color_comes_from_style_role(self, make):
        # When
        label = make("x", DSLabelStyle.caption)
        # Then
        assert qss_color(COLORS.fg_muted) in label.styleSheet()

    def test_set_palette_recolors(self, make):
        # Given
        label = make("x", DSLabelStyle.caption)
        # When
        label.set_palette(replace(DSPalette(), text_muted=BLUE))
        # Then
        assert qss_color(BLUE) in label.styleSheet()

    def test_color_override_wins_after_reapply(self, make):
        # Given
        label = make("x", DSLabelStyle.caption)
        label.color = RED
        # When
        label.set_palette(DSPalette())
        # Then
        assert qss_color(RED) in label.styleSheet()

    def test_nav_style_on_dark_brand_uses_on_brand_color(self, make):
        # When
        label = make("x", DSLabelStyle.nav_item, palette=DSPalette.dark_brand())
        # Then
        assert qss_color(COLORS.fg_on_brand) in label.styleSheet()

    def test_uppercase_styles_convert_text(self, make):
        # Given
        label = make("x", DSLabelStyle.overline)
        # When
        label.setText("abc")
        # Then
        assert label.text() == "ABC"

    def test_single_line_label_elides_long_text(self, make):
        # Given
        label = make("a very long text that cannot fit in the label", number_of_lines=1)
        label.show()
        # When
        label.resize(40, 20)
        # Then
        assert label.text().endswith("…")

    def test_multi_line_label_keeps_full_text(self, make):
        # Given
        text = "a very long text that cannot fit in the label"
        label = make(text, number_of_lines=2)
        label.show()
        # When
        label.resize(40, 20)
        # Then
        assert label.text() == text
        assert label.wordWrap()

    def test_single_line_label_does_not_wrap(self, make):
        # When / Then
        assert not make("x").wordWrap()

    def test_alignment_flag_setter(self, make):
        # Given
        label = make("x")
        # When
        label.alignment_flag = Qt.AlignmentFlag.AlignRight
        # Then
        assert label.alignment() == Qt.AlignmentFlag.AlignRight
        assert label.alignment_flag == Qt.AlignmentFlag.AlignRight

    @pytest.mark.parametrize("style", list(DSLabelStyle), ids=lambda s: s.name)
    def test_font_matches_text_style(self, make, style):
        # When / Then
        assert make("x", style).font() == style.text_style.to_qfont()


def is_red(color):
    return color.red() > 180 and color.green() < 90 and color.blue() < 90


def is_blue(color):
    return color.blue() > 150 and color.red() < 120 and color.green() < 170


def bounds(label, is_ink):
    return ink_bounds(label.grab().toImage(), is_ink)


@pytest.fixture
def shown(add, qtbot):
    windows = []

    def build(*args, **kwargs):
        window = add(QWidget())
        windows.append(window)
        label = DSLabel(*args, **kwargs)
        layout = QHBoxLayout(window)
        layout.addWidget(label)
        layout.addStretch(1)
        window.resize(600, 60)
        window.show()
        qtbot.wait(10)
        return label

    return build


LONG_TEXT = "uma descricao bem comprida que precisa de varias linhas para caber " * 2


class TestLabelImage:
    @pytest.mark.parametrize("lines", [1, 0])
    def test_without_image_the_size_is_the_one_of_a_plain_label(
        self, make, add, image, lines
    ):
        # Given
        label = make("Total 1.250", number_of_lines=lines)
        plain = add(QLabel("Total 1.250"))
        plain.setFont(label.font())
        plain.setWordWrap(lines == 0)
        plain.ensurePolished()
        before = (label.sizeHint(), label.minimumSizeHint())
        # When
        label.set_image(image)
        label.set_image(None)
        # Then
        assert label.image is None
        assert (label.sizeHint(), label.minimumSizeHint()) == before
        assert label.sizeHint() == plain.sizeHint()

    def test_single_line_without_image_has_no_minimum_width(self, make):
        # Given
        label = make("Total 1.250")
        # When
        label.setContentsMargins(10, 0, 6, 0)
        # Then
        assert label.minimumSizeHint().width() == 0

    @pytest.mark.parametrize(
        ("size", "extra_width"),
        [(None, 17), (36, 40)],
        ids=["default-sm", "own-size"],
    )
    def test_image_adds_its_size_and_the_gap_to_the_width(
        self, make, size, extra_width
    ):
        # Given
        plain = make("Total 1.250")
        # When
        label = make("Total 1.250", image=DSImage.from_icon(DSIcon.CHECK, size))
        # Then
        assert label.sizeHint().width() == plain.sizeHint().width() + extra_width
        assert label.minimumSizeHint().width() == extra_width

    def test_pixmap_image_takes_the_default_size(self, make, image):
        # Given
        plain = make("Total 1.250")
        # When
        plain_width = plain.sizeHint().width()
        label = make("Total 1.250", image=image)
        # Then
        assert label.image is image
        assert label.sizeHint().width() == plain_width + 17

    def test_set_image_replaces_the_space_of_the_previous_one(self, make):
        # Given
        label = make("Total 1.250", image=DSImage.from_icon(DSIcon.CHECK, 36))
        second = DSImage.from_icon(DSIcon.CHECK, 20)
        # When
        label.set_image(second)
        # Then
        assert label.image is second
        assert label.minimumSizeHint().width() == 24

    @pytest.mark.parametrize("lines", [1, 0])
    def test_tall_image_sets_the_height_with_the_vertical_margins(self, make, lines):
        # Given
        label = make(
            "Oi", number_of_lines=lines, image=DSImage.from_icon(DSIcon.CHECK, 36)
        )
        # When
        label.setContentsMargins(0, 5, 0, 7)
        # Then
        assert label.sizeHint().height() == 48
        assert label.minimumSizeHint().height() == 48
        assert label.heightForWidth(300) == 48

    @pytest.mark.parametrize(
        "margins", [(10, 2, 6, 3), (QMargins(10, 2, 6, 3),)], ids=["ints", "qmargins"]
    )
    def test_margins_of_the_caller_do_not_include_the_image_space(
        self, make, image, margins
    ):
        # Given
        label = make("Total 1.250", image=image)
        plain_width = make("Total 1.250").sizeHint().width()
        # When
        label.setContentsMargins(*margins)
        # Then
        assert label.contentsMargins() == QMargins(10, 2, 6, 3)
        assert label.sizeHint().width() == plain_width + 16 + 17
        assert label.minimumSizeHint().width() == 33

    def test_margins_set_before_the_image_survive_adding_and_removing_it(
        self, make, image
    ):
        # Given
        label = make("Total 1.250")
        label.setContentsMargins(10, 2, 6, 3)
        width = label.sizeHint().width()
        # When
        label.set_image(image)
        # Then
        assert label.contentsMargins() == QMargins(10, 2, 6, 3)
        assert label.sizeHint().width() == width + 17
        # When
        label.set_image(None)
        # Then
        assert label.contentsMargins() == QMargins(10, 2, 6, 3)
        assert label.sizeHint().width() == width

    def test_single_line_text_is_elided_inside_the_space_left_by_the_image(
        self, make, image
    ):
        # Given
        label = make(LONG_TEXT, image=image)
        label.show()
        # When
        label.resize(100, 20)
        # Then
        assert label.text().endswith("…")
        assert label.fontMetrics().horizontalAdvance(label.text()) <= 83

    def test_changing_the_image_elides_the_shown_text_again(self, make, image):
        # Given
        label = make(LONG_TEXT)
        label.show()
        label.resize(100, 20)
        without = label.text()
        label.hide()
        # When
        label.set_image(image)
        # Then
        assert label.fontMetrics().horizontalAdvance(label.text()) <= 83
        # When
        label.set_image(None)
        # Then
        assert label.text() == without

    @pytest.mark.parametrize(
        ("style", "expected"),
        [
            (DSLabelStyle.body, "Total 1.250"),
            (DSLabelStyle.overline, "TOTAL 1.250"),
        ],
        ids=["body", "uppercase"],
    )
    def test_image_added_to_a_shown_label_keeps_the_whole_text(
        self, shown, image, qtbot, style, expected
    ):
        # Given
        label = shown("Total 1.250", style)
        # When
        label.set_image(image)
        qtbot.wait(10)
        # Then
        assert label.text() == expected

    @pytest.mark.parametrize(
        ("style", "expected"),
        [
            (DSLabelStyle.body, "total de pedidos 1.250"),
            (DSLabelStyle.overline, "TOTAL DE PEDIDOS 1.250"),
        ],
        ids=["body", "uppercase"],
    )
    def test_longer_text_on_a_shown_label_with_image_is_not_cut(
        self, shown, image, qtbot, style, expected
    ):
        # Given
        label = shown("ab", style, image=image)
        # When
        label.setText("total de pedidos 1.250")
        qtbot.wait(10)
        # Then
        assert label.text() == expected

    def test_first_text_of_a_shown_empty_label_with_image_is_not_cut(
        self, shown, image, qtbot
    ):
        # Given
        label = shown("", image=image)
        # When
        label.setText("total de pedidos 1.250")
        qtbot.wait(10)
        # Then
        assert label.text() == "total de pedidos 1.250"

    def test_wrapped_label_with_image_is_not_measured_as_one_line(self, make, image):
        # When
        label = make(LONG_TEXT, number_of_lines=0, image=image)
        # Then
        assert label.sizeHint().width() < label.fontMetrics().horizontalAdvance(
            LONG_TEXT
        )

    def test_image_is_painted_centered_on_the_line_before_the_text(self, make, image):
        # Given
        label = make("Total", image=image, palette=replace(DSPalette(), text=BLUE))
        label.show()
        # When
        label.resize(300, 40)
        # Then
        left, top, right, bottom = bounds(label, is_red)
        assert (left, right) == (0, 12)
        assert 13 <= top <= 14
        assert 25 <= bottom <= 26
        assert 17 <= bounds(label, is_blue)[0] <= 20

    def test_image_follows_the_left_margin_of_the_caller(self, make, image):
        # Given
        label = make("Total", image=image)
        label.show()
        label.resize(300, 40)
        # When
        label.setContentsMargins(20, 0, 0, 0)
        # Then
        left, _, right, _ = bounds(label, is_red)
        assert (left, right) == (20, 32)

    @pytest.mark.parametrize(
        ("alignment", "low", "high"),
        [
            (Qt.AlignmentFlag.AlignHCenter, 100, 150),
            (Qt.AlignmentFlag.AlignRight, 230, 290),
        ],
        ids=["center", "right"],
    )
    def test_image_stays_right_before_an_aligned_text(
        self, make, image, alignment, low, high
    ):
        # Given
        label = make("Total", image=image, palette=replace(DSPalette(), text=BLUE))
        label.show()
        label.resize(300, 40)
        # When
        label.alignment_flag = alignment | Qt.AlignmentFlag.AlignVCenter
        # Then
        left, _, right, _ = bounds(label, is_red)
        assert low <= left <= high
        assert 2 <= bounds(label, is_blue)[0] - right <= 8

    def test_image_stays_before_the_block_of_a_right_aligned_wrapped_text(
        self, make, image
    ):
        # Given
        label = make(
            LONG_TEXT,
            number_of_lines=0,
            image=image,
            palette=replace(DSPalette(), text=BLUE),
        )
        label.alignment_flag = (
            Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter
        )
        label.show()
        # When
        label.resize(200, label.heightForWidth(200))
        # Then
        _, _, right, _ = bounds(label, is_red)
        assert right < bounds(label, is_blue)[0]

    def test_image_stays_on_the_first_line_of_a_wrapped_text(self, make, image):
        # Given
        label = make(LONG_TEXT, number_of_lines=0, image=image)
        label.show()
        # When
        label.resize(120, label.heightForWidth(120))
        # Then
        assert label.height() > 60
        assert bounds(label, is_red)[3] < 20

    @pytest.mark.parametrize(
        ("text_color", "icon_color", "is_expected"),
        [(RED, None, is_red), (BLUE, None, is_blue), (BLUE, RED, is_red)],
        ids=["role-red", "role-blue", "own-color-wins"],
    )
    def test_icon_color(self, make, text_color, icon_color, is_expected):
        # Given
        image = DSImage.from_icon(DSIcon.CHECK, color=icon_color)
        palette = replace(DSPalette(), text=text_color)
        label = make("Total", image=image, palette=palette)
        label.show()
        # When
        label.resize(300, 40)
        # Then
        assert ink_bounds(label.grab().toImage().copy(0, 0, 13, 40), is_expected)

    def test_icon_takes_the_color_of_the_style_role(self, make):
        # Given
        palette = replace(DSPalette(), text=BLUE, text_muted=RED)
        image = DSImage.from_icon(DSIcon.CHECK)
        label = make("Total", DSLabelStyle.caption, image=image, palette=palette)
        label.show()
        # When
        label.resize(300, 40)
        # Then
        assert ink_bounds(label.grab().toImage().copy(0, 0, 13, 40), is_red)

    def test_icon_is_painted_at_its_own_size(self, make):
        # Given
        label = make("Total", image=DSImage.from_icon(DSIcon.CHECK, 36, RED))
        label.show()
        # When
        label.resize(300, 48)
        # Then
        left, _, right, _ = bounds(label, is_red)
        assert right - left + 1 > 18

    def test_non_square_pixmap_is_centered_in_its_space(self, make):
        # Given
        pixmap = QPixmap(40, 20)
        pixmap.fill(RED)
        label = make("Total", image=DSImage.from_pixmap(pixmap))
        label.show()
        # When
        label.resize(300, 40)
        # Then
        left, top, right, bottom = bounds(label, is_red)
        assert (left, right) == (0, 12)
        assert 16 <= top <= 17
        assert 22 <= bottom <= 23

    def test_icon_takes_the_color_override(self, make):
        # Given
        label = make("Total", image=DSImage.from_icon(DSIcon.CHECK))
        label.show()
        label.resize(300, 40)
        # When
        label.color = RED
        label.set_palette(DSPalette())
        # Then
        assert ink_bounds(label.grab().toImage().copy(0, 0, 13, 40), is_red)

    def test_icon_vertical_offset_moves_it_down(self, make):
        # Given
        label = make("Total", image=DSImage.from_icon(DSIcon.CHECK, color=RED))
        label.show()
        label.resize(300, 40)
        top = bounds(label, is_red)[1]
        # When
        label.set_image(DSImage.from_icon(DSIcon.CHECK, color=RED, offset_y=8))
        # Then
        assert bounds(label, is_red)[1] == top + 8

    def test_image_is_loaded_once_for_all_repaints(self, make):
        # Given
        loads = []

        def load():
            loads.append(True)
            pixmap = QPixmap(20, 20)
            pixmap.fill(QColor("red"))
            return pixmap

        label = make("Texto", image=DSImage(load))
        # When
        for _ in range(3):
            label.grab()
        # Then
        assert len(loads) == 1

    def test_icon_cleared_after_being_set_is_no_longer_painted(self, make):
        # Given
        icon = DSImage.from_icon(DSIcon.CHECK, color=RED)
        label = make("Total", image=icon)
        # When
        icon.clear()
        # Then
        assert bounds(label, is_red) is None

    def test_image_that_fails_to_load_keeps_its_space_and_the_text(
        self, make, tmp_path
    ):
        # Given
        broken = DSImage.from_file(str(tmp_path / "missing.png"))
        label = make("Total", image=broken)
        label.show()
        # When
        label.resize(300, 40)
        label.grab()
        # Then
        assert label.text() == "Total"
        assert label.minimumSizeHint().width() == 17


class TestLabelIdentifier:
    def test_identifier_names_the_root(self, add):
        # Given
        host = add(QWidget())
        # When
        widget = DSLabel("Hello", identifier="status", parent=host)
        # Then
        assert widget.identifier == "status"
        assert host.findChild(DSLabel, "status") is widget

    def test_set_identifier_none_clears_the_name(self, add):
        # Given
        widget = add(DSLabel("Hello", identifier="status"))
        # When
        widget.set_identifier(None)
        # Then
        assert widget.identifier is None
        assert widget.objectName() == ""
