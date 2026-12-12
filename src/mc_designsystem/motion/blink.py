from collections.abc import Callable

from PyQt6.QtCore import QEasingCurve, QEvent, QObject, QVariantAnimation
from PyQt6.QtWidgets import QWidget

_DEFAULT_CYCLE_MS = 1000
_DEFAULT_MIN_ALPHA = 0.3
_MID_KEY = 0.5


class DSBlinkAnimation(QVariantAnimation):
    def __init__(
        self,
        target: QWidget,
        on_alpha: Callable[[float], None],
        cycle_ms: int = _DEFAULT_CYCLE_MS,
        min_alpha: float = _DEFAULT_MIN_ALPHA,
    ) -> None:
        super().__init__(target)
        self._target = target
        self._on_alpha = on_alpha
        self._enabled = False
        self._min_alpha = self._validate_alpha(min_alpha)

        self.setStartValue(1.0)
        self.setKeyValueAt(_MID_KEY, self._min_alpha)
        self.setEndValue(1.0)
        self.setDuration(cycle_ms)
        self.setEasingCurve(QEasingCurve.Type.InOutSine)
        self.setLoopCount(-1)
        self.valueChanged.connect(self._on_alpha)

        target.installEventFilter(self)

    # ── API pública ──────────────────────────────────────────────────────────

    @property
    def enabled(self) -> bool:
        return self._enabled

    @property
    def cycle_ms(self) -> int:
        return self.duration()

    @property
    def min_alpha(self) -> float:
        return self._min_alpha

    def set_enabled(self, enabled: bool) -> None:
        self._enabled = enabled
        if enabled and self._target.isVisible():
            self._start()
        elif not enabled:
            self._reset()

    def set_cycle_ms(self, cycle_ms: int) -> None:
        self.setDuration(cycle_ms)

    def set_min_alpha(self, min_alpha: float) -> None:
        self._min_alpha = self._validate_alpha(min_alpha)
        self.setKeyValueAt(_MID_KEY, self._min_alpha)

    # ── Interno ──────────────────────────────────────────────────────────────

    def eventFilter(self, watched: QObject, event: QEvent) -> bool:
        if watched is self._target:
            if event.type() == QEvent.Type.Show and self._enabled:
                self._start()
            elif event.type() == QEvent.Type.Hide:
                self._reset()
        return False

    def _start(self) -> None:
        if self.state() != QVariantAnimation.State.Running:
            self.start()

    def _reset(self) -> None:
        self.stop()
        self._on_alpha(1.0)

    @staticmethod
    def _validate_alpha(value: float) -> float:
        if not 0.0 <= value <= 1.0:
            raise ValueError(f"min_alpha must be between 0.0 and 1.0, got {value}")
        return value
