"""Área de rolagem com fundo da paleta e barra do DS."""

from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QFrame, QScrollArea, QWidget

from mc_designsystem.components.scroll.scroll_bar import (
    ds_scrollbar_setup,
    ds_scrollbar_style,
)
from mc_designsystem.helpers import (
    DSIdentifiable,
    DSStyleRole,
    ds_set_style_role,
    ds_style_selector,
)
from mc_designsystem.tokens import DSPalette, qss_color

from ..palette import DSPaletteable


class DSScrollArea(DSPaletteable, DSIdentifiable, QScrollArea):
    """Área de rolagem para telas inteiras: conteúdo redimensionável, sem moldura e com a barra do DS.

    A rolagem vertical aparece quando o conteúdo passa da altura e a horizontal fica desligada.
    O fundo é o `canvas` da paleta, aplicado à área e ao conteúdo sem alcançar os filhos dele.
    A barra escurece quando o mouse entra nela, em cima da alça e ao arrastar.

    Quando usar:
        - Para uma tela inteira que pode passar da altura da janela.

    Quando evitar:
        - Para rolar só as linhas: use `height_mode` em `DSTable` e `DSBarChart`.

    Acessibilidade:
        - Recebe foco, e as setas, Page Up e Page Down rolam o conteúdo.

    Args:
        content: Widget que rola dentro da área.

    ```python
    area = DSScrollArea(products_screen)
    ```
    """

    def __init__(
        self,
        content: QWidget | None = None,
        palette: DSPalette | None = None,
        parent=None,
        *,
        identifier: str | None = None,
    ) -> None:
        super().__init__(parent)
        self._setup_palette(palette)
        self.setWidgetResizable(True)
        self.setFrameShape(QFrame.Shape.NoFrame)
        self.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAsNeeded)
        self.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        ds_scrollbar_setup(self)
        ds_set_style_role(self, DSStyleRole.SCROLL_AREA)
        if content is not None:
            self.setWidget(content)
        self._apply_style()
        self._init_identifier(identifier)

    def setWidget(self, widget: QWidget | None) -> None:
        """Define o conteúdo rolável e o pinta com o fundo da paleta."""
        super().setWidget(widget)
        if widget is not None:
            ds_set_style_role(widget, DSStyleRole.SCROLL_CONTENT)
            widget.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
            self._apply_style()

    def _apply_palette(self) -> None:
        self._apply_style()

    def _apply_style(self) -> None:
        background = f"background-color: {qss_color(self.palette.canvas)};"
        self.setStyleSheet(
            f"QScrollArea{ds_style_selector(DSStyleRole.SCROLL_AREA)} {{ {background} border: none; }}"
            f"{ds_style_selector(DSStyleRole.SCROLL_CONTENT)} {{ {background} }}"
            + ds_scrollbar_style(self.palette)
        )
