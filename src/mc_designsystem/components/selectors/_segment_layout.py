"""Layout das opções do DSSegmented."""

from typing import override

from PyQt6.QtCore import QRect, QSize
from PyQt6.QtWidgets import QLayout, QLayoutItem, QWidget


class _DSSegmentLayout(QLayout):
    """Reparte a largura em fatias iguais separadas por `spacing`, arredondando cada borda.

    O arredondamento é feito sobre a posição acumulada, não sobre a largura de cada botão; assim
    a sobra de pixels cai sempre nas mesmas fronteiras, em qualquer largura.
    """

    def __init__(self, parent: QWidget) -> None:
        super().__init__(parent)
        self._items: list[QLayoutItem] = []

    @override
    def addItem(self, item: QLayoutItem) -> None:
        self._items.append(item)
        self.invalidate()

    @override
    def count(self) -> int:
        return len(self._items)

    @override
    def itemAt(self, index: int) -> QLayoutItem | None:
        return self._items[index] if 0 <= index < len(self._items) else None

    @override
    def takeAt(self, index: int) -> QLayoutItem | None:
        if not 0 <= index < len(self._items):
            return None
        self.invalidate()
        return self._items.pop(index)

    @override
    def sizeHint(self) -> QSize:
        return self._combined(QLayoutItem.sizeHint)

    @override
    def minimumSize(self) -> QSize:
        return self._combined(QLayoutItem.minimumSize)

    @override
    def setGeometry(self, rect: QRect) -> None:
        super().setGeometry(rect)
        count = len(self._items)
        if not count:
            return
        margins = self.contentsMargins()
        gap = self.spacing()
        content = rect.adjusted(
            margins.left(), margins.top(), -margins.right(), -margins.bottom()
        )
        step = (content.width() - gap * (count - 1)) / count + gap
        for index, item in enumerate(self._items):
            left = round(content.left() + index * step)
            right = round(content.left() + (index + 1) * step - gap)
            item.setGeometry(QRect(left, content.top(), right - left, content.height()))

    def _combined(self, measure) -> QSize:
        sizes = [measure(item) for item in self._items]
        margins = self.contentsMargins()
        gap = self.spacing()
        width = sum(size.width() for size in sizes) + gap * max(len(sizes) - 1, 0)
        height = max((size.height() for size in sizes), default=0)
        return QSize(
            width + margins.left() + margins.right(),
            height + margins.top() + margins.bottom(),
        )
