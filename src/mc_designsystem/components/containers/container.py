"""Container base com fundo, borda e sombra."""

from typing import override

from PyQt6.QtCore import QEvent, QRect, QRectF, Qt
from PyQt6.QtGui import (
    QBrush,
    QColor,
    QHideEvent,
    QImage,
    QMoveEvent,
    QPainter,
    QPainterPath,
    QPen,
    QRegion,
    QResizeEvent,
    QShowEvent,
)
from PyQt6.QtWidgets import QFrame, QGraphicsScene, QWidget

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
_SHADOW = DSShadows.sm


class _DSShadowBackdrop(QWidget):
    """Sombra do container desenhada num widget irmão, atrás dele.

    Um `QGraphicsDropShadowEffect` no próprio container renderiza o widget inteiro num pixmap a
    cada repaint; numa tabela alta com muitas linhas isso custa dezenas de milissegundos por
    passada do mouse. Aqui a sombra é montada uma vez num pixmap pequeno e esticada por fatias.
    """

    def __init__(self, parent: QWidget) -> None:
        super().__init__(parent)
        self._color = QColor(Qt.GlobalColor.transparent)
        self._hollow = False
        self._patch: QImage | None = None
        self.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents, True)

    def set_look(self, color: QColor, hollow: bool) -> None:
        """`hollow`: o container não tem fundo, então só a coroa da borda projeta sombra."""
        self._color = color
        self._hollow = hollow
        self._patch = None
        self.update()

    def follow(self, geometry: QRect) -> None:
        """Acompanha a geometria do container, folgando o que a sombra avança para fora."""
        margin = _SHADOW.extent
        self.setGeometry(geometry.adjusted(-margin, -margin, margin, margin))

    def _build_patch(self, ratio: float) -> QImage:
        # A fatia do canto precisa cobrir a borda da sombra e o arredondamento da forma.
        margin = _SHADOW.extent
        corner = margin + LAYOUT.radius8
        side = 2 * corner + 2
        size = side * ratio
        image = QImage(int(size), int(size), QImage.Format.Format_ARGB32_Premultiplied)
        image.setDevicePixelRatio(ratio)
        image.fill(Qt.GlobalColor.transparent)

        shape = QPainterPath()
        shape.addRoundedRect(
            QRectF(margin, margin, side - 2 * margin, side - 2 * margin),
            LAYOUT.radius8,
            LAYOUT.radius8,
        )
        inner = QPainterPath()
        inner.addRoundedRect(
            QRectF(margin, margin, side - 2 * margin, side - 2 * margin).adjusted(
                1, 1, -1, -1
            ),
            LAYOUT.radius8 - 1,
            LAYOUT.radius8 - 1,
        )
        source = shape.subtracted(inner) if self._hollow else shape
        scene = QGraphicsScene()
        item = scene.addPath(source, QPen(Qt.PenStyle.NoPen), QBrush(self._color))
        item.setGraphicsEffect(_SHADOW.effect())
        painter = QPainter(image)
        scene.render(painter, QRectF(0, 0, side, side), QRectF(0, 0, side, side))
        if not self._hollow:
            # O miolo é do container. A coroa de 1px que sobra tem a cor da borda dele, para
            # preencher a franja que a máscara serrilhada deixa fora da curva suavizada do QSS.
            painter.setCompositionMode(
                QPainter.CompositionMode.CompositionMode_DestinationOut
            )
            painter.setRenderHint(QPainter.RenderHint.Antialiasing)
            painter.fillPath(inner, Qt.GlobalColor.black)
        painter.end()
        return image

    @override
    def paintEvent(self, event) -> None:
        ratio = self.devicePixelRatioF()
        if self._patch is None or self._patch.devicePixelRatio() != ratio:
            self._patch = self._build_patch(ratio)
        corner = _SHADOW.extent + LAYOUT.radius8
        side = int(self._patch.width() / ratio)
        painter = QPainter(self)
        painter.setClipRegion(event.region())
        xs = (0, corner, self.width() - corner)
        ys = (0, corner, self.height() - corner)
        widths = (corner, self.width() - 2 * corner, corner)
        heights = (corner, self.height() - 2 * corner, corner)
        sources = (0, corner, side - corner)
        extents = (corner, side - 2 * corner, corner)
        for row in range(3):
            for column in range(3):
                painter.drawImage(
                    QRectF(xs[column], ys[row], widths[column], heights[row]),
                    self._patch,
                    QRectF(
                        sources[column] * ratio,
                        sources[row] * ratio,
                        extents[column] * ratio,
                        extents[row] * ratio,
                    ),
                )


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
        self._shadow = shadow
        self._backdrop: _DSShadowBackdrop | None = None

        ds_set_style_role(self, DSStyleRole.CONTAINER)
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        self._apply_style()

        self._attach_backdrop()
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

    def _border_color(self) -> QColor:
        """Cor da borda; a subclasse a troca para sinalizar um estado sem mexer na sombra."""
        return self.palette.border_subtle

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
            f"1px solid {qss_color(self._border_color())}" if self._bordered else "none"
        )
        # Seletor por papel de estilo: QLabel herda de QFrame, então "QFrame { }"
        # cascateia borda e fundo para os filhos.
        self._style_backdrop()
        self.setStyleSheet(
            f"{ds_style_selector(DSStyleRole.CONTAINER)} {{"
            f"  background-color: {qss_color(background)};"
            f"  border: {border};"
            f"  border-radius: {LAYOUT.radius8}px;"
            "}"
        )

    # ── Sombra ───────────────────────────────────────────────────────────────

    def _attach_backdrop(self) -> None:
        parent = self.parentWidget()
        if not self._shadow or parent is None:
            return
        if self._backdrop is None:
            self._backdrop = _DSShadowBackdrop(parent)
            self._style_backdrop()
            self.destroyed.connect(self._backdrop.deleteLater)
        elif self._backdrop.parentWidget() is not parent:
            self._backdrop.setParent(parent)
        self._sync_backdrop()

    def _casts_shadow(self) -> bool:
        return self._style is not DSContainerStyle.TRANSPARENT or self._bordered

    def _style_backdrop(self) -> None:
        if self._backdrop is None:
            return
        color = self.palette.border_subtle if self._bordered else self._background()
        self._backdrop.set_look(color, self._style is DSContainerStyle.TRANSPARENT)
        self._sync_backdrop()

    def _sync_backdrop(self) -> None:
        backdrop = self._backdrop
        if backdrop is None:
            return
        backdrop.follow(self.geometry())
        backdrop.stackUnder(self)
        backdrop.setVisible(self.isVisible() and self._casts_shadow())

    @override
    def event(self, event: QEvent) -> bool:
        if event.type() == QEvent.Type.ParentChange:
            self._attach_backdrop()
        return super().event(event)

    @override
    def moveEvent(self, event: QMoveEvent) -> None:
        super().moveEvent(event)
        self._sync_backdrop()

    @override
    def showEvent(self, event: QShowEvent) -> None:
        super().showEvent(event)
        self._sync_backdrop()

    @override
    def hideEvent(self, event: QHideEvent) -> None:
        super().hideEvent(event)
        if self._backdrop is not None:
            self._backdrop.hide()

    # ── Clip to bounds ───────────────────────────────────────────────────────

    @override
    def resizeEvent(self, event: QResizeEvent) -> None:
        super().resizeEvent(event)
        self._update_mask()
        self._sync_backdrop()

    def _update_mask(self) -> None:
        # QSS border-radius arredonda o desenho do próprio QFrame, mas não
        # recorta widgets filhos — sem a máscara, algo colado numa borda (ex:
        # a barra de acento do stat card) vazaria pelos cantos arredondados.
        path = QPainterPath()
        path.addRoundedRect(QRectF(self.rect()), LAYOUT.radius8, LAYOUT.radius8)
        self.setMask(QRegion(path.toFillPolygon().toPolygon()))
