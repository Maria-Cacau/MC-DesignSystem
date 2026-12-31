"""Container base com fundo, borda e sombra."""

from collections.abc import Callable, Iterable
from functools import lru_cache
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
    QPaintEvent,
    QPen,
    QResizeEvent,
    QShowEvent,
)
from PyQt6.QtWidgets import QFrame, QGraphicsScene, QWidget

from mc_designsystem.helpers import DSIdentifiable
from mc_designsystem.tokens import LAYOUT, DSPalette, DSShadows

from ..palette import DSPaletteable
from ._internal.card_paint import ds_card_mask, ds_paint_card
from .style import DSContainerStyle

_DEFAULT_PADDING = LAYOUT.space16
_SHADOW = DSShadows.sm
_CORNER = _SHADOW.extent + LAYOUT.radius8
_PATCH_SIDE = 2 * _CORNER + 2


@lru_cache(maxsize=32)
def _shadow_patch(color: str, hollow: bool, ratio: float) -> QImage:
    """Sombra do menor cartão possível, para esticar por fatias; uma imagem por cor e escala."""
    side = _PATCH_SIDE
    margin = _SHADOW.extent
    image = QImage(
        int(side * ratio), int(side * ratio), QImage.Format.Format_ARGB32_Premultiplied
    )
    image.setDevicePixelRatio(ratio)
    image.fill(Qt.GlobalColor.transparent)

    card = QRectF(margin, margin, side - 2 * margin, side - 2 * margin)
    shape = QPainterPath()
    shape.addRoundedRect(card, LAYOUT.radius8, LAYOUT.radius8)
    inner = QPainterPath()
    inner.addRoundedRect(
        card.adjusted(1, 1, -1, -1), LAYOUT.radius8 - 1, LAYOUT.radius8 - 1
    )
    scene = QGraphicsScene()
    item = scene.addPath(
        shape.subtracted(inner) if hollow else shape,
        QPen(Qt.PenStyle.NoPen),
        QBrush(QColor(color)),
    )
    item.setGraphicsEffect(_SHADOW.effect())
    painter = QPainter(image)
    scene.render(painter, QRectF(0, 0, side, side), QRectF(0, 0, side, side))
    if not hollow:
        # O miolo é do container. A coroa de 1px que sobra tem a cor da borda dele, para
        # preencher a franja que a máscara serrilhada deixa fora da curva suavizada.
        painter.setCompositionMode(
            QPainter.CompositionMode.CompositionMode_DestinationOut
        )
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        painter.fillPath(inner, Qt.GlobalColor.black)
    painter.end()
    return image


