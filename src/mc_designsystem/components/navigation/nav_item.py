"""Botão de item da barra lateral."""

from dataclasses import replace

from PyQt6.QtCore import QEvent, QRectF, QSize, Qt
from PyQt6.QtGui import QColor, QFont, QPainter, QPainterPath
from PyQt6.QtWidgets import QAbstractButton, QHBoxLayout, QLabel, QSizePolicy

from mc_designsystem.helpers import (
    DSIdentifiable,
    DSIdentifierPart,
    DSStyleRole,
    ds_apply_part_name,
    ds_set_style_role,
    ds_style_selector,
)
from mc_designsystem.tokens import (
    LAYOUT,
    TYPOGRAPHY,
    DSIconSize,
    DSPalette,
    qss_color,
    with_alpha,
)

from ..badges import DSBadge, DSBadgeSize
from ..images._image_label import DSImageLabel
from ..images.image import DSImage
from ..images.imageable import DSImageable
from ..palette import DSPaletteable

_PADDING_V = LAYOUT.space4
_PADDING_H = LAYOUT.space8
_GAP = LAYOUT.space8

_HOVER_ALPHA = 0.08
_ACTIVE_ALPHA = 0.14
_TAG_GRAY_ALPHA = 0.12

_BAR_WIDTH = 3
_BAR_HEIGHT = 14
_BAR_RADIUS = 2


