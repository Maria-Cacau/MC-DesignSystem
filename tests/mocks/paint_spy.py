from PyQt6.QtCore import QEvent, QObject
from PyQt6.QtWidgets import QWidget


class PaintSpy(QObject):
    """Event filter that counts the paint events a widget receives."""

    def __init__(self, widget: QWidget):
        super().__init__(widget)
        self.count = 0
        widget.installEventFilter(self)

    def eventFilter(self, watched, event):
        if event.type() is QEvent.Type.Paint:
            self.count += 1
        return False
