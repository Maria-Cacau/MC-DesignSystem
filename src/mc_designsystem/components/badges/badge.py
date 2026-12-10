from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont, QFontMetrics, QFontMetricsF
from PyQt6.QtWidgets import QFrame, QHBoxLayout, QLabel

from maria_cacau.design_system.v6.tokens import (LAYOUT, FontFamily,
                                                 TypographyToken)

from .style import DSBadgeStyle

_DOT_SIZE  = 6
_PADDING_V = 2
_PADDING_H = LAYOUT.space8
_GAP       = LAYOUT.space4

_BADGE_FONT = TypographyToken(FontFamily.SANS, 11, QFont.Weight.Medium)


# O QLabel centraliza a caixa da linha (ascent + descent), não os glifos, e isso
# deixa o texto ~0.5px abaixo do centro. Retorna quantos px subir (negativo =
# descer) para que o meio da altura das maiúsculas coincida com o centro.
# ascent/descent inteiros: é o que o layout do Qt de fato usa.
def _cap_height_shift(font: QFont) -> int:
    cap = QFontMetricsF(font).capHeight()
    if cap <= 0:
        return 0
    metrics = QFontMetrics(font)
    shift = round((metrics.ascent() - metrics.descent() - cap) / 2)
    return max(-_PADDING_V, min(_PADDING_V, shift))


class DSBadge(QFrame):

    def __init__(self, style: DSBadgeStyle, parent=None) -> None:
        super().__init__(parent)
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)

        self._label = QLabel()
        self._label.setFont(_BADGE_FONT.to_qfont())
        shift = _cap_height_shift(self._label.font())
        pad_v = _PADDING_V - abs(shift)

        layout = QHBoxLayout(self)
        layout.setContentsMargins(_PADDING_H, pad_v, _PADDING_H, pad_v)
        layout.setSpacing(_GAP)

        self._dot = QFrame()
        self._dot.setFixedSize(_DOT_SIZE, _DOT_SIZE)

        # Margem de 2x o deslocamento: o QLabel centraliza o conteúdo, então
        # metade dela vira o deslocamento; o padding reduzido mantém a altura.
        self._label.setContentsMargins(0, 2 * max(-shift, 0), 0, 2 * max(shift, 0))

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
