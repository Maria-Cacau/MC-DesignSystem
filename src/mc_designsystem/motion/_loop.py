"""Base das animações em loop que só rodam com o alvo visível."""

from collections.abc import Callable
from typing import override

from PyQt6.QtCore import QEasingCurve, QEvent, QObject, QVariantAnimation
from PyQt6.QtWidgets import QWidget

_MID_KEY = 0.5


class _DSLoopAnimation(QVariantAnimation):
    """Animação em loop que chama `callback` a cada passo e só roda com o `target` visível e habilitada.

    O ciclo vai de `resting` até `peak` e volta; ao parar, `callback` recebe `resting`.
    """

    def __init__(
        self,
        target: QWidget,
        callback: Callable[[float], None],
        resting: float,
        peak: float,
        cycle_ms: int,
        easing: QEasingCurve.Type = QEasingCurve.Type.InOutSine,
    ) -> None:
        super().__init__(target)
        self._target = target
        self._callback = callback
        self._resting = resting
        self._enabled = False

        self.setStartValue(resting)
        self._set_peak(peak)
        self.setEndValue(resting)
        self.setDuration(cycle_ms)
        self.setEasingCurve(easing)
        self.setLoopCount(-1)
        self.valueChanged.connect(self._callback)

        target.installEventFilter(self)

    # ── API pública ──────────────────────────────────────────────────────────

    @property
    def enabled(self) -> bool:
        """Se a animação está habilitada."""
        return self._enabled

    @property
    def cycle_ms(self) -> int:
        """Duração de um ciclo, em milissegundos."""
        return self.duration()

    def set_enabled(self, enabled: bool) -> None:
        """Liga ou desliga a animação; desligada, devolve o valor de repouso."""
        self._enabled = enabled
        if enabled and self._target.isVisible():
            self._start()
        elif not enabled:
            self._reset()

    def set_cycle_ms(self, cycle_ms: int) -> None:
        """Define a duração de um ciclo, em milissegundos."""
        self.setDuration(cycle_ms)

    # ── Interno ──────────────────────────────────────────────────────────────

    @override
    def eventFilter(self, watched: QObject, event: QEvent) -> bool:
        if watched is self._target:
            if event.type() == QEvent.Type.Show and self._enabled:
                self._start()
            elif event.type() == QEvent.Type.Hide:
                self._reset()
        return False

    def _set_peak(self, peak: float) -> None:
        self.setKeyValueAt(_MID_KEY, peak)

    def _start(self) -> None:
        if self.state() != QVariantAnimation.State.Running:
            self.start()

    def _reset(self) -> None:
        self.stop()
        self._callback(self._resting)
