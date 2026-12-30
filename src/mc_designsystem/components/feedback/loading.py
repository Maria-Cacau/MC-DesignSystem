"""Carregamento com animação."""

from typing import override

from PyQt6.QtCore import QPointF, Qt
from PyQt6.QtGui import QHideEvent, QMovie, QPainter, QPaintEvent, QShowEvent
from PyQt6.QtWidgets import QVBoxLayout, QWidget

from mc_designsystem.helpers import (
    DSIdentifiable,
    DSIdentifierPart,
    ds_apply_part_name,
)
from mc_designsystem.tokens import LAYOUT, DSLabelStyle, DSPalette

from ..images.animation import DSAnimation
from ..label import DSLabel
from ..palette import DSPaletteable

_DEFAULT_WIDTH = 96
_DEFAULT_HEIGHT = 64
_TEXT_GAP = LAYOUT.space16


class DSLoading(DSPaletteable, DSIdentifiable, QWidget):
    """Carregamento: a animação escolhida por quem usa, centralizada, com um texto opcional abaixo.

    A animação repete sem parar, mesmo que o arquivo tenha um número finito de voltas, e mantém a
    proporção dentro da caixa de `width` por `height`. Escondido, o componente não avança quadros;
    ao voltar, só continua se não estiver pausado. Não desenha fundo: o que fica atrás é escolha de
    quem usa.

    Quando usar:
        - Para a espera de uma tela ou área inteira, quando não dá para medir o progresso.

    Quando evitar:
        - Quando dá para medir o progresso: use `DSProgressBar`.
        - Para a espera de uma ação: use o `LOADING` do `DSButton`.

    Acessibilidade:
        - A animação não é descrita: diga em `text` o que está sendo carregado.

    Args:
        width: Largura da caixa da animação, em pixels.
        height: Altura da caixa da animação, em pixels.

    ```python
    loading = DSLoading(DSAnimation.from_file("carregando.gif"), text="Carregando pedidos")
    loading.pause()
    loading.play()
    ```
    """

    _IDENTIFIER_PARTS = (DSIdentifierPart.ANIMATION, DSIdentifierPart.TEXT)

    def __init__(
        self,
        animation: DSAnimation,
        width: int = _DEFAULT_WIDTH,
        height: int = _DEFAULT_HEIGHT,
        text: str | None = None,
        palette: DSPalette | None = None,
        parent=None,
        *,
        identifier: str | None = None,
    ) -> None:
        super().__init__(parent)
        self._setup_palette(palette)
        self._playing = True
        self._shown = False
        self._movie: QMovie | None = None

        self._frame = _DSMovieFrame()
        self._label = DSLabel("", DSLabelStyle.body, 0)
        self._label.alignment_flag = Qt.AlignmentFlag.AlignCenter

        self._apply_palette()

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(_TEXT_GAP)
        layout.addStretch()
        layout.addWidget(self._frame, 0, Qt.AlignmentFlag.AlignHCenter)
        layout.addWidget(self._label)
        layout.addStretch()

        self.set_animation_size(width, height)
        self.set_text(text)
        self.set_animation(animation)
        self._init_identifier(identifier)

    # ── API pública ──────────────────────────────────────────────────────────

    @property
    def animation(self) -> DSAnimation:
        """Animação em exibição."""
        return self._animation

    def set_animation(self, animation: DSAnimation) -> None:
        """Troca a animação, do começo, mantendo tocando ou pausada."""
        if self._movie is not None:
            self._movie.stop()
            self._movie.deleteLater()
        self._animation = animation
        movie = self._movie = animation.movie(self._frame)
        self._frame.movie = movie
        movie.frameChanged.connect(lambda _: self._frame.update())
        # Arquivo com voltas finitas recomeça; com um quadro só, recomeçar giraria à toa.
        if movie.frameCount() != 1:
            movie.finished.connect(movie.start)
        # `start` carrega o primeiro quadro, mesmo que a animação fique pausada.
        movie.start()
        self._sync()
        self._frame.update()

    @property
    def is_playing(self) -> bool:
        """Se a animação está tocando, ou volta a tocar quando o componente aparecer."""
        return self._playing

    def play(self) -> None:
        """Continua a animação de onde parou."""
        self._playing = True
        self._sync()

    def pause(self) -> None:
        """Para no quadro atual."""
        self._playing = False
        self._sync()

    def set_animation_size(self, width: int, height: int) -> None:
        """Altera a caixa da animação, em pixels."""
        self._frame.setFixedSize(width, height)

    @property
    def text(self) -> str | None:
        """Texto abaixo da animação, ou `None` quando não há."""
        return self._text

    def set_text(self, text: str | None) -> None:
        """Troca o texto; `None` oculta a linha."""
        self._text = text
        self._label.setText(text or "")
        self._label.setVisible(text is not None)

    @override
    def showEvent(self, event: QShowEvent) -> None:
        super().showEvent(event)
        self._shown = True
        self._sync()

    @override
    def hideEvent(self, event: QHideEvent) -> None:
        super().hideEvent(event)
        self._shown = False
        self._sync()

    # ── Interno ──────────────────────────────────────────────────────────────

    def _apply_identifier(self, identifier: str | None) -> None:
        super()._apply_identifier(identifier)
        ds_apply_part_name(self._frame, identifier, DSIdentifierPart.ANIMATION)
        ds_apply_part_name(self._label, identifier, DSIdentifierPart.TEXT)

    def _apply_palette(self) -> None:
        self._label.color = self.palette.text_muted
        self._label.set_palette(self.palette)

    def _sync(self) -> None:
        # Uma origem ilegível nunca sai de `NotRunning`, e `setPaused(False)` a daria como tocando.
        if self._movie.state() is not QMovie.MovieState.NotRunning:
            self._movie.setPaused(not (self._playing and self._shown))


class _DSMovieFrame(QWidget):
    """Quadro atual do movie, centralizado e com a proporção mantida."""

    movie: QMovie | None = None

    @override
    def paintEvent(self, event: QPaintEvent) -> None:
        pixmap = self.movie.currentPixmap()
        if pixmap.isNull():
            return
        # Escala em pixels do aparelho: um pixmap em tamanho lógico borra em telas 2x.
        ratio = self.devicePixelRatioF()
        frame = pixmap.scaled(
            self.size() * ratio,
            Qt.AspectRatioMode.KeepAspectRatio,
            Qt.TransformationMode.SmoothTransformation,
        )
        frame.setDevicePixelRatio(ratio)
        size = frame.deviceIndependentSize()
        QPainter(self).drawPixmap(
            QPointF(
                (self.width() - size.width()) / 2, (self.height() - size.height()) / 2
            ),
            frame,
        )
