"""Barra de progresso."""

from typing import override

from PyQt6.QtCore import QRectF, QSize
from PyQt6.QtGui import QBrush, QColor, QLinearGradient, QPainter, QPainterPath
from PyQt6.QtWidgets import QSizePolicy, QWidget

from mc_designsystem.helpers import DSIdentifiable
from mc_designsystem.motion import DSShimmerAnimation, DSSlideAnimation
from mc_designsystem.tokens import DSPalette, DSPaletteRole, with_alpha

from ..palette import DSPaletteable
from ._bar_paint import ds_paint_bar

_MAX_VALUE = 100.0
_SEGMENT_RATIO = 0.32
_SHIMMER_RATIO = 0.6
_SHIMMER_ALPHA = 0.45
_DEFAULT_HEIGHT = 4
_DEFAULT_LOADING_CYCLE_MS = 2000
_DEFAULT_SHIMMER_CYCLE_MS = 1500
_HINT_WIDTH = 120
_MIN_WIDTH = 16


class DSProgressBar(DSPaletteable, DSIdentifiable, QWidget):
    """Barra de progresso horizontal: trilho com um preenchimento proporcional ao `value`, de 0 a 100.

    Valores fora de 0 a 100 são limitados. Com `loading`, o valor fica em segundo plano e um trecho
    de 32% da largura desliza de uma ponta à outra e volta, enquanto o widget estiver visível; ao
    desligar, o valor volta a aparecer. As cores vêm da paleta: `fill` no preenchimento e
    `border_subtle` no trilho; `accent` troca só a do preenchimento, sem precisar de outra paleta.
    Com `shimmer`, um brilho (`palette.on_fill`) atravessa o preenchimento enquanto o valor está
    entre 0 e 100, para mostrar que a tarefa segue em andamento; em `loading` ele não aparece.
    `loading_cycle_ms` e `shimmer_cycle_ms` dão a duração de um ciclo de cada animação: menor é mais
    rápido. A altura é fixa (`bar_height`), o raio é metade dela e a largura é a que o layout der. Os
    atributos `slide` e `shimmer_animation` são as animações do `loading` e do brilho.

    Quando usar:
        - Para uma tarefa que demora mais de alguns segundos.
        - Com valor, quando dá para medir; com `loading`, quando não dá.

    Quando evitar:
        - Para uma espera curta: use o `LOADING` do `DSButton`.

    Acessibilidade:
        - A barra não tem texto: mostre ao lado o que está acontecendo e quanto falta.

    Args:
        height: Altura da barra, em pixels.

    ```python
    bar = DSProgressBar(35, shimmer=True)
    bar.set_value(60)
    bar.set_loading(True)
    ```
    """

    def __init__(
        self,
        value: float = 0,
        *,
        loading: bool = False,
        shimmer: bool = False,
        loading_cycle_ms: int = _DEFAULT_LOADING_CYCLE_MS,
        shimmer_cycle_ms: int = _DEFAULT_SHIMMER_CYCLE_MS,
        accent: QColor | None = None,
        height: int = _DEFAULT_HEIGHT,
        palette: DSPalette | None = None,
        parent=None,
        identifier: str | None = None,
    ) -> None:
        super().__init__(parent)
        self._setup_palette(palette)
        self._value = self._clamp(value)
        self._loading = loading
        self._shimmer = shimmer
        self._accent = accent
        self._bar_height = height
        self._position = 0.0
        self._shimmer_position = 0.0
        self.slide = DSSlideAnimation(self, self._set_position, loading_cycle_ms)
        self.shimmer_animation = DSShimmerAnimation(
            self, self._set_shimmer_position, shimmer_cycle_ms
        )
        self.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        self._apply_height()
        self._apply_animations()
        self._init_identifier(identifier)

    # ── API pública ──────────────────────────────────────────────────────────

    @property
    def value(self) -> float:
        """Progresso, de 0 a 100."""
        return self._value

    @property
    def loading(self) -> bool:
        """Se a barra mostra o trecho deslizante no lugar do valor."""
        return self._loading

    @property
    def shimmer(self) -> bool:
        """Se o brilho sobre o preenchimento está ligado."""
        return self._shimmer

    @property
    def loading_cycle_ms(self) -> int:
        """Duração de uma ida e volta do `loading`, em milissegundos."""
        return self.slide.cycle_ms

    @property
    def shimmer_cycle_ms(self) -> int:
        """Duração de uma passada do brilho, em milissegundos."""
        return self.shimmer_animation.cycle_ms

    @property
    def accent(self) -> QColor | None:
        """Cor própria do preenchimento, quando houver."""
        return self._accent

    @property
    def bar_height(self) -> int:
        """Altura da barra, em pixels."""
        return self._bar_height

    def set_value(self, value: float) -> None:
        """Define o progresso, limitado a 0 e 100; em `loading` só guarda, sem sair do estado."""
        self._value = self._clamp(value)
        self._apply_animations()
        self.update()

    def set_loading(self, loading: bool) -> None:
        """Liga ou desliga o trecho deslizante; desligado, o valor volta a aparecer."""
        self._loading = loading
        self._apply_animations()
        self.update()

    def set_shimmer(self, shimmer: bool) -> None:
        """Liga ou desliga o brilho sobre o preenchimento."""
        self._shimmer = shimmer
        self._apply_animations()
        self.update()

    def set_loading_cycle_ms(self, cycle_ms: int) -> None:
        """Altera a duração de uma ida e volta do `loading`, em milissegundos."""
        self.slide.set_cycle_ms(cycle_ms)

    def set_shimmer_cycle_ms(self, cycle_ms: int) -> None:
        """Altera a duração de uma passada do brilho, em milissegundos."""
        self.shimmer_animation.set_cycle_ms(cycle_ms)

    def set_accent(self, accent: QColor | None) -> None:
        """Define a cor do preenchimento; `None` volta a `palette.fill`."""
        self._accent = accent
        self.update()

    def set_bar_height(self, height: int) -> None:
        """Altera a altura da barra, em pixels; o raio acompanha."""
        self._bar_height = height
        self._apply_height()
        self.updateGeometry()
        self.update()

    @override
    def sizeHint(self) -> QSize:
        return QSize(_HINT_WIDTH, self._bar_height)

    @override
    def minimumSizeHint(self) -> QSize:
        return QSize(_MIN_WIDTH, self._bar_height)

    @override
    def paintEvent(self, event) -> None:
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        track = QRectF(0, 0, self.width(), self._bar_height)
        radius = self._bar_height / 2
        ds_paint_bar(
            painter, track, self.palette.color(DSPaletteRole.BORDER_SUBTLE), radius
        )
        fill = self._fill_rect(track)
        if fill.width() < track.height():
            clip = QPainterPath()
            clip.addRoundedRect(track, radius, radius)
            painter.setClipPath(clip)
        ds_paint_bar(painter, fill, self._accent or self.palette.fill, radius)
        if self.shimmer_animation.enabled:
            ds_paint_bar(painter, fill, self._shimmer_brush(fill), radius)

    # ── Interno ──────────────────────────────────────────────────────────────

    def _apply_palette(self) -> None:
        self.update()

    def _apply_height(self) -> None:
        self.setFixedHeight(self._bar_height)

    def _apply_animations(self) -> None:
        in_progress = 0 < self._value < _MAX_VALUE
        self.slide.set_enabled(self._loading)
        self.shimmer_animation.set_enabled(
            self._shimmer and not self._loading and in_progress
        )

    def _shimmer_brush(self, fill: QRectF) -> QBrush:
        width = fill.width() * _SHIMMER_RATIO
        left = fill.left() - width + (fill.width() + width) * self._shimmer_position
        gradient = QLinearGradient(left, 0, left + width, 0)
        gradient.setColorAt(0.0, with_alpha(self.palette.on_fill, 0.0))
        gradient.setColorAt(0.5, with_alpha(self.palette.on_fill, _SHIMMER_ALPHA))
        gradient.setColorAt(1.0, with_alpha(self.palette.on_fill, 0.0))
        return QBrush(gradient)

    def _fill_rect(self, track: QRectF) -> QRectF:
        if not self._loading:
            return QRectF(
                track.left(),
                track.top(),
                track.width() * self._value / _MAX_VALUE,
                track.height(),
            )
        width = track.width() * _SEGMENT_RATIO
        left = track.left() + (track.width() - width) * self._position
        return QRectF(left, track.top(), width, track.height())

    def _set_shimmer_position(self, position: float) -> None:
        self._shimmer_position = position
        self.update()

    def _set_position(self, position: float) -> None:
        self._position = position
        self.update()

    @staticmethod
    def _clamp(value: float) -> float:
        return min(max(float(value), 0.0), _MAX_VALUE)
