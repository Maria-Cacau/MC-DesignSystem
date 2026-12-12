from PyQt6.QtCore import QRect
from PyQt6.QtGui import QColor, QImage
from PyQt6.QtWidgets import QWidget

from tests.support.charts import background
from tests.support.pixels import ink_bounds

WHITE = QColor("white")
NO_INK_DISTANCE = 40


def render(widget: QWidget, width: int = 400) -> QImage:
    """Renders the widget at its size hint height over white."""
    widget.resize(width, max(widget.sizeHint().height(), 1))
    image = QImage(widget.size(), QImage.Format.Format_ARGB32)
    image.fill(WHITE)
    widget.render(image)
    return image


def distance(a: QColor, b: QColor) -> float:
    """Euclidean distance between two colors in RGB."""
    return (
        sum((x - y) ** 2 for x, y in zip(a.getRgb()[:3], b.getRgb()[:3], strict=True))
        ** 0.5
    )


def nearest(color: QColor, candidates: list[QColor]) -> QColor:
    """The candidate with the smallest RGB distance to `color`."""
    return min(candidates, key=lambda candidate: distance(color, candidate))


def ink_color(image: QImage, rect: QRect) -> QColor | None:
    """The pixel of `rect` farthest from the background, or `None` when nothing is drawn.

    Antialiasing and font hinting change how close a thin glyph gets to its pure color,
    so callers classify this color against the plausible alternatives instead of
    comparing it with an exact value.
    """
    cropped = image.copy(rect)
    base = background(image)
    pixels = (
        cropped.pixelColor(x, y)
        for x in range(cropped.width())
        for y in range(cropped.height())
    )
    farthest = max(pixels, key=lambda pixel: distance(pixel, base), default=None)
    if farthest is None or distance(farthest, base) < NO_INK_DISTANCE:
        return None
    return farthest


def region_bounds(image: QImage, rect: QRect) -> tuple[int, int, int, int] | None:
    """Bounds of the pixels that differ from the background inside `rect`, or `None`."""
    base = background(image)
    bounds = ink_bounds(
        image.copy(rect), lambda pixel: distance(pixel, base) >= NO_INK_DISTANCE
    )
    if bounds is None:
        return None
    left, top, right, bottom = bounds
    return (
        left + rect.left(),
        top + rect.top(),
        right + rect.left(),
        bottom + rect.top(),
    )
