"""Scenarios of DSScrollArea (components/scroll/scroll_area.py):

TestScrollAreaBuild:
- Content is set
- Area is resizable without frame
- Scrollbars are DS scrollbars
- Scroll policy defaults

TestScrollAreaPalette:
- Palette is applied to area and content
- Set palette restyles
"""

from dataclasses import replace

from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QFrame, QWidget

from mc_designsystem.components import DSScrollArea
from mc_designsystem.components.scroll.scroll_bar import DSScrollBar
from mc_designsystem.helpers import DSStyleRole
from mc_designsystem.tokens import DSPalette, qss_color
from tests.support.values import BLUE


class TestScrollAreaBuild:
    def test_content_is_set(self, add):
        # Given
        content = QWidget()
        # When
        area = add(DSScrollArea(content))
        # Then
        assert area.widget() is content

    def test_area_is_resizable_without_frame(self, add):
        # When
        area = add(DSScrollArea())
        # Then
        assert area.widgetResizable()
        assert area.frameShape() == QFrame.Shape.NoFrame

    def test_scrollbars_are_ds_scrollbars(self, add):
        # When
        area = add(DSScrollArea())
        # Then
        assert isinstance(area.verticalScrollBar(), DSScrollBar)
        assert isinstance(area.horizontalScrollBar(), DSScrollBar)

    def test_scroll_policy_defaults(self, add):
        # When
        area = add(DSScrollArea())
        # Then
        assert area.verticalScrollBarPolicy() == Qt.ScrollBarPolicy.ScrollBarAsNeeded
        assert area.horizontalScrollBarPolicy() == Qt.ScrollBarPolicy.ScrollBarAlwaysOff


class TestScrollAreaPalette:
    def test_palette_is_applied_to_area_and_content(self, add):
        # Given
        palette = replace(DSPalette(), canvas=BLUE)
        # When
        area = add(DSScrollArea(QWidget(), palette))
        # Then
        sheet = area.styleSheet()
        assert f"background-color: {qss_color(BLUE)}" in sheet
        assert area.widget().property("dsRole") == DSStyleRole.SCROLL_CONTENT.value
        assert area.property("dsRole") == DSStyleRole.SCROLL_AREA.value

    def test_set_palette_restyles(self, add):
        # Given
        area = add(DSScrollArea(QWidget()))
        # When
        area.set_palette(replace(DSPalette(), canvas=BLUE))
        # Then
        assert f"background-color: {qss_color(BLUE)}" in area.styleSheet()
