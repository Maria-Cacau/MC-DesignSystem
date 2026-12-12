from dataclasses import replace

import pytest
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QColor

from mc_designsystem.components import DSLabel
from mc_designsystem.tokens import COLORS, DSLabelStyle, DSPalette, qss_color

BLUE = QColor("#2474CF")
RED = QColor("#ff0000")


@pytest.fixture
def make(qtbot):
    def build(*args, **kwargs):
        label = DSLabel(*args, **kwargs)
        qtbot.addWidget(label)
        return label

    return build


def test_color_comes_from_style_role(make):
    label = make("x", DSLabelStyle.caption)
    assert qss_color(COLORS.fg_muted) in label.styleSheet()


def test_set_palette_recolors(make):
    label = make("x", DSLabelStyle.caption)
    label.set_palette(replace(DSPalette(), text_muted=BLUE))
    assert qss_color(BLUE) in label.styleSheet()


def test_color_override_wins_after_reapply(make):
    label = make("x", DSLabelStyle.caption)
    label.color = RED
    label.set_palette(DSPalette())
    assert qss_color(RED) in label.styleSheet()


def test_nav_style_on_dark_brand_uses_on_brand_color(make):
    label = make("x", DSLabelStyle.nav_item, palette=DSPalette.dark_brand())
    assert qss_color(COLORS.fg_on_brand) in label.styleSheet()


def test_uppercase_styles_convert_text(make):
    label = make("x", DSLabelStyle.overline)
    label.setText("abc")
    assert label.text() == "ABC"


def test_single_line_label_elides_long_text(make):
    label = make("a very long text that cannot fit in the label", number_of_lines=1)
    label.show()
    label.resize(40, 20)
    assert label.text().endswith("…")


def test_multi_line_label_keeps_full_text(make):
    text = "a very long text that cannot fit in the label"
    label = make(text, number_of_lines=2)
    label.show()
    label.resize(40, 20)
    assert label.text() == text
    assert label.wordWrap()


def test_single_line_label_does_not_wrap(make):
    assert not make("x").wordWrap()


def test_alignment_flag_setter(make):
    label = make("x")
    label.alignment_flag = Qt.AlignmentFlag.AlignRight
    assert label.alignment() == Qt.AlignmentFlag.AlignRight
    assert label.alignment_flag == Qt.AlignmentFlag.AlignRight


@pytest.mark.parametrize("style", list(DSLabelStyle), ids=lambda s: s.name)
def test_font_matches_text_style(make, style):
    assert make("x", style).font() == style.text_style.to_qfont()
