"""Área de rolagem com fundo da paleta e barra do DS."""

from PyQt6.QtCore import Qt
from PyQt6.QtGui import QPalette
from PyQt6.QtWidgets import QFrame, QScrollArea, QWidget

from mc_designsystem.helpers import DSIdentifiable
from mc_designsystem.tokens import DSPalette

from ..palette import DSPaletteable
from .scroll_bar import ds_scrollbar_setup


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
        if content is not None:
            self.setWidget(content)
        self._apply_palette()
        self._init_identifier(identifier)

    def setWidget(self, widget: QWidget | None) -> None:
        """Define o conteúdo rolável e o pinta com o fundo da paleta."""
        super().setWidget(widget)
        if widget is not None:
            self._paint_canvas(widget)

    def _apply_palette(self) -> None:
        ds_scrollbar_setup(self, self.palette)
        # A barra é transparente: sem fundo na própria área, apareceria nela a cor de quem está atrás.
        self._paint_canvas(self)
        self._paint_canvas(self.viewport())
        if self.widget() is not None:
            self._paint_canvas(self.widget())

    def _paint_canvas(self, widget: QWidget) -> None:
        # Uma folha de estilo aqui valeria para todo o conteúdo e encareceria cada widget dentro dele.
        colors = QPalette()
        colors.setColor(QPalette.ColorRole.Window, self.palette.canvas)
        widget.setPalette(colors)
        widget.setBackgroundRole(QPalette.ColorRole.Window)
        widget.setAutoFillBackground(True)
