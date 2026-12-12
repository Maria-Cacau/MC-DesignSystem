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
"""

from dataclasses import replace

import pytest
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QWidget

from mc_designsystem.components import DSLabel
from mc_designsystem.tokens import COLORS, DSLabelStyle, DSPalette, qss_color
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
