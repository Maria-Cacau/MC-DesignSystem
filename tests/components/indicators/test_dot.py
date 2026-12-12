"""Scenarios of DSDot (components/indicators/dot.py):

- Dot defaults and setters
- Dot owns a blink animation
"""

from PyQt6.QtGui import QColor

from mc_designsystem.components import DSDot
from mc_designsystem.motion import DSBlinkAnimation


class TestDot:
    def test_dot_defaults_and_setters(self, qtbot):
        # Given
        color = QColor("#123456")
        dot = DSDot(color)
        qtbot.addWidget(dot)
        # When / Then
        assert dot.color == color
        assert dot.diameter == 6
        # When
        dot.set_color(QColor("#654321"))
        dot.set_diameter(8)
        # Then
        assert dot.color == QColor("#654321")
        assert dot.diameter == 8
        assert dot.minimumWidth() == dot.maximumWidth() == 8

    def test_dot_owns_a_blink_animation(self, qtbot):
        # Given
        dot = DSDot(QColor("black"))
        qtbot.addWidget(dot)
        # When / Then
        assert isinstance(dot.blink, DSBlinkAnimation)
