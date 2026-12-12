from PyQt6.QtCore import QRect
from PyQt6.QtGui import QColor, QImage
from PyQt6.QtWidgets import QWidget

from tests.support.charts import close
from tests.support.pixels import ink_bounds

WHITE = QColor("white")


def render(widget: QWidget, width: int = 400) -> QImage:
    """Renders the widget at its size hint height over white."""
    widget.resize(width, max(widget.sizeHint().height(), 1))
    image = QImage(widget.size(), QImage.Format.Format_ARGB32)
    image.fill(WHITE)
    widget.render(image)
    return image


def region_bounds(
    image: QImage, rect: QRect, color: QColor, tolerance: int = 2
) -> tuple[int, int, int, int] | None:
    """Bounds of the pixels of `color` inside `rect`, or `None` when it has none."""
    cropped = image.copy(rect)
    bounds = ink_bounds(cropped, lambda pixel: close(pixel, color, tolerance))
    if bounds is None:
        return None
    left, top, right, bottom = bounds
    return (
        left + rect.left(),
        top + rect.top(),
        right + rect.left(),
        bottom + rect.top(),
    )
