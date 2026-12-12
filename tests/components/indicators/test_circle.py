"""Scenarios of DSCircle (components/indicators/circle.py):

- Circle defaults and setters
- Circle without color uses the palette fill
- Circle without content is as wide as its diameter
- Circle with content is a fixed square
- Circle centers its content
- Circle owns a blink animation
- Identifier names the root
- Set identifier none clears the name
"""

from PyQt6.QtGui import QColor
from PyQt6.QtWidgets import QLabel, QWidget

from mc_designsystem.components import DSCircle
from mc_designsystem.motion import DSBlinkAnimation
from mc_designsystem.tokens import DSPalette


class TestDSCircle:
    def test_circle_defaults_and_setters(self, qtbot):
        # Given
        color = QColor("#123456")
        circle = DSCircle(6, color)
        qtbot.addWidget(circle)
        # When / Then
        assert circle.color == color
        assert circle.diameter == 6
        assert circle.content is None
        # When
        circle.set_color(QColor("#654321"))
        circle.set_diameter(8)
        # Then
        assert circle.color == QColor("#654321")
        assert circle.diameter == 8
        assert circle.minimumWidth() == circle.maximumWidth() == 8

    def test_circle_without_color_uses_the_palette_fill(self, qtbot):
        # Given
        palette = DSPalette(fill=QColor("#abcdef"))
        circle = DSCircle(6, palette=palette)
        qtbot.addWidget(circle)
        # When / Then
        assert circle.color == palette.fill
        # When
        circle.set_color(QColor("black"))
        circle.set_color(None)
        # Then
        assert circle.color == palette.fill

    def test_circle_without_content_is_as_wide_as_its_diameter(self, qtbot):
        # Given
        circle = DSCircle(6, QColor("black"))
        qtbot.addWidget(circle)
        # When / Then
        assert circle.maximumWidth() == 6
        assert circle.maximumHeight() > 6

    def test_circle_with_content_is_a_fixed_square(self, qtbot):
        # Given
        circle = DSCircle(32, QColor("black"), QLabel("x"))
        qtbot.addWidget(circle)
        # When / Then
        assert (circle.width(), circle.height()) == (32, 32)
        assert circle.minimumSize() == circle.maximumSize()

    def test_circle_centers_its_content(self, qtbot):
        # Given
        content = QLabel("x")
        content.setFixedSize(20, 20)
        circle = DSCircle(32, QColor("black"), content)
        qtbot.addWidget(circle)
        # When
        circle.show()
        # Then
        assert content.geometry().center() == circle.rect().center()
        assert content.parent() is circle

    def test_circle_owns_a_blink_animation(self, qtbot):
        # Given
        circle = DSCircle(6, QColor("black"))
        qtbot.addWidget(circle)
        # When / Then
        assert isinstance(circle.blink, DSBlinkAnimation)


class TestCircleIdentifier:
    def test_identifier_names_the_root(self, add):
        # Given
        host = add(QWidget())
        # When
        widget = DSCircle(8, identifier="status", parent=host)
        # Then
        assert widget.identifier == "status"
        assert host.findChild(DSCircle, "status") is widget

    def test_set_identifier_none_clears_the_name(self, add):
        # Given
        widget = add(DSCircle(8, identifier="status"))
        # When
        widget.set_identifier(None)
        # Then
        assert widget.identifier is None
        assert widget.objectName() == ""
