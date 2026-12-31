"""Scenarios of DSScrollArea (components/scroll/scroll_area.py):

TestScrollAreaBuild:
- Content is set
- Area is resizable without frame
- Scrollbars are DS scrollbars
- Scroll policy defaults

TestScrollAreaPalette:
- Palette is painted behind and in the content
- Palette is painted under the scroll bar
- Set palette repaints
- Content gets no stylesheet from the area
"""

from dataclasses import replace

from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QFrame, QWidget

from mc_designsystem.components import DSScrollArea
from mc_designsystem.components.scroll.scroll_bar import DSScrollBar
from mc_designsystem.tokens import DSPalette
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
    def test_palette_is_painted_behind_and_in_the_content(self, add):
        # Given
        content = QWidget()
        content.setMaximumHeight(50)
        # When
        area = add(DSScrollArea(content, replace(DSPalette(), canvas=BLUE)))
        # Then
        assert _pixels(area) == {BLUE.name()}

    def test_palette_is_painted_under_the_scroll_bar(self, add):
        # Given
        content = QWidget()
        content.setMinimumHeight(1000)
        # When
        area = add(DSScrollArea(content, replace(DSPalette(), canvas=BLUE)))
        area.resize(200, 200)
        area.show()
        # Then
        image = area.grab().toImage()
        assert area.verticalScrollBar().isVisible()
        assert image.pixelColor(199, 190) == BLUE

    def test_set_palette_repaints(self, add):
        # Given
        area = add(DSScrollArea(QWidget()))
        # When
        area.set_palette(replace(DSPalette(), canvas=BLUE))
        # Then
        assert _pixels(area) == {BLUE.name()}

    def test_content_gets_no_stylesheet_from_the_area(self, add):
        # When
        area = add(DSScrollArea(QWidget()))
        # Then
        assert area.styleSheet() == ""
        assert area.widget().styleSheet() == ""


def _pixels(area: DSScrollArea) -> set[str]:
    area.resize(200, 200)
    area.show()
    image = area.grab().toImage()
    return {image.pixelColor(20, y).name() for y in (10, 190)}
