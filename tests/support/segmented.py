"""Reference geometry of DSSegmented: the formula the options were painted with."""

from PyQt6.QtCore import QRect


def reference_option_rects(width: int, height: int, count: int, border: int = 1):
    """Option rects of a strip `width` x `height`, each border rounded on the accumulated position."""
    content_width = width - 2 * border
    step = (content_width - border * (count - 1)) / count + border
    rects = []
    for index in range(count):
        left = round(border + index * step)
        right = round(border + (index + 1) * step - border)
        rects.append(QRect(left, border, right - left, height - 2 * border))
    return rects
