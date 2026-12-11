from PyQt6.QtCore import QPointF, Qt
from PyQt6.QtGui import QFontMetricsF, QPainter, QPalette
from PyQt6.QtWidgets import QFrame, QHBoxLayout, QLabel

from maria_cacau.design_system.v6.tokens import LAYOUT, qss_color

from ..indicators.dot import DSDot
from ..palette import DSPalette, DSPaletteable
from .style import DSBadgeStyle
from .types import DSBadgeSize

_GAP = LAYOUT.space4


class _DSCapCenteredLabel(QLabel):

    def paintEvent(self, event) -> None:
        painter = QPainter(self)
        painter.setFont(self.font())
        painter.setPen(self.palette().color(QPalette.ColorRole.WindowText))
        baseline = (self.height() + QFontMetricsF(self.font()).capHeight()) / 2
        painter.drawText(QPointF(0, baseline), self.text())


class DSBadge(DSPaletteable, QFrame):

    def __init__(
        self,
        style: DSBadgeStyle | None = None,
        size: DSBadgeSize = DSBadgeSize.MD,
        palette: DSPalette | None = None,
        parent=None,
    ) -> None:
        super().__init__(parent)
        self._setup_palette(palette)
        style = style or DSBadgeStyle()
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)

        self._label = _DSCapCenteredLabel()
        self._size = size
        self._label.setFont(size.font.to_qfont())

        layout = QHBoxLayout(self)
        layout.setContentsMargins(size.padding_h, size.padding_v, size.padding_h, size.padding_v)
        layout.setSpacing(_GAP)

        self._dot = DSDot(self.palette.on_tint, diameter=size.dot_size)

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
        self._apply_palette()

    def _apply_palette(self) -> None:
        self._apply_container_style()
        self._dot.set_color(self.palette.on_tint)
        self._label.setStyleSheet(f"color: {qss_color(self.palette.on_tint)}; background: transparent;")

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
            f"  background-color: {qss_color(self.palette.tint)};"
            f"  border-radius: {self._radius}px;"
            "  border: none;"
            "}"
        )
