"""Scenarios of DSIconLabel (components/icons/_icon_label.py):

- Icon label shows real glyph in icon font
- Icon label is fixed to the icon size
- Set icon swaps glyph
- Set color updates stylesheet
"""

from mc_designsystem.components import DSIconLabel
from mc_designsystem.tokens import COLORS, DSIcon, DSIconSize, qss_color
from tests.helpers.values import ICON_FONT, RED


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

    def test_set_color_updates_stylesheet(self, qtbot):
        # Given
        label = DSIconLabel(DSIcon.SEARCH, DSIconSize.SM, COLORS.fg_default)
        qtbot.addWidget(label)
        # When
        label.set_color(RED)
        # Then
        assert qss_color(RED) in label.styleSheet()
