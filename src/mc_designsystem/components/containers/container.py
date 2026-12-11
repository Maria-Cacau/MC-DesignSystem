from PyQt6.QtCore import QRectF, Qt
from PyQt6.QtGui import QColor, QPainterPath, QRegion, QResizeEvent
from PyQt6.QtWidgets import QFrame

from maria_cacau.design_system.v6.tokens import (LAYOUT, DSPalette, DSShadows,
                                                 qss_color)

from ..palette import DSPaletteable
from .style import DSContainerStyle

_DEFAULT_PADDING = LAYOUT.space16
_OBJECT_NAME     = "DSContainer"


class DSContainer(DSPaletteable, QFrame):

    def __init__(
        self,
        style: DSContainerStyle = DSContainerStyle.PLAIN,
        shadow: bool = True,
        padding: int = _DEFAULT_PADDING,
        bordered: bool = True,
        palette: DSPalette | None = None,
        parent=None,
    ) -> None:
        super().__init__(parent)
        self._setup_palette(palette)
        self._style = style
        self.padding = padding
        self._bordered = bordered

        self.setObjectName(_OBJECT_NAME)
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        self._apply_style()

        if shadow:
            DSShadows.sm.apply(self)

    # ── API pública ──────────────────────────────────────────────────────────

    @property
    def bordered(self) -> bool:
        return self._bordered

    def set_bordered(self, bordered: bool) -> None:
        """Sem borda o raio é mantido (afeta só o clip dos filhos)."""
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
        border = f"1px solid {qss_color(self.palette.border_subtle)}" if self._bordered else "none"
        # Seletor por objectName: QLabel herda de QFrame, então "QFrame { }"
        # cascateia borda e fundo para os filhos.
        self.setStyleSheet(
            f"#{_OBJECT_NAME} {{"
            f"  background-color: {qss_color(background)};"
            f"  border: {border};"
            f"  border-radius: {LAYOUT.radius8}px;"
            "}"
        )

    # ── Clip to bounds ───────────────────────────────────────────────────────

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
