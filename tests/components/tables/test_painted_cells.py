"""Scenarios of the table cells (components/tables/_internal/painted_cells.py):

- Option places the content by the alignment
- Text cell size follows the text
- Text cell cuts the text that does not fit
- Text cell with wrap is taller in a narrow width
- Badge cell gives the badge text and ignores other values
- Badge cell paints with the same arguments as DSBadge, corner included
"""

import pytest
from PyQt6.QtCore import QPoint, QRect, QSize, Qt
from PyQt6.QtGui import QColor, QImage, QPainter

from mc_designsystem.components import (
    DSBadge,
    DSTableBadge,
)
from mc_designsystem.components.badges import badge as badge_module
from mc_designsystem.components.tables._internal import painted_cells
from mc_designsystem.components.tables._internal.painted_cells import (
    DSBadgeCell,
    DSCellOption,
    DSTextCell,
)
from mc_designsystem.tokens import DSCorner, DSLabelStyle, DSPalette, DSStatusType
from tests.support.pixels import ink_bounds
from tests.support.values import BLUE

ALIGN = Qt.AlignmentFlag


def option(align=ALIGN.AlignLeft) -> DSCellOption:
    return DSCellOption(DSPalette(), align)


def painted(cell, value, size: QSize) -> QImage:
    image = QImage(size, QImage.Format.Format_ARGB32_Premultiplied)
    image.fill(Qt.GlobalColor.transparent)
    painter = QPainter(image)
    cell.paint(painter, QRect(QPoint(0, 0), size), value, option())
    painter.end()
    return image


class TestCellOption:
    @pytest.mark.parametrize(
        ("align", "left"),
        [(ALIGN.AlignLeft, 10), (ALIGN.AlignHCenter, 50), (ALIGN.AlignRight, 90)],
        ids=["left", "center", "right"],
    )
    def test_option_places_the_content_by_the_alignment(self, align, left):
        # When
        placed = option(align).place(QRect(10, 0, 100, 40), QSize(20, 10))
        # Then
        assert placed == QRect(left, 15, 20, 10)


class TestTextCell:
    def test_text_cell_size_follows_the_text(self, qapp):
        # Given
        cell = DSTextCell(DSLabelStyle.body)
        # When / Then
        assert cell.size("a longer text").width() > cell.size("a").width()
        assert cell.text(None) == ""

    def test_text_cell_cuts_the_text_that_does_not_fit(self, qapp):
        # When
        image = painted(DSTextCell(), "word " * 20, QSize(60, 30))
        # Then
        bounds = ink_bounds(image, lambda color: color.alpha() > 0)
        assert bounds is not None
        assert bounds[2] < 60

    def test_text_cell_with_wrap_is_taller_in_a_narrow_width(self, qapp):
        # Given
        cell = DSTextCell(wrap=True)
        text = "word " * 10
        # When / Then
        assert cell.wrapped_height(text, 60) > cell.wrapped_height(text, 1000)


class TestBadgeCell:
    def test_badge_cell_gives_the_badge_text_and_ignores_other_values(self, qapp):
        # Given
        cell = DSBadgeCell()
        # When / Then
        assert cell.text(DSTableBadge("Pago")) == "Pago"
        assert cell.text("") == ""
        assert cell.size("").width() == 0
        assert ink_bounds(painted(cell, "", QSize(40, 40)), QColor.alpha) is None

    @pytest.mark.parametrize(
        "value",
        [
            DSTableBadge("Pago", DSStatusType.SUCCESS),
            DSTableBadge("Pago", accent=BLUE),
            DSTableBadge("Pago", dot=False),
            DSTableBadge("Pago", DSStatusType.SUCCESS, corner=DSCorner.SQUARE),
        ],
        ids=["status", "accent", "neutral", "square"],
    )
    def test_badge_cell_paints_with_the_same_arguments_as_the_badge(
        self, qtbot, monkeypatch, value
    ):
        # Given
        calls = []
        for module in (badge_module, painted_cells):
            monkeypatch.setattr(
                module,
                "ds_paint_badge",
                lambda painter, *args: calls.append(args),
            )
        badge = DSBadge(
            value.text, value.status, value.accent, value.dot, corner=value.corner
        )
        qtbot.addWidget(badge)
        size = badge.sizeHint()
        badge.resize(size)
        # When
        badge.grab()
        painted(DSBadgeCell(), value, size)
        # Then
        assert DSBadgeCell().size(value) == size
        assert calls[0] == calls[-1]
        assert len(calls) == 2
