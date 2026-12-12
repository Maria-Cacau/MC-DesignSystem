import pytest
from PyQt6.QtGui import QColor

from mc_designsystem.tokens import qss_color, with_alpha


@pytest.mark.parametrize(
    ("color", "expected"),
    [
        (QColor(10, 20, 30), "rgba(10, 20, 30, 255)"),
        (QColor(10, 20, 30, 40), "rgba(10, 20, 30, 40)"),
        (QColor(1, 2, 3, 0), "rgba(1, 2, 3, 0)"),
    ],
    ids=["opaque", "with-alpha", "zero-alpha"],
)
def test_qss_color(color, expected):
    assert qss_color(color) == expected


def test_with_alpha_returns_new_color_and_keeps_original():
    original = QColor(10, 20, 30)
    result = with_alpha(original, 0.2)
    assert result is not original
    assert result.alphaF() == pytest.approx(0.2, abs=0.01)
    assert original.alpha() == 255
