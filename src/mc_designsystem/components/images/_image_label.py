"""Rótulo que exibe uma `DSImage`."""

from typing import override

from PyQt6.QtGui import QColor, QPixmap

from mc_designsystem.tokens import DSIcon, DSIconSize

from ..icons._icon_label import DSIconLabel
from ..icons._icon_paint import glyph, icon_font
from .image import DSImage
from .imageable import DSImageable


class DSImageLabel(DSImageable, DSIconLabel):
    """Rótulo que mostra uma `DSImage`: ícone como glifo da fonte, qualquer outra imagem como pixmap.

    `size` e `color` são os padrões do componente; tamanho e cor definidos na própria imagem
    prevalecem sobre eles.
    """

    _explicit_color: QColor | None = None

    def __init__(
        self,
        image: DSImage,
        size: DSIconSize,
        color: QColor,
        parent=None,
        *,
        identifier: str | None = None,
    ) -> None:
        super().__init__(
            image.icon_glyph or DSIcon.MONITOR,
            size,
            color,
            identifier=identifier,
            parent=parent,
        )
        self._init_imageable(image)
        self._default_size = int(size)
        self._default_color = color
        self._apply_image()

    def _apply_image(self) -> None:
        image = self.image
        size = image.icon_size or self._default_size
        self._explicit_color = image.icon_color
        self.setFixedSize(size, size)
        if image.is_icon:
            self.setPixmap(QPixmap())
            self.setFont(icon_font(size))
            self.setText(glyph(image.icon_glyph))
        else:
            self.setText("")
            pixmap = image.sized(size, size).pixmap
            self.setPixmap(pixmap if pixmap is not None else QPixmap())
        self.set_color(self._default_color)

    @override
    def set_color(self, color: QColor) -> None:
        self._default_color = color
        super().set_color(self._explicit_color or color)
