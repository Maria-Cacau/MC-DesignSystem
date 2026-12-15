"""Sombras do design system."""

from dataclasses import dataclass

from PyQt6.QtGui import QColor
from PyQt6.QtWidgets import QGraphicsDropShadowEffect, QWidget


@dataclass(frozen=True)
class DSShadowConfig:
    """Parâmetros de uma sombra projetada: desfoque, deslocamento (`x`, `y`) e cor."""

    blur: int
    x: int
    y: int
    color: QColor

    @property
    def extent(self) -> int:
        """Quanto a sombra avança para fora da forma, em cada lado."""
        return self.blur + max(abs(self.x), abs(self.y))

    def effect(self) -> QGraphicsDropShadowEffect:
        """Cria um `QGraphicsDropShadowEffect` novo: o Qt não permite compartilhar um efeito."""
        effect = QGraphicsDropShadowEffect()
        effect.setBlurRadius(self.blur)
        effect.setOffset(self.x, self.y)
        effect.setColor(self.color)
        return effect

    def apply(self, widget: QWidget) -> None:
        """Aplica a sombra ao `widget`.

        O segundo `setGraphicsEffect` rouba o efeito do primeiro, por isso cada chamada cria um novo.
        """
        widget.setGraphicsEffect(self.effect())


class DSShadows:
    """Sombras nomeadas do DS; `sm` é a sombra pequena e sutil."""

    sm = DSShadowConfig(blur=6, x=0, y=1, color=QColor(0, 0, 0, 25))
