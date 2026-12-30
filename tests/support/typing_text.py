"""Typing of any character in a field."""

from PyQt6.QtCore import QEvent, Qt
from PyQt6.QtGui import QKeyEvent
from PyQt6.QtWidgets import QApplication


def type_into(line, text):
    """One key press per character; `keyClicks` aborts the process on accented ones."""
    for character in text:
        event = QKeyEvent(
            QEvent.Type.KeyPress,
            Qt.Key.Key_unknown,
            Qt.KeyboardModifier.NoModifier,
            character,
        )
        QApplication.sendEvent(line, event)
