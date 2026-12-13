"""Animação de piscar por variação de opacidade."""

from collections.abc import Callable

from PyQt6.QtWidgets import QWidget

from ._loop import _DSLoopAnimation

_DEFAULT_CYCLE_MS = 1000
_DEFAULT_MIN_ALPHA = 0.3
_FULL_ALPHA = 1.0
_MID_KEY = 0.5


class DSBlinkAnimation(_DSLoopAnimation):
    """Animação em loop que varia a opacidade de 1.0 até `min_alpha` e volta, para indicar atividade.

    A cada passo chama `on_alpha` com a opacidade atual; quem usa aplica o valor ao desenhar o
    `target`. O ciclo dura `cycle_ms` e só roda enquanto o `target` está visível e a animação
    habilitada; ao parar, `on_alpha` recebe 1.0. Levanta `ValueError` se `min_alpha` sair de 0.0 a 1.0.

    ```python
    blink = DSBlinkAnimation(self, self._set_alpha, cycle_ms=800)
    blink.set_enabled(True)
    ```
    """

    def __init__(
        self,
        target: QWidget,
        on_alpha: Callable[[float], None],
        cycle_ms: int = _DEFAULT_CYCLE_MS,
        min_alpha: float = _DEFAULT_MIN_ALPHA,
    ) -> None:
        self._min_alpha = self._validate_alpha(min_alpha)
        super().__init__(
            target,
            on_alpha,
            {0.0: _FULL_ALPHA, _MID_KEY: self._min_alpha, 1.0: _FULL_ALPHA},
            cycle_ms,
        )

    # ── API pública ──────────────────────────────────────────────────────────

    @property
    def min_alpha(self) -> float:
        """Menor opacidade do ciclo, de 0.0 a 1.0."""
        return self._min_alpha

    def set_min_alpha(self, min_alpha: float) -> None:
        """Define a menor opacidade do ciclo; levanta `ValueError` fora de 0.0 a 1.0."""
        self._min_alpha = self._validate_alpha(min_alpha)
        self.setKeyValueAt(_MID_KEY, self._min_alpha)

    # ── Interno ──────────────────────────────────────────────────────────────

    @staticmethod
    def _validate_alpha(value: float) -> float:
        if not 0.0 <= value <= 1.0:
            raise ValueError(f"min_alpha must be between 0.0 and 1.0, got {value}")
        return value
