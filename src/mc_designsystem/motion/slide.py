"""Animação de deslizar de uma ponta à outra e voltar."""

from collections.abc import Callable
from typing import override

from PyQt6.QtCore import QEasingCurve
from PyQt6.QtWidgets import QWidget

from ._loop import _DSLoopAnimation

_DEFAULT_CYCLE_MS = 2000
_LEG_CURVE = QEasingCurve(QEasingCurve.Type.InOutSine)


class DSSlideAnimation(_DSLoopAnimation):
    """Animação em loop que leva a posição de 0.0 até 1.0 e de volta a 0.0, para indicar atividade.

    Acelera e desacelera igual nas duas pontas. A cada passo chama `on_position` com a posição atual; quem usa converte o valor em
    deslocamento ao desenhar o `target`. O ciclo dura `cycle_ms` (ida e volta) e só roda enquanto
    o `target` está visível e a animação habilitada; ao parar, `on_position` recebe 0.0.

    ```python
    slide = DSSlideAnimation(self, self._set_position, cycle_ms=1500)
    slide.set_enabled(True)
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
            {0.0: 0.0, 0.5: 1.0, 1.0: 0.0},
            cycle_ms,
            QEasingCurve.Type.Linear,
        )

    # ── Interno ──────────────────────────────────────────────────────────────

    @override
    def interpolated(self, start: float, end: float, progress: float) -> float:
        return start + (end - start) * _LEG_CURVE.valueForProgress(progress)
