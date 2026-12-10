from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont
from PyQt6.QtWidgets import QFrame, QHBoxLayout, QLabel

from maria_cacau.design_system.v6.tokens import (LAYOUT, FontFamily,
                                                 TypographyToken)

from .style import DSBadgeStyle

_DOT_SIZE  = 6
_PADDING_V = 2
_PADDING_H = LAYOUT.space8
_GAP       = LAYOUT.space4

_BADGE_FONT = TypographyToken(FontFamily.SANS, 11, QFont.Weight.Medium)


class DSBadge(QFrame):

    def __init__(self, style: DSBadgeStyle, parent=None) -> None:
        super().__init__(parent)
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)

        layout = QHBoxLayout(self)
        layout.setContentsMargins(_PADDING_H, _PADDING_V, _PADDING_H, _PADDING_V)
        layout.setSpacing(_GAP)

        self._dot = QFrame()
        self._dot.setFixedSize(_DOT_SIZE, _DOT_SIZE)

        self._label = QLabel()
        self._label.setFont(_BADGE_FONT.to_qfont())

        layout.addWidget(self._dot, 0, Qt.AlignmentFlag.AlignVCenter)
        layout.addWidget(self._label, 0, Qt.AlignmentFlag.AlignVCenter)

        self._style = style
        self._radius = -1
        self.apply(style)

    def apply(self, style: DSBadgeStyle) -> None:
        self._style = style
        self._label.setText(style.text or "")
        self._apply_container_style()
        self._dot.setStyleSheet(
            f"background-color: {style.color.name()}; border-radius: {_DOT_SIZE // 2}px;"
        )
        self._label.setStyleSheet(f"color: {style.color.name()};")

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
            f"  background-color: {self._style.background.name()};"
            f"  border-radius: {self._radius}px;"
            "  border: none;"
            "}"
        )
