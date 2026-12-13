"""Animação de um brilho que atravessa o alvo, sempre no mesmo sentido."""

from collections.abc import Callable

from PyQt6.QtCore import QEasingCurve
from PyQt6.QtWidgets import QWidget

from ._loop import _DSLoopAnimation

_DEFAULT_CYCLE_MS = 1500


class DSShimmerAnimation(_DSLoopAnimation):
    """Animação em loop que leva a posição de 0.0 até 1.0 e recomeça, para indicar atividade.

    A cada passo chama `on_position` com a posição atual; quem usa converte o valor no lugar do
    brilho ao desenhar o `target`. O ciclo dura `cycle_ms` e só roda enquanto o `target` está
    visível e a animação habilitada; ao parar, `on_position` recebe 0.0.

    ```python
    shimmer = DSShimmerAnimation(self, self._set_position)
    shimmer.set_enabled(True)
    ```
    """

    def __init__(
        self,
        target: QWidget,
        on_position: Callable[[float], None],
        cycle_ms: int = _DEFAULT_CYCLE_MS,
    ) -> None:
        super().__init__(
            target,
            on_position,
            {0.0: 0.0, 1.0: 1.0},
            cycle_ms,
            QEasingCurve.Type.Linear,
        )