class _DSShadowBackdrop(QWidget):
    """Sombra do container, desenhada num widget irmão atrás dele.

    Um `QGraphicsDropShadowEffect` no próprio container renderiza o widget inteiro num pixmap a
    cada repaint; numa tabela alta com muitas linhas isso custa dezenas de milissegundos por
    passada do mouse.

    `cards` troca a forma única, do tamanho do container, pelas que cruzam a região a pintar; com
    `clips_vertically`, a sombra não passa do topo nem da base do container, para formas que rolam.
    """

    def __init__(self, parent: QWidget) -> None:
        super().__init__(parent)
        self._color = QColor(Qt.GlobalColor.transparent)
        self._hollow = False
        self.cards: Callable[[QRect], Iterable[QRect]] | None = None
        self.clips_vertically = False
        self.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents, True)

    def set_look(self, color: QColor, hollow: bool) -> None:
        """`hollow`: o container não tem fundo, então só a coroa da borda projeta sombra."""
        self._color = color
        self._hollow = hollow
        self.update()

    def follow(self, geometry: QRect, visible: bool) -> None:
        """Acompanha a geometria e a visibilidade do container, mexendo só no que mudou."""
        margin = _SHADOW.extent
        target = geometry.adjusted(-margin, -margin, margin, margin)
        if visible and self.geometry() != target:
            self.setGeometry(target)
        if self.isHidden() is visible:
            self.setVisible(visible)

    @override
    def paintEvent(self, event: QPaintEvent) -> None:
        ratio = self.devicePixelRatioF()
        color = self._color.name(QColor.NameFormat.HexArgb)
        patch = _shadow_patch(color, self._hollow, ratio)
        painter = QPainter(self)
        painter.setClipRegion(event.region())
        margin = _SHADOW.extent
        own = self.rect().adjusted(margin, margin, -margin, -margin)
        if self.clips_vertically:
            painter.setClipRect(
                own.adjusted(-margin, 0, margin, 0), Qt.ClipOperation.IntersectClip
            )
        for card in (own,) if self.cards is None else self.cards(event.rect()):
            shape = card.adjusted(-margin, -margin, margin, margin)
            self._paint_shadow(painter, shape, patch, ratio)

    def _paint_shadow(
        self, painter: QPainter, shape: QRect, patch: QImage, ratio: float
    ) -> None:
        xs = (shape.left(), shape.left() + _CORNER, shape.right() + 1 - _CORNER)
        ys = (shape.top(), shape.top() + _CORNER, shape.bottom() + 1 - _CORNER)
        widths = (_CORNER, shape.width() - 2 * _CORNER, _CORNER)
        heights = (_CORNER, shape.height() - 2 * _CORNER, _CORNER)
        sources = (0, _CORNER, _PATCH_SIDE - _CORNER)
        extents = (_CORNER, _PATCH_SIDE - 2 * _CORNER, _CORNER)
        for row in range(3):
            for column in range(3):
                if row == column == 1 and not self._hollow:
                    continue
                painter.drawImage(
                    QRectF(xs[column], ys[row], widths[column], heights[row]),
                    patch,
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
        self._reserve_border()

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
        self._reserve_border()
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

    def _reserve_border(self) -> None:
        inset = 1 if self._bordered else 0
        self.setContentsMargins(inset, inset, inset, inset)

    def _apply_style(self) -> None:
        self._style_backdrop()
        self.update()

    @override
    def paintEvent(self, event: QPaintEvent) -> None:
        border = self._border_color() if self._bordered else None
        ds_paint_card(QPainter(self), self.rect(), self._background(), border)

    # ── Sombra ───────────────────────────────────────────────────────────────

    def _attach_backdrop(self) -> None:
        parent = self.parentWidget()
        if self._backdrop is None:
            if not self._shadow or parent is None:
                return
            self._backdrop = _DSShadowBackdrop(parent)
            self._style_backdrop()
            # O hide vem antes: até o deleteLater rodar, a sombra ainda poderia ser pintada.
            self.destroyed.connect(self._backdrop.hide)
            self.destroyed.connect(self._backdrop.deleteLater)
        elif self._backdrop.parentWidget() is not parent:
            self._backdrop.setParent(parent)
        if parent is not None:
            self._backdrop.stackUnder(self)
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
        if self._backdrop is None:
            return
        # Sem pai, a sombra seria uma janela própria.
        has_parent = self._backdrop.parentWidget() is not None
        self._backdrop.follow(
            self.geometry(), has_parent and self.isVisible() and self._casts_shadow()
        )

    @override
    def changeEvent(self, event: QEvent) -> None:
        super().changeEvent(event)
        if event.type() == QEvent.Type.ParentChange:
            self._attach_backdrop()

    @override
    def moveEvent(self, event: QMoveEvent) -> None:
        super().moveEvent(event)
        self._sync_backdrop()

    @override
    def showEvent(self, event: QShowEvent) -> None:
        super().showEvent(event)
        self._attach_backdrop()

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
        # O desenho arredondado não recorta os filhos: sem a máscara, algo colado numa borda
        # (ex: a barra de acento do stat card) vazaria pelos cantos.
        self.setMask(ds_card_mask(self.size()))
