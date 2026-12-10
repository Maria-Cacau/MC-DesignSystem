from PyQt6.QtCore import QRectF, Qt
from PyQt6.QtGui import QColor, QPainterPath, QRegion, QResizeEvent
from PyQt6.QtWidgets import QFrame

from maria_cacau.design_system.v6.tokens import COLORS, LAYOUT, Shadows

from .style import DSContainerStyle

_DEFAULT_PADDING = LAYOUT.space16
_OBJECT_NAME     = "DSContainer"


def _css_color(color: QColor) -> str:
    # name() descarta o alpha: um fundo transparente viraria preto.
    if color.alpha() == 0:
        return "transparent"
    return color.name()


class DSContainer(QFrame):

    def __init__(
        self,
        style: DSContainerStyle = DSContainerStyle.PLAIN,
        shadow: bool = True,
        padding: int = _DEFAULT_PADDING,
        bordered: bool = True,
        parent=None,
    ) -> None:
        super().__init__(parent)
        self._style = style
        self.padding = padding
        self._bordered = bordered

        self.setObjectName(_OBJECT_NAME)
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        self._apply_style()

        if shadow:
            Shadows.sm.apply(self)

    # ── API pública ──────────────────────────────────────────────────────────

    @property
    def bordered(self) -> bool:
        return self._bordered

    def set_bordered(self, bordered: bool) -> None:
        """Sem borda o raio é mantido (afeta só o clip dos filhos)."""
        self._bordered = bordered
        self._apply_style()

    # ── Estilo ───────────────────────────────────────────────────────────────

    def _apply_style(self) -> None:
        background = self._style.background
        border = f"1px solid {COLORS.border_subtle.name()}" if self._bordered else "none"
        # Seletor por objectName: QLabel herda de QFrame, então "QFrame { }"
        # cascateia borda e fundo para os filhos.
        self.setStyleSheet(
            f"#{_OBJECT_NAME} {{"
            f"  background-color: {_css_color(background)};"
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
