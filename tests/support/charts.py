from PyQt6.QtGui import QColor, QImage

from mc_designsystem.components import DSBarChart


def render(chart: DSBarChart, width: int = 400) -> QImage:
    """Renders the chart at its size hint height over the background the widget paints itself."""
    chart.resize(width, max(chart.sizeHint().height(), 1))
    image = QImage(chart.size(), QImage.Format.Format_ARGB32)
    image.fill(QColor("white"))
    chart.render(image)
    return image


def colored_run(image: QImage, y: int, color: QColor, start: int, end: int) -> int:
    """Number of pixels in row `y`, between `start` and `end`, that match `color` within a rounding step."""
    return sum(
        1
        for x in range(start, end)
        if all(
            abs(a - b) <= 2
            for a, b in zip(
                image.pixelColor(x, y).getRgb()[:3], color.getRgb()[:3], strict=True
            )
        )
    )


def background(image: QImage) -> QColor:
    """The widget background: the pixel of the top right corner, which no chart content reaches."""
    return image.pixelColor(image.width() - 1, 0)


def close(a: QColor, b: QColor, tolerance: int = 2) -> bool:
    """Whether two colors differ by at most `tolerance` on each channel."""
    return all(
        abs(x - y) <= tolerance
        for x, y in zip(a.getRgb()[:3], b.getRgb()[:3], strict=True)
    )
