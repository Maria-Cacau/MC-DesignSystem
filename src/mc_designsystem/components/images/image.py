"""Imagem do design system."""

from collections.abc import Callable
from dataclasses import dataclass, replace

from PyQt6.QtCore import QByteArray, QRectF, Qt
from PyQt6.QtGui import QColor, QIcon, QImage, QPainter, QPixmap

from mc_designsystem.tokens import DSIcon

from ..icons._icon_paint import paint_icon

_PIXMAP_SCALE = 2


@dataclass(frozen=True)
class _DSImageConfig:
    tint: QColor | None = None
    width: int | None = None
    height: int | None = None
    keep_aspect: bool = True
    pad_right: int = 0


@dataclass(frozen=True)
class _DSIconSpec:
    icon: DSIcon
    size: int | None = None
    color: QColor | None = None
    offset_y: float = 0.0


class DSImage:
    """Imagem do design system: uma origem (ícone, arquivo, bytes ou pixmap) com tamanho e tinta opcionais.

    É imutável do ponto de vista de quem usa: `tinted`, `sized` e `resolved` devolvem uma nova
    imagem. Ícones são fonte e só viram pixmap onde o Qt exige um objeto (`QIcon`, `QPixmap`), o que
    pede `size` e `color` definidos. O pixmap é gerado sob demanda e guardado.

    ```python
    icon = DSImage.from_icon(DSIcon.CHECK)
    logo = DSImage.from_file("logo.png").sized(32, 32)
    button = DSButton("Salvar", image=icon)
    ```
    """

    def __init__(
        self,
        loader: Callable[[], QPixmap | None] | None = None,
        config: _DSImageConfig | None = None,
        icon_spec: _DSIconSpec | None = None,
    ) -> None:
        self._loader = loader
        self._config = config or _DSImageConfig()
        self._icon_spec = icon_spec
        self._cache: QPixmap | None = None

    @classmethod
    def from_icon(
        cls,
        icon: DSIcon,
        size: int | None = None,
        color: QColor | None = None,
        offset_y: float = 0.0,
    ) -> "DSImage":
        """Imagem de um ícone da fonte; `size`, `color` e `offset_y` (deslocamento vertical) são opcionais."""
        return cls(icon_spec=_DSIconSpec(icon, size, color, offset_y))

    @classmethod
    def from_file(cls, path: str) -> "DSImage":
        """Imagem carregada de um arquivo, sob demanda."""
        return cls(lambda: QPixmap(path))

    @classmethod
    def from_bytes(cls, data: bytes) -> "DSImage":
        """Imagem decodificada de bytes (PNG, JPEG etc.), sob demanda."""

        def load() -> QPixmap:
            pixmap = QPixmap()
            pixmap.loadFromData(QByteArray(data))
            return pixmap

        return cls(load)

    @classmethod
    def from_pixmap(cls, pixmap: QPixmap) -> "DSImage":
        """Imagem a partir de um `QPixmap` existente."""
        return cls(lambda: pixmap)

    @classmethod
    def blank(cls, width: int, height: int) -> "DSImage":
        """Imagem transparente de width×height pixels, sem origem; útil para reservar espaço onde o Qt exige um ícone."""

        def load() -> QPixmap:
            pixmap = QPixmap(width, height)
            pixmap.fill(Qt.GlobalColor.transparent)
            return pixmap

        return cls(load)

    def tinted(self, color: QColor) -> "DSImage":
        """Cópia com o pixmap pintado de `color`, preservando a transparência."""
        return DSImage(self._loader, replace(self._config, tint=color), self._icon_spec)

    def sized(self, width: int, height: int, keep_aspect: bool = True) -> "DSImage":
        """Redimensiona para a caixa lógica width×height; o resultado sai em 2x (alta resolução), mesmo para arquivos que entram em 1x."""
        config = replace(
            self._config, width=width, height=height, keep_aspect=keep_aspect
        )
        return DSImage(self._loader, config, self._icon_spec)

    def padded(self, right: int = 0) -> "DSImage":
        """Cópia com `right` pixels lógicos transparentes à direita; o espaço é aplicado depois do tamanho e da tinta."""
        return DSImage(
            self._loader, replace(self._config, pad_right=right), self._icon_spec
        )

    def resolved(self, size: int, color: QColor, offset_y: float = 0.0) -> "DSImage":
        """Preenche tamanho e cor ausentes de um ícone com os padrões do componente; o que já foi definido em `from_icon` prevalece. Imagens que não são ícone voltam inalteradas."""
        spec = self._icon_spec
        if spec is None:
            return self
        spec = replace(
            spec,
            size=spec.size or size,
            color=spec.color or color,
            offset_y=spec.offset_y or offset_y,
        )
        return DSImage(self._loader, self._config, spec)

    @property
    def is_icon(self) -> bool:
        """Se a imagem é um ícone da fonte."""
        return self._icon_spec is not None

    @property
    def icon_glyph(self) -> DSIcon | None:
        """Ícone da fonte, ou `None` se a imagem não é um ícone."""
        return self._icon_spec.icon if self._icon_spec is not None else None

    @property
    def icon_size(self) -> int | None:
        """Tamanho definido no ícone, ou `None` quando ainda não foi definido."""
        return self._icon_spec.size if self._icon_spec is not None else None

    @property
    def icon_color(self) -> QColor | None:
        """Cor definida no ícone, ou `None` quando ainda não foi definida."""
        return self._icon_spec.color if self._icon_spec is not None else None

    @property
    def icon_offset_y(self) -> float:
        """Deslocamento vertical do ícone, em pixels."""
        return self._icon_spec.offset_y if self._icon_spec is not None else 0.0

    @property
    def pixmap(self) -> QPixmap | None:
        """Pixmap da imagem, ou `None` se ela está vazia ou não carregou."""
        if self._cache is None:
            self._cache = self._build()
        return self._cache

    @property
    def icon(self) -> QIcon:
        """A imagem como `QIcon`; vazio se não há pixmap."""
        pixmap = self.pixmap
        return QIcon(pixmap) if pixmap is not None else QIcon()

    @property
    def image(self) -> QImage | None:
        """A imagem como `QImage`, ou `None` se não há pixmap."""
        pixmap = self.pixmap
        return pixmap.toImage() if pixmap is not None else None

    @property
    def has_image(self) -> bool:
        """Se há um pixmap utilizável."""
        return self.pixmap is not None

    def clear(self) -> None:
        """Esvazia a imagem: remove origem, ícone e cache."""
        self._loader = None
        self._icon_spec = None
        self._cache = None

    @staticmethod
    def _rasterize_icon(spec: _DSIconSpec) -> QPixmap:
        if spec.size is None or spec.color is None:
            raise ValueError(
                "Imagem de ícone precisa de size e color para virar pixmap; use from_icon(icon, size, color) ou resolved()."
            )
        size = int(spec.size)
        pixmap = QPixmap(size * _PIXMAP_SCALE, size * _PIXMAP_SCALE)
        pixmap.setDevicePixelRatio(_PIXMAP_SCALE)
        pixmap.fill(Qt.GlobalColor.transparent)
        painter = QPainter(pixmap)
        paint_icon(
            painter, QRectF(0, spec.offset_y, size, size), spec.icon, size, spec.color
        )
        painter.end()
        return pixmap

    def _build(self) -> QPixmap | None:
        if self._icon_spec is not None:
            pixmap = self._rasterize_icon(self._icon_spec)
        elif self._loader is not None:
            pixmap = self._loader()
        else:
            return None
        if pixmap is None or pixmap.isNull():
            return None
        config = self._config
        if config.width is not None and config.height is not None:
            mode = (
                Qt.AspectRatioMode.KeepAspectRatio
                if config.keep_aspect
                else Qt.AspectRatioMode.IgnoreAspectRatio
            )
            pixmap = pixmap.scaled(
                config.width * _PIXMAP_SCALE,
                config.height * _PIXMAP_SCALE,
                mode,
                Qt.TransformationMode.SmoothTransformation,
            )
            pixmap.setDevicePixelRatio(_PIXMAP_SCALE)
        if config.tint is not None:
            pixmap = self._tint(pixmap, config.tint)
        if config.pad_right:
            pixmap = self._pad_right(pixmap, config.pad_right)
        return pixmap

    @staticmethod
    def _pad_right(pixmap: QPixmap, width: int) -> QPixmap:
        ratio = pixmap.devicePixelRatio()
        padded = QPixmap(pixmap.width() + round(width * ratio), pixmap.height())
        padded.setDevicePixelRatio(ratio)
        padded.fill(Qt.GlobalColor.transparent)
        painter = QPainter(padded)
        painter.drawPixmap(0, 0, pixmap)
        painter.end()
        return padded

    @staticmethod
    def _tint(pixmap: QPixmap, color: QColor) -> QPixmap:
        tinted = QPixmap(pixmap)
        painter = QPainter(tinted)
        painter.setCompositionMode(QPainter.CompositionMode.CompositionMode_SourceIn)
        painter.fillRect(tinted.rect(), color)
        painter.end()
        return tinted
