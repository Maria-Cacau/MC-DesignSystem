"""State techniques of the snapshot stories, applied after the widget is shown."""

from PyQt6.QtCore import QPoint, Qt
from PyQt6.QtTest import QTest
from PyQt6.QtWidgets import QLineEdit, QPlainTextEdit, QTextEdit, QWidget


def hover(target: QWidget, pos: QPoint | None = None) -> None:
    """Moves the mouse over `target` (its center unless `pos` is given)."""
    QTest.mouseMove(target, pos if pos is not None else target.rect().center())


def focus(target: QWidget) -> None:
    """Gives keyboard focus to `target`, as a Tab key would, without a text caret.

    The caret blinks on a timer, so a capture would randomly include it or not. A line edit
    draws no caret while read-only; a text edit does with a zero-width caret.
    """
    target.setFocus(Qt.FocusReason.TabFocusReason)
    if isinstance(target, QLineEdit):
        target.setReadOnly(True)
    elif isinstance(target, QPlainTextEdit | QTextEdit):
        target.setCursorWidth(0)
