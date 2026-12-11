from collections.abc import Callable
from dataclasses import dataclass, replace

from PyQt6.QtCore import QByteArray, QRectF, Qt
from PyQt6.QtGui import QColor, QIcon, QImage, QPainter, QPixmap

from maria_cacau import asset
from maria_cacau.design_system.v6.tokens import DSIcon

from ..icons._icon_paint import paint_icon
from .assets import DSImageAsset

_PIXMAP_SCALE = 2


@dataclass(frozen=True)
class _DSImageConfig:
    tint: QColor | None = None
    width: int | None = None
    height: int | None = None
    keep_aspect: bool = True


class DSImage:
    """Origem + configuração de uma imagem. Ícones são fonte: só viram imagem onde o Qt exige um objeto (QIcon, QPixmap)."""

    def __init__(self, loader: Callable[[], QPixmap | None] | None = None, config: _DSImageConfig | None = None) -> None:
        self._loader = loader
        self._config = config or _DSImageConfig()
        self._cache: QPixmap | None = None

    @classmethod
    def from_icon(cls, icon: DSIcon, size: int, color: QColor, offset_y: float = 0.0) -> "DSImage":
        def load() -> QPixmap:
            pixmap = QPixmap(int(size) * _PIXMAP_SCALE, int(size) * _PIXMAP_SCALE)
            pixmap.setDevicePixelRatio(_PIXMAP_SCALE)
            pixmap.fill(Qt.GlobalColor.transparent)
            painter = QPainter(pixmap)
            paint_icon(painter, QRectF(0, offset_y, size, size), icon, size, color)
            painter.end()
            return pixmap

        return cls(load)

    @classmethod
    def from_asset(cls, asset_file: DSImageAsset) -> "DSImage":
        return cls.from_file(asset(asset_file.value))

    @classmethod
    def from_file(cls, path: str) -> "DSImage":
        return cls(lambda: QPixmap(path))

    @classmethod
    def from_bytes(cls, data: bytes) -> "DSImage":
        def load() -> QPixmap:
            pixmap = QPixmap()
            pixmap.loadFromData(QByteArray(data))
            return pixmap

        return cls(load)

    @classmethod
    def from_pixmap(cls, pixmap: QPixmap) -> "DSImage":
        return cls(lambda: pixmap)

    def tinted(self, color: QColor) -> "DSImage":
        return DSImage(self._loader, replace(self._config, tint=color))

    def sized(self, width: int, height: int, keep_aspect: bool = True) -> "DSImage":
        """Redimensiona para a caixa lógica width×height; o resultado sai em 2x (alta resolução), mesmo para arquivos que entram em 1x."""
        return DSImage(self._loader, replace(self._config, width=width, height=height, keep_aspect=keep_aspect))

    @property
    def pixmap(self) -> QPixmap | None:
        if self._cache is None:
            self._cache = self._build()
        return self._cache

    @property
    def icon(self) -> QIcon:
        pixmap = self.pixmap
        return QIcon(pixmap) if pixmap is not None else QIcon()

    @property
    def image(self) -> QImage | None:
        pixmap = self.pixmap
        return pixmap.toImage() if pixmap is not None else None

    @property
    def has_image(self) -> bool:
        return self.pixmap is not None

    def clear(self) -> None:
        self._loader = None
        self._cache = None

    def _build(self) -> QPixmap | None:
        if self._loader is None:
            return None
        pixmap = self._loader()
        if pixmap is None or pixmap.isNull():
            return None
        config = self._config
        if config.width is not None and config.height is not None:
            mode = Qt.AspectRatioMode.KeepAspectRatio if config.keep_aspect else Qt.AspectRatioMode.IgnoreAspectRatio
            pixmap = pixmap.scaled(
                config.width * _PIXMAP_SCALE, config.height * _PIXMAP_SCALE, mode, Qt.TransformationMode.SmoothTransformation
            )
            pixmap.setDevicePixelRatio(_PIXMAP_SCALE)
        if config.tint is not None:
            pixmap = self._tint(pixmap, config.tint)
        return pixmap

    @staticmethod
    def _tint(pixmap: QPixmap, color: QColor) -> QPixmap:
        tinted = QPixmap(pixmap)
        painter = QPainter(tinted)
        painter.setCompositionMode(QPainter.CompositionMode.CompositionMode_SourceIn)
        painter.fillRect(tinted.rect(), color)
        painter.end()
        return tinted
