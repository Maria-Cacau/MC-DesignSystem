"""Base dos seletores de opção lado a lado, com indicador animado."""

from collections.abc import Hashable, Sequence

from PyQt6.QtCore import QEasingCurve, QRect, QRectF, QVariantAnimation

from mc_designsystem.components.types import DSOption
from mc_designsystem.helpers import DSIdentifiable, DSIdentifierPart

_DEFAULT_ANIMATION_MS = 150


class DSSelectorBase(DSIdentifiable):
    """Mixin dos seletores que dispõem as `options` lado a lado e movem um indicador até a escolhida.

    Guarda as opções, o indicador e o deslize dele; as subclasses são widgets nativos do Qt que
    desenham o resto e recebem o mouse e o teclado. O host chama `_init_selector` no construtor,
    informa a geometria de cada opção em `_option_rect` e o que fazer quando o indicador se move em
    `_on_indicator_changed`. `animated` e `animation_ms` controlam o deslize do indicador. Sem opções,
    com chaves repetidas ou com `animation_ms` negativo, levanta `ValueError`.

    Com `identifier`, cada opção leva o nome `<id>.option.<chave>` no elemento nativo que a
    representa. `option_index` e `option_rect` localizam a opção para o clique.
    """

    _IDENTIFIER_PARTS = (DSIdentifierPart.OPTION,)

    def _init_selector(
        self, options: Sequence[DSOption], animated: bool, animation_ms: int
    ) -> None:
        if animation_ms < 0:
            raise ValueError(f"animation_ms must be >= 0, got {animation_ms}")
        if not options:
            raise ValueError(f"{type(self).__name__} requires at least one option")
        keys = [option.key for option in options]
        if len(set(keys)) != len(keys):
            raise ValueError(f"Duplicate option keys: {keys!r}")

        self._options = list(options)
        self._current_index = -1
        self._animated = animated
        self._indicator_rect = QRectF()
        self._animation = QVariantAnimation(self)
        self._animation.setDuration(animation_ms)
        self._animation.setEasingCurve(QEasingCurve.Type.OutCubic)
        self._animation.valueChanged.connect(self._on_indicator_value)

    # ── API pública ──────────────────────────────────────────────────────────

    @property
    def animated(self) -> bool:
        """Se o indicador desliza até a nova opção em vez de pular."""
        return self._animated

    def set_animated(self, animated: bool) -> None:
        """Liga ou desliga a animação; desligar interrompe a que estiver em curso."""
        self._animated = animated
        if not animated:
            self._animation.stop()
            self._indicator_rect = self._target_indicator_rect()
            self._on_indicator_changed()

    @property
    def animation_ms(self) -> int:
        """Duração da animação do indicador, em milissegundos."""
        return self._animation.duration()

    def set_animation_ms(self, animation_ms: int) -> None:
        """Define a duração da animação; valor negativo levanta `ValueError`."""
        if animation_ms < 0:
            raise ValueError(f"animation_ms must be >= 0, got {animation_ms}")
        self._animation.setDuration(animation_ms)

    def option_index(self, key: Hashable) -> int:
        """Posição da opção de `key`, da esquerda para a direita; chave desconhecida levanta `ValueError`."""
        return self._index_of(key)

    def option_rect(self, key: Hashable) -> QRect:
        """Retângulo da opção de `key` nas coordenadas do widget, para clicar nela em testes.

        Chave desconhecida levanta `ValueError`.
        """
        return self._option_rect(self._index_of(key)).toRect()

    # ── Hooks para as subclasses ─────────────────────────────────────────────

    def _option_rect(self, index: int) -> QRectF:
        raise NotImplementedError

    def _on_indicator_changed(self) -> None:
        self.update()

    # ── Interno ──────────────────────────────────────────────────────────────

    def _index_of(self, key: Hashable) -> int:
        for index, option in enumerate(self._options):
            if option.key == key:
                return index
        raise ValueError(f"Unknown option key: {key!r}")

    def _target_indicator_rect(self) -> QRectF:
        if self._current_index == -1:
            return QRectF()
        return self._option_rect(self._current_index)

    def _move_indicator(self, index: int) -> None:
        start = self._indicator_rect
        slides = self._current_index != -1 and index != -1
        self._current_index = index
        target = self._target_indicator_rect()
        self._animation.stop()
        if (
            slides
            and self._animated
            and self._animation.duration() > 0
            and self.isVisible()
        ):
            self._animation.setStartValue(start)
            self._animation.setEndValue(target)
            self._animation.start()
        else:
            self._indicator_rect = target
        self._on_indicator_changed()

    def _on_indicator_value(self, value) -> None:
        self._indicator_rect = value
        self._on_indicator_changed()
