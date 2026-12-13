"""Container base com fundo, borda e sombra."""

from typing import override

from PyQt6.QtCore import QRectF, Qt
from PyQt6.QtGui import QColor, QPainterPath, QRegion, QResizeEvent
from PyQt6.QtWidgets import QFrame

from mc_designsystem.helpers import (
    DSIdentifiable,
    DSStyleRole,
    ds_set_style_role,
    ds_style_selector,
)
from mc_designsystem.tokens import LAYOUT, DSPalette, DSShadows, qss_color

from ..palette import DSPaletteable
from .style import DSContainerStyle

_DEFAULT_PADDING = LAYOUT.space16


class DSContainer(DSPaletteable, DSIdentifiable, QFrame):
    """Quadro de cantos arredondados que serve de base a cards e painéis.

    A borda vem de `bordered`. Os filhos são recortados pelos cantos arredondados.

    Quando usar:
        - Para juntar num quadro o que pertence ao mesmo assunto.

    Quando evitar:
        - Para separar seções só com título: use `DSSectionHeader`.

    Acessibilidade:
        - É só visual: o assunto do quadro precisa aparecer num título dentro dele.

    Args:
        style: Fundo do quadro.
        shadow: Aplica a sombra pequena dos tokens.
        padding: Margem guardada em `container.padding`, para quem monta o layout interno usar.

    ```python
    panel = DSContainer(DSContainerStyle.SOFT, shadow=False)
    ```
    """

    def __init__(
        self,
        style: DSContainerStyle = DSContainerStyle.PLAIN,
        shadow: bool = True,
        padding: int = _DEFAULT_PADDING,
        bordered: bool = True,
        palette: DSPalette | None = None,
        parent=None,
        *,
        identifier: str | None = None,
    ) -> None:
        super().__init__(parent)
        self._setup_palette(palette)
        self._style = style
        self.padding = padding
        self._bordered = bordered

        ds_set_style_role(self, DSStyleRole.CONTAINER)
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        self._apply_style()

        if shadow:
            DSShadows.sm.apply(self)
        self._init_identifier(identifier)

    # ── API pública ──────────────────────────────────────────────────────────

    @property
    def bordered(self) -> bool:
        """Se o container desenha borda."""
        return self._bordered

    def set_bordered(self, bordered: bool) -> None:
        """Liga ou desliga a borda; sem ela o raio é mantido e afeta só o recorte dos filhos."""
        self._bordered = bordered
        self._apply_style()

    # ── Estilo ───────────────────────────────────────────────────────────────

    def _apply_palette(self) -> None:
        self._apply_style()

    def _background(self) -> QColor:
        match self._style:
            case DSContainerStyle.PLAIN:
                return self.palette.surface
            case DSContainerStyle.SOFT:
                return self.palette.surface_subtle
            case DSContainerStyle.TRANSPARENT:
                return QColor(Qt.GlobalColor.transparent)

    def _apply_style(self) -> None:
        background = self._background()
        border = (
            f"1px solid {qss_color(self.palette.border_subtle)}"
            if self._bordered
            else "none"
        )
        # Seletor por papel de estilo: QLabel herda de QFrame, então "QFrame { }"
        # cascateia borda e fundo para os filhos.
        self.setStyleSheet(
            f"{ds_style_selector(DSStyleRole.CONTAINER)} {{"
            f"  background-color: {qss_color(background)};"
            f"  border: {border};"
            f"  border-radius: {LAYOUT.radius8}px;"
            "}"
        )

    # ── Clip to bounds ───────────────────────────────────────────────────────

    @override
    def resizeEvent(self, event: QResizeEvent) -> None:
        super().resizeEvent(event)
        self._update_mask()

    def _update_mask(self) -> None:
        # QSS border-radius arredonda o desenho do próprio QFrame, mas não
        # recorta widgets filhos — sem a máscara, algo colado numa borda (ex:
        # a barra de acento do stat card) vazaria pelos cantos arredondados.
        path = QPainterPath()
        path.addRoundedRect(QRectF(self.rect()), LAYOUT.radius8, LAYOUT.radius8)
        self.setMask(QRegion(path.toFillPolygon().toPolygon()))
