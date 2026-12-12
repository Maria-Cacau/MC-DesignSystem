"""State techniques of the snapshot stories, applied after the widget is shown."""

from PyQt6.QtCore import QPoint, Qt
from PyQt6.QtGui import QColor, QPixmap
from PyQt6.QtTest import QTest
from PyQt6.QtWidgets import QWidget

from mc_designsystem.components import DSImage


def hover(target: QWidget, pos: QPoint | None = None) -> None:
    """Moves the mouse over `target` (its center unless `pos` is given)."""
    QTest.mouseMove(target, pos if pos is not None else target.rect().center())


def focus(target: QWidget) -> None:
    """Gives keyboard focus to `target`, as a Tab key would."""
    target.setFocus(Qt.FocusReason.TabFocusReason)


def solid_image(color: str = "#7C5A3B", size: int = 40) -> DSImage:
    """Deterministic stand-in for a photo."""
    pixmap = QPixmap(size, size)
    pixmap.fill(QColor(color))
    return DSImage.from_pixmap(pixmap)
