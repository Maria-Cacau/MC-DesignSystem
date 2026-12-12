from PyQt6.QtCore import QRectF
from PyQt6.QtGui import QColor, QPainter
from PyQt6.QtWidgets import QAbstractButton

from mc_designsystem.components import DSButtonBase, DSImage
from mc_designsystem.tokens import TYPOGRAPHY

CONTENT_COLOR = QColor("#336699")


class ButtonBaseHostMock(DSButtonBase, QAbstractButton):
    """Minimal DSButtonBase host: a fixed content color and a paint that draws only the content."""

    def __init__(self, text: str = "", image: DSImage | None = None):
        super().__init__(None)
        self.setText(text)
        self.image = image
        self._init_button_base(TYPOGRAPHY.body, None)

    def _content_color(self, state):
        return CONTENT_COLOR

    def paintEvent(self, event):
        painter = QPainter(self)
        self._paint_content(painter, QRectF(self.rect()), self.image)
        painter.end()


class ButtonBaseHostSpy(ButtonBaseHostMock):
    """ButtonBaseHostMock that records where the image is placed instead of drawing it."""

    def __init__(self, text: str = "", image: DSImage | None = None):
        super().__init__(text, image)
        self.image_calls = []

    def _paint_image(self, painter, rect, image, left):
        self.image_calls.append((QRectF(rect), left))


class ButtonBaseCheckedSpy(ButtonBaseHostMock):
    """ButtonBaseHostMock whose visual "checked" is set by the test, apart from `isChecked()`."""

    visually_checked = False

    def _is_visually_checked(self):
        return self.visually_checked


class ButtonBaseAbstractHost(DSButtonBase, QAbstractButton):
    """DSButtonBase host that leaves `_content_color` unimplemented."""

    def __init__(self):
        super().__init__(None)
        self._init_button_base(TYPOGRAPHY.body, None)
