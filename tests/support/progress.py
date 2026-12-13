from PyQt6.QtGui import QColor, QImage

from mc_designsystem.components import DSProgressBar


def render(bar: DSProgressBar, width: int = 100) -> QImage:
    """Renders the bar at `width` over a white background."""
    bar.resize(width, bar.bar_height)
    image = QImage(bar.size(), QImage.Format.Format_ARGB32)
    image.fill(QColor("white"))
    bar.render(image)
    return image


def painted_columns(image: QImage, color: QColor, y: int) -> list[int]:
    """Columns of row `y` whose pixel matches `color` within a rounding step."""
    return [
        x
        for x in range(image.width())
        if all(
            abs(a - b) <= 2
            for a, b in zip(
                image.pixelColor(x, y).getRgb()[:3], color.getRgb()[:3], strict=True
            )
        )
    ]
