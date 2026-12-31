"""Scenarios of DSTextColorable (shared/text_color.py):

- Text is painted in the color
- Color is kept when disabled
- Stylesheet of the parent does not change the color
- Plain text uses no stylesheet
- Rich text takes the color
- Rich text given to the constructor is rendered
- Going back to plain text removes the stylesheet
- Text with more lines than fit shows its beginning
"""

import pytest
from PyQt6.QtCore import Qt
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

    def test_rich_text_given_to_the_constructor_is_rendered(self, add):
        # Given
        rich, plain = add(ColorLabel("<b>█</b>")), add(ColorLabel("█"))
        # When
        rich._set_text_color(RED)
        # Then
        assert rich.sizeHint().width() < 2 * plain.sizeHint().width()
        assert _center(rich) == RED

    def test_going_back_to_plain_text_removes_the_stylesheet(self, label):
        # Given
        label.setText("<b>█</b>")
        # When
        label.setText("█")
        # Then
        assert label.styleSheet() == ""
        assert _center(label) == RED

    @pytest.mark.parametrize(
        "vertical",
        [Qt.AlignmentFlag.AlignVCenter, Qt.AlignmentFlag.AlignBottom],
        ids=["center", "bottom"],
    )
    def test_text_with_more_lines_than_fit_shows_its_beginning(self, add, vertical):
        # Given
        cut, top = (add(ColorLabel("um dois tres quatro cinco")) for _ in range(2))
        for label in (cut, top):
            label.setWordWrap(True)
            label._set_text_color(RED)
            label.resize(40, 30)
        top.setAlignment(Qt.AlignmentFlag.AlignTop)
        # When
        cut.setAlignment(vertical)
        # Then
        assert cut.grab().toImage() == top.grab().toImage()


def _center(label: QLabel):
    label.adjustSize()
    return label.grab().toImage().pixelColor(label.rect().center())
