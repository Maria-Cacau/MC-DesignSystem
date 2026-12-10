from PyQt6.QtCore import QPointF, Qt
from PyQt6.QtGui import QColor, QFontMetricsF, QPainter, QPalette
from PyQt6.QtWidgets import QFrame, QHBoxLayout, QLabel

from maria_cacau.design_system.v6.tokens import LAYOUT

from .style import DSBadgeStyle
from .types import DSBadgeSize

_GAP = LAYOUT.space4


# O QLabel centraliza a caixa da linha (ascent + descent), não os glifos, e o
# descent faz o texto subir em relação ao centro. Aqui o texto é desenhado com a
# linha de base em centro + capHeight/2, então o meio das maiúsculas fica no
# centro do label (e do pill, que é simétrico).
class _CapCenteredLabel(QLabel):

    def paintEvent(self, event) -> None:
        painter = QPainter(self)
        painter.setFont(self.font())
        painter.setPen(self.palette().color(QPalette.ColorRole.WindowText))
        baseline = (self.height() + QFontMetricsF(self.font()).capHeight()) / 2
        painter.drawText(QPointF(0, baseline), self.text())


class DSBadge(QFrame):

    def __init__(self, style: DSBadgeStyle, size: DSBadgeSize = DSBadgeSize.MD, parent=None) -> None:
        super().__init__(parent)
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)

        self._label = _CapCenteredLabel()
        self._size = size
        self._label.setFont(size.font.to_qfont())

        layout = QHBoxLayout(self)
        layout.setContentsMargins(size.padding_h, size.padding_v, size.padding_h, size.padding_v)
        layout.setSpacing(_GAP)

        self._dot = QFrame()
        self._dot.setFixedSize(size.dot_size, size.dot_size)

        layout.addWidget(self._dot, 0, Qt.AlignmentFlag.AlignVCenter)
        layout.addWidget(self._label, 0, Qt.AlignmentFlag.AlignVCenter)

        self._style = style
        self._radius = -1
        self.apply(style)

    @property
    def size(self) -> DSBadgeSize:
        return self._size

    def apply(self, style: DSBadgeStyle) -> None:
        self._style = style
        self._dot.setVisible(style.dot)
        self._label.setText(style.text or "")
        self._apply_container_style()
        self._dot.setStyleSheet(
            f"background-color: {_rgba(style.color)}; border-radius: {self._size.dot_size // 2}px;"
        )
        self._label.setStyleSheet(f"color: {_rgba(style.color)};")

    def resizeEvent(self, event) -> None:
        super().resizeEvent(event)
        if self._pill_radius() != self._radius:
            self._apply_container_style()

    # Antes do primeiro layout a altura ainda é a padrão do QWidget (480).
    def _pill_radius(self) -> int:
        return min(self.height(), self.sizeHint().height()) // 2

    # O Qt ignora border-radius maior que metade do widget, então o pill
    # exige o raio exato (metade da altura) em vez de um valor "infinito".
    def _apply_container_style(self) -> None:
        self._radius = self._pill_radius()
        self.setStyleSheet(
            "DSBadge {"
            f"  background-color: {_rgba(self._style.background)};"
            f"  border-radius: {self._radius}px;"
            "  border: none;"
            "}"
        )


# QColor.name() descarta o alpha; o QSS precisa de rgba() para cores translúcidas.
def _rgba(color: QColor) -> str:
    return f"rgba({color.red()}, {color.green()}, {color.blue()}, {color.alpha()})"
