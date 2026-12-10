from PyQt6.QtCore import QPointF, QRectF, QSize, Qt
from PyQt6.QtGui import QColor, QFontMetricsF, QPainter, QPalette
from PyQt6.QtWidgets import QFrame, QHBoxLayout, QLabel, QSizePolicy, QWidget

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


# O layout posiciona widgets em pixels lógicos inteiros, então um QFrame de bolinha
# fica até 1px fora do centro. Aqui o widget ocupa a altura toda do conteúdo e a
# elipse é desenhada em coordenada fracionária, no centro exato (o mesmo do pill).
class _DotWidget(QWidget):

    def __init__(self, diameter: int, parent=None) -> None:
        super().__init__(parent)
        self._diameter = diameter
        self._color = QColor()
        self.setFixedWidth(diameter)
        self.setSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Ignored)

    def setColor(self, color: QColor) -> None:
        self._color = color
        self.update()

    def sizeHint(self):
        return QSize(self._diameter, self._diameter)

    def paintEvent(self, event) -> None:
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(self._color)
        top = (self.height() - self._diameter) / 2
        painter.drawEllipse(QRectF(0, top, self._diameter, self._diameter))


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

        self._dot = _DotWidget(size.dot_size)

        layout.addWidget(self._dot)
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
        self._dot.setColor(style.color)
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
