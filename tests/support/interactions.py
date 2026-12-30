"""State techniques of the snapshot stories, applied after the widget is shown."""

from PyQt6.QtCore import QEvent, QPoint, QPointF, Qt
from PyQt6.QtGui import QEnterEvent, QHoverEvent, QMouseEvent
from PyQt6.QtWidgets import QApplication, QLineEdit, QPlainTextEdit, QTextEdit, QWidget


def hover(target: QWidget, pos: QPoint | None = None) -> None:
    """Puts `target` in the state of having the mouse over it (its center unless `pos` is given).

    Sends the events Qt sends when the mouse arrives. `QTest.mouseMove` moves the system cursor
    instead, and on Windows that movement may never reach the window.
    """
    place = pos if pos is not None else target.rect().center()
    # The mouse reaches the deepest widget at that place.
    child = target.childAt(place)
    if child is not None:
        place = child.mapFrom(target, place)
        target = child
    point = QPointF(place)
    window_point = target.mapTo(target.window(), point)
    screen_point = target.mapToGlobal(point)
    target.setAttribute(Qt.WidgetAttribute.WA_UnderMouse)
    QApplication.sendEvent(target, QEnterEvent(point, window_point, screen_point))
    if target.testAttribute(Qt.WidgetAttribute.WA_Hover):
        QApplication.sendEvent(
            target,
            QHoverEvent(
                QEvent.Type.HoverEnter, window_point, screen_point, QPointF(-1, -1)
            ),
        )
    QApplication.sendEvent(
        target,
        QMouseEvent(
            QEvent.Type.MouseMove,
            point,
            window_point,
            screen_point,
            Qt.MouseButton.NoButton,
            Qt.MouseButton.NoButton,
            Qt.KeyboardModifier.NoModifier,
        ),
    )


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
