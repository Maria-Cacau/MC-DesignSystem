from PyQt6.QtCore import QRectF, QSize, Qt
from PyQt6.QtGui import QColor, QPainter
from PyQt6.QtWidgets import QSizePolicy, QWidget

from maria_cacau.design_system.v6.motion import DSBlinkAnimation
from maria_cacau.design_system.v6.tokens import with_alpha

_DEFAULT_DIAMETER = 6


class DSDot(QWidget):

    def __init__(self, color: QColor, diameter: int = _DEFAULT_DIAMETER, parent=None) -> None:
        super().__init__(parent)
        self._color = color
        self._diameter = diameter
        self._alpha = 1.0
        self.setFixedWidth(diameter)
        self.setSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Ignored)
        self.blink = DSBlinkAnimation(self, self._set_alpha)

    # ── API pública ──────────────────────────────────────────────────────────

    @property
    def color(self) -> QColor:
        return self._color

    @property
    def diameter(self) -> int:
        return self._diameter

    def set_color(self, color: QColor) -> None:
        self._color = color
        self.update()

    def set_diameter(self, diameter: int) -> None:
        self._diameter = diameter
        self.setFixedWidth(diameter)
        self.updateGeometry()
        self.update()

    def sizeHint(self) -> QSize:
        return QSize(self._diameter, self._diameter)

    def paintEvent(self, event) -> None:
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(with_alpha(self._color, self._alpha))
        top = (self.height() - self._diameter) / 2
        painter.drawEllipse(QRectF(0, top, self._diameter, self._diameter))

    # ── Interno ──────────────────────────────────────────────────────────────

    def _set_alpha(self, value: float) -> None:
        self._alpha = value
        self.update()
