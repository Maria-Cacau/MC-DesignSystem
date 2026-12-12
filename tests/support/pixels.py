from PyQt6.QtGui import QImage


def ink(image: QImage) -> int:
    return sum(
        1
        for x in range(image.width())
        for y in range(image.height())
        if image.pixelColor(x, y).alpha() > 0
    )


def ink_bounds(image: QImage, is_ink) -> tuple[int, int, int, int] | None:
    """Left, top, right and bottom (inclusive) of the pixels whose color satisfies `is_ink`."""
    points = [
        (x, y)
        for x in range(image.width())
        for y in range(image.height())
        if is_ink(image.pixelColor(x, y))
    ]
    if not points:
        return None
    xs, ys = zip(*points, strict=True)
    return min(xs), min(ys), max(xs), max(ys)