class _DSNavItemButton(DSPaletteable, DSImageable, DSIdentifiable, QAbstractButton):
    """Botão de item da sidebar (privado do pacote; a API pública é `DSNavItem` + `DSSidebar`): ícone, texto e tag opcional.

    É um botão checkable: `setChecked(True)` marca o item ativo, e vários itens
    num QButtonGroup exclusivo se coordenam sozinhos. Desabilitado, perde o
    hover e não recebe cliques.
    """

    _IDENTIFIER_PARTS = (DSIdentifierPart.LABEL,)

    def __init__(
        self,
        text: str,
        image: DSImage | None = None,
        tag: str | None = None,
        tag_color: QColor | None = None,
        palette: DSPalette | None = None,
        parent=None,
        *,
        identifier: str | None = None,
    ) -> None:
        super().__init__(parent)
        self._init_imageable(image)
        self._setup_palette(palette or DSPalette.dark_brand())
        self.setCheckable(True)
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)

        self._hovered = False
        self._icon_label: DSImageLabel | None = None
        self._tag = tag
        self._tag_color = tag_color

        self._text_label = QLabel(text)
        ds_set_style_role(self._text_label, DSStyleRole.NAV_ITEM_TEXT)
        self._text_label.setAttribute(
            Qt.WidgetAttribute.WA_TransparentForMouseEvents, True
        )
        self._tag_badge = DSBadge(
            "", dot=False, size=DSBadgeSize.SM, palette=self.palette
        )
        self._tag_badge.setAttribute(
            Qt.WidgetAttribute.WA_TransparentForMouseEvents, True
        )
        self._tag_badge.setSizePolicy(
            QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed
        )

        self._layout = QHBoxLayout(self)
        self._layout.setContentsMargins(_PADDING_H, _PADDING_V, _PADDING_H, _PADDING_V)
        self._layout.setSpacing(_GAP)
        self._layout.addWidget(self._text_label, 1)
        self._layout.addWidget(self._tag_badge)

        self._apply_image()
        self._sync_tag()
        self._apply_state()
        self.toggled.connect(lambda _: self._apply_state())
        self._init_identifier(identifier)

    # ── API pública ──────────────────────────────────────────────────────────

    def text(self) -> str:
        return self._text_label.text()

    def setText(self, text: str) -> None:
        self._text_label.setText(text)

    @property
    def tag(self) -> str | None:
        return self._tag

    @property
    def tag_color(self) -> QColor | None:
        return self._tag_color

    def _apply_identifier(self, identifier: str | None) -> None:
        super()._apply_identifier(identifier)
        ds_apply_part_name(self._text_label, identifier, DSIdentifierPart.LABEL)

    def _apply_palette(self) -> None:
        self._apply_state()

    def set_tag(self, text: str | None, color: QColor | None = None) -> None:
        """Mostra a pílula à direita do item; `text=None` remove a tag.

        `color` é o fundo; `None` usa o acento (ou o cinza, se desabilitado).
        """
        self._tag = text
        self._tag_color = color
        self._sync_tag()

    # ── Qt ───────────────────────────────────────────────────────────────────

    def sizeHint(self) -> QSize:
        return self.layout().sizeHint()

    def minimumSizeHint(self) -> QSize:
        return self.layout().minimumSize()

    def enterEvent(self, event) -> None:
        self._hovered = True
        self.update()
        super().enterEvent(event)

    def leaveEvent(self, event) -> None:
        self._hovered = False
        self.update()
        super().leaveEvent(event)

    def changeEvent(self, event) -> None:
        super().changeEvent(event)
        if event.type() == QEvent.Type.EnabledChange:
            self._hovered = False
            self._apply_state()

    def paintEvent(self, event) -> None:
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        rect = QRectF(self.rect())

        overlay = None
        if self.isEnabled():
            if self.isChecked():
                overlay = with_alpha(self.palette.fill, _ACTIVE_ALPHA)
            elif self._hovered:
                overlay = with_alpha(self.palette.fill, _HOVER_ALPHA)
        if overlay is not None:
            painter.setPen(Qt.PenStyle.NoPen)
            painter.setBrush(overlay)
            painter.drawRoundedRect(rect, LAYOUT.radius6, LAYOUT.radius6)

        if self.isChecked() and self.isEnabled():
            top = (rect.height() - _BAR_HEIGHT) / 2
            bar = QPainterPath()
            bar.addRoundedRect(
                QRectF(-_BAR_RADIUS, top, _BAR_WIDTH + _BAR_RADIUS, _BAR_HEIGHT),
                _BAR_RADIUS,
                _BAR_RADIUS,
            )
            painter.setBrush(self.palette.accent)
            painter.drawPath(bar)

    # ── Interno ──────────────────────────────────────────────────────────────

    def _foreground(self) -> QColor:
        return self.palette.text if self.isEnabled() else self.palette.text_disabled

    def _apply_image(self) -> None:
        self._sync_icon()
        self._apply_state()

    def _sync_icon(self) -> None:
        if self.image is None:
            if self._icon_label is not None:
                self._icon_label.deleteLater()
                self._icon_label = None
            return
        if self._icon_label is None:
            self._icon_label = DSImageLabel(
                self.image, DSIconSize.MD, self._foreground()
            )
            self._icon_label.setAttribute(
                Qt.WidgetAttribute.WA_TransparentForMouseEvents, True
            )
            self._layout.insertWidget(0, self._icon_label)
        else:
            self._icon_label.set_image(self.image)

    def _sync_tag(self) -> None:
        self._tag_badge.setVisible(self._tag is not None)
        if self._tag is None:
            return
        palette = self.palette
        if self._tag_color is not None:
            tint, on_tint = self._tag_color, palette.on_tint
        elif self.isEnabled():
            tint, on_tint = palette.tint, palette.on_tint
        else:
            tint, on_tint = (
                with_alpha(palette.fill, _TAG_GRAY_ALPHA),
                palette.text_disabled,
            )
        self._tag_badge.set_palette(replace(palette, tint=tint, on_tint=on_tint))
        self._tag_badge.set_text(self._tag)

    def _apply_state(self) -> None:
        color = self._foreground()
        font = TYPOGRAPHY.nav_item.to_qfont()
        if self.isChecked():
            font.setWeight(QFont.Weight.DemiBold)
        self._text_label.setFont(font)
        self._text_label.setStyleSheet(
            f"{ds_style_selector(DSStyleRole.NAV_ITEM_TEXT)} {{ color: {qss_color(color)}; background: transparent; border: none; }}"
        )
        if self._icon_label is not None:
            self._icon_label.set_color(color)
        self.setCursor(
            Qt.CursorShape.PointingHandCursor
            if self.isEnabled()
            else Qt.CursorShape.ArrowCursor
        )
        self._sync_tag()
        self.update()
