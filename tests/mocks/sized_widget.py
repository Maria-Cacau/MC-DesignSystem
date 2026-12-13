from PyQt6.QtCore import QSize
from PyQt6.QtWidgets import QWidget


class SizedWidgetStub(QWidget):
    """Plain widget that reports a fixed `sizeHint`, which a bare `QWidget` does not."""

    def __init__(self, width: int, height: int):
        super().__init__()
        self._hint = QSize(width, height)

    def sizeHint(self):
        return self._hint
