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

    def apply(self, widget: QWidget) -> None:
        """Aplica a sombra ao `widget`.

        Cria um `QGraphicsDropShadowEffect` novo a cada chamada: o Qt não permite compartilhar um
        efeito entre widgets (o segundo `setGraphicsEffect` rouba o efeito do primeiro).
        """
        effect = QGraphicsDropShadowEffect()
        effect.setBlurRadius(self.blur)
        effect.setOffset(self.x, self.y)
        effect.setColor(self.color)
        widget.setGraphicsEffect(effect)


class DSShadows:
    """Sombras nomeadas do DS; `sm` é a sombra pequena e sutil."""

    sm = DSShadowConfig(blur=6, x=0, y=1, color=QColor(0, 0, 0, 25))
