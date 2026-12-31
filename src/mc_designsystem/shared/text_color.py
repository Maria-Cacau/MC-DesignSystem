"""Cor do texto de um rótulo do Qt."""

from typing import override

from PyQt6.QtCore import Qt
from PyQt6.QtGui import QColor, QPainter, QPaintEvent
from PyQt6.QtWidgets import QLabel, QStyle

from mc_designsystem.tokens import qss_color


class DSTextColorable:
    """Mixin de um `QLabel` que pinta o próprio texto numa cor, habilitado ou não.

    A paleta do Qt não serve: dentro de um pai com folha de estilo, o Qt a troca pela dele. Só o texto
    com HTML usa folha de estilo, porque quem o desenha é o `QLabel`.
    """

    _text_color: QColor | None = None
    _is_rich = False

    def _set_text_color(self, color: QColor) -> None:
        self._text_color = color
        # O texto dado no construtor do `QLabel` não passa por `setText`.
        self._is_rich = Qt.mightBeRichText(self.text())
        if self._is_rich:
            self.setStyleSheet(f"color: {qss_color(color)};")
        self.update()

    @override
    def setText(self, text: str) -> None:
        super().setText(text)
        is_rich = Qt.mightBeRichText(text)
        if is_rich is self._is_rich:
            return
        self._is_rich = is_rich
        if self._text_color is not None:
            color = f"color: {qss_color(self._text_color)};"
            self.setStyleSheet(color if is_rich else "")

    @override
    def paintEvent(self, event: QPaintEvent) -> None:
        text = self.text()
        if not text or self._is_rich or self._text_color is None:
            super().paintEvent(event)
            return
        painter = QPainter(self)
        painter.setPen(self._text_color)
        painter.drawText(self.contentsRect(), self._text_flags(), text)
        painter.end()

    def _text_flags(self) -> int:
        alignment = QStyle.visualAlignment(self.layoutDirection(), self.alignment())
        if not self.wordWrap():
            return alignment.value
        flags = alignment.value | Qt.TextFlag.TextWordWrap.value
        rect = self.contentsRect()
        height = self.fontMetrics().boundingRect(rect, flags, self.text()).height()
        if height <= rect.height():
            return flags
        # Sem altura para todas as linhas, o começo do texto é o que precisa aparecer.
        top = (
            alignment & ~Qt.AlignmentFlag.AlignVertical_Mask
        ) | Qt.AlignmentFlag.AlignTop
        return top.value | Qt.TextFlag.TextWordWrap.value


class DSColoredLabel(DSTextColorable, QLabel):
    """`QLabel` com o `DSTextColorable`: existe só para o texto receber a cor pelo mixin."""
