"""Scenarios of DSIconLabel (components/icons/_icon_label.py):

- Icon label shows real glyph in icon font
- Icon label is fixed to the icon size
- Set icon swaps glyph
- Set color updates stylesheet
- Identifier names the root
- Set identifier none clears the name
"""

from PyQt6.QtGui import QColor
from PyQt6.QtWidgets import QWidget

from mc_designsystem.components import DSIconLabel
from mc_designsystem.tokens import COLORS, DSIcon, DSIconSize
from tests.support.text_color import text_color
from tests.support.values import ICON_FONT, RED


class TestIconLabel:
    def test_icon_label_shows_real_glyph_in_icon_font(self, qtbot):
        # Given
        label = DSIconLabel(DSIcon.SEARCH, DSIconSize.SM, COLORS.fg_default)
        qtbot.addWidget(label)
        # When / Then
        assert label.text() == DSIcon.SEARCH.value
        assert label.font().family() == ICON_FONT

    def test_icon_label_is_fixed_to_the_icon_size(self, qtbot):
        # Given
        label = DSIconLabel(DSIcon.SEARCH, DSIconSize.MD, COLORS.fg_default)
        qtbot.addWidget(label)
        # When / Then
        assert (label.width(), label.height()) == (DSIconSize.MD, DSIconSize.MD)

    def test_set_icon_swaps_glyph(self, qtbot):
        # Given
        label = DSIconLabel(DSIcon.SEARCH, DSIconSize.SM, COLORS.fg_default)
        qtbot.addWidget(label)
        # When
        label.set_icon(DSIcon.SAVE)
        # Then
        assert label.text() == DSIcon.SAVE.value

    def test_set_color_updates_the_glyph(self, qtbot):
        # Given
        label = DSIconLabel(DSIcon.SEARCH, DSIconSize.SM, COLORS.fg_default)
        qtbot.addWidget(label)
        # When
        label.set_color(RED)
        # Then
        assert text_color(label) == RED


class TestIconLabelIdentifier:
    def test_identifier_names_the_root(self, add):
        # Given
        host = add(QWidget())
        # When
        widget = DSIconLabel(
            DSIcon.CHECK,
            DSIconSize.MD,
            QColor("black"),
            identifier="status",
            parent=host,
        )
        # Then
        assert widget.identifier == "status"
        assert host.findChild(DSIconLabel, "status") is widget

    def test_set_identifier_none_clears_the_name(self, add):
        # Given
        widget = add(
            DSIconLabel(
                DSIcon.CHECK, DSIconSize.MD, QColor("black"), identifier="status"
            )
        )
        # When
        widget.set_identifier(None)
        # Then
        assert widget.identifier is None
        assert widget.objectName() == ""
