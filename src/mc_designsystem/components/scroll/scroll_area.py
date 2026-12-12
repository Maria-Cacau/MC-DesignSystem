"""Área de rolagem com fundo da paleta e barra do DS."""

from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QFrame, QScrollArea, QWidget

from mc_designsystem.components.scroll.scroll_bar import (
    ds_scrollbar_setup,
    ds_scrollbar_style,
)
from mc_designsystem.tokens import DSPalette, qss_color

from ..palette import DSPaletteable

_ROLE_PROPERTY = "dsRole"
_AREA_ROLE = "scrollArea"
_CONTENT_ROLE = "scrollContent"


class DSScrollArea(DSPaletteable, QScrollArea):
    """Área de rolagem para telas inteiras: conteúdo redimensionável, sem moldura e com a barra do DS.

    A rolagem vertical aparece quando o conteúdo passa da altura e a horizontal fica desligada.
    O fundo é o `canvas` da paleta, aplicado à área e ao `content` sem alcançar os filhos dele.

    ```python
    area = DSScrollArea(products_screen)
    ```
    """

    def __init__(
        self,
        content: QWidget | None = None,
        palette: DSPalette | None = None,
        parent=None,
    ) -> None:
        super().__init__(parent)
        self._setup_palette(palette)
        self.setWidgetResizable(True)
        self.setFrameShape(QFrame.Shape.NoFrame)
        self.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAsNeeded)
        self.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        ds_scrollbar_setup(self)
        self.setProperty(_ROLE_PROPERTY, _AREA_ROLE)
        if content is not None:
            self.setWidget(content)
        self._apply_style()

    def setWidget(self, widget: QWidget | None) -> None:
        """Define o conteúdo rolável e o pinta com o fundo da paleta."""
        super().setWidget(widget)
        if widget is not None:
            widget.setProperty(_ROLE_PROPERTY, _CONTENT_ROLE)
            widget.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
            self._apply_style()

    def _apply_palette(self) -> None:
        self._apply_style()

    def _apply_style(self) -> None:
        background = f"background-color: {qss_color(self.palette.canvas)};"
        self.setStyleSheet(
            f'QScrollArea[{_ROLE_PROPERTY}="{_AREA_ROLE}"] {{ {background} border: none; }}'
            f'[{_ROLE_PROPERTY}="{_CONTENT_ROLE}"] {{ {background} }}'
            + ds_scrollbar_style(self.palette)
        )
