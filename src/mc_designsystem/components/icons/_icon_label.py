"""Rótulo de ícone em fonte."""

from PyQt6.QtCore import Qt
from PyQt6.QtGui import QColor
from PyQt6.QtWidgets import QLabel

from mc_designsystem.helpers import (
    DSIdentifiable,
    DSStyleRole,
    ds_set_style_role,
    ds_style_selector,
)
from mc_designsystem.tokens import DSIcon, DSIconSize, qss_color

from ._icon_paint import glyph, icon_font


class DSIconLabel(DSIdentifiable, QLabel):
    """Rótulo quadrado que mostra um `DSIcon` como glifo da fonte mc-icons.

    Se a fonte não estiver carregada, mostra um glifo provisório no lugar.

    Quando usar:
        - Para um ícone solto, que acompanha um texto.

    Quando evitar:
        - Para um ícone clicável: use `DSButton` do tipo `ICON`.

    Acessibilidade:
        - O ícone é uma letra de fonte, que o leitor de tela não sabe dizer: dê `setAccessibleName`
          ou deixe um texto ao lado.

    Args:
        size: Lado do rótulo e tamanho da fonte.
        color: Cor do glifo.

    ```python
    label = DSIconLabel(DSIcon.CHECK, DSIconSize.MD, QColor("#2F7D4F"))
    ```
    """

    def __init__(
        self,
        icon: DSIcon,
        size: DSIconSize,
        color: QColor,
        parent=None,
        *,
        identifier: str | None = None,
    ) -> None:
        super().__init__(glyph(icon), parent)
        ds_set_style_role(self, DSStyleRole.ICON_LABEL)
        self.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.setFont(icon_font(size))
        self.setFixedSize(int(size), int(size))
        self.setContentsMargins(0, 0, 0, 0)
        self.set_color(color)
        self._init_identifier(identifier)

    def set_icon(self, icon: DSIcon) -> None:
        """Troca o ícone exibido."""
        self.setText(glyph(icon))

    def set_color(self, color: QColor) -> None:
        """Troca a cor do glifo."""
        self.setStyleSheet(
            f"{ds_style_selector(DSStyleRole.ICON_LABEL)} {{ color: {qss_color(color)}; }}"
        )
