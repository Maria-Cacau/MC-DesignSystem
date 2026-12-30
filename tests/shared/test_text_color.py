"""Scenarios of DSTextColorable (shared/text_color.py):

- Text is painted in the color
- Color is kept when the label is disabled
- Stylesheet of the parent does not change the color
- Plain text uses no stylesheet
- Rich text takes the color
- Going back to plain text removes the stylesheet
"""

import pytest
from PyQt6.QtWidgets import QLabel, QVBoxLayout, QWidget

from mc_designsystem.shared import DSTextColorable
from tests.support.values import BLUE, RED


class ColorLabel(DSTextColorable, QLabel):
    pass


class TestTextColor:
    @pytest.fixture
    def label(self, add):
        label = add(ColorLabel())
        label.setText("█")
        label._set_text_color(RED)
        return label

    def test_text_is_painted_in_the_color(self, label):
        # When / Then
        assert _center(label) == RED

    def test_color_is_kept_when_disabled(self, label):
        # When
        label.setEnabled(False)
        # Then
        assert _center(label) == RED

    def test_stylesheet_of_the_parent_does_not_change_the_color(self, add):
        # Given
        label = ColorLabel("█")
        label._set_text_color(RED)
        window = add(QWidget())
        window.setStyleSheet("QLabel { color: white; }")
        # When
        QVBoxLayout(window).addWidget(label)
        window.show()
        # Then
        assert _center(label) == RED

    def test_plain_text_uses_no_stylesheet(self, label):
        # When / Then
        assert label.styleSheet() == ""

    def test_rich_text_takes_the_color(self, label):
        # When
        label.setText("<b>█</b>")
        # Then
        assert _center(label) == RED
        # When
        label._set_text_color(BLUE)
        # Then
        assert _center(label) == BLUE

    def test_going_back_to_plain_text_removes_the_stylesheet(self, label):
        # Given
        label.setText("<b>█</b>")
        # When
        label.setText("█")
        # Then
        assert label.styleSheet() == ""
        assert _center(label) == RED


def _center(label: QLabel):
    label.adjustSize()
    return label.grab().toImage().pixelColor(label.rect().center())
