"""Scenarios of tokens/_colors.py (qss_color, with_alpha):

TestQssColor:
- Qss color

TestWithAlpha:
- With alpha returns new color and keeps original

TestColorSources:
- Color formatting goes through qss color
"""

from pathlib import Path

import pytest
from PyQt6.QtGui import QColor

from mc_designsystem.tokens import qss_color, with_alpha

SOURCE_ROOT = Path(__import__("mc_designsystem").__file__).parent


SOURCE_FILES = [path for path in SOURCE_ROOT.rglob("*.py") if path.name != "_colors.py"]


class TestQssColor:
    @pytest.mark.parametrize(
        ("color", "expected"),
        [
            (QColor(10, 20, 30), "rgba(10, 20, 30, 255)"),
            (QColor(10, 20, 30, 40), "rgba(10, 20, 30, 40)"),
            (QColor(1, 2, 3, 0), "rgba(1, 2, 3, 0)"),
        ],
        ids=["opaque", "with-alpha", "zero-alpha"],
    )
    def test_qss_color(self, color, expected):
        # When / Then
        assert qss_color(color) == expected


class TestWithAlpha:
    def test_with_alpha_returns_new_color_and_keeps_original(self):
        # Given
        original = QColor(10, 20, 30)
        # When
        result = with_alpha(original, 0.2)
        # Then
        assert result is not original
        assert result.alphaF() == pytest.approx(0.2, abs=0.01)
        assert original.alpha() == 255


class TestColorSources:
    @pytest.mark.parametrize(
        "path", SOURCE_FILES, ids=lambda p: str(p.relative_to(SOURCE_ROOT))
    )
    def test_color_formatting_goes_through_qss_color(self, path):
        # When
        text = path.read_text()
        # Then
        assert "def _rgba" not in text
        assert "def _css_color" not in text
        assert "rgba(" not in text
