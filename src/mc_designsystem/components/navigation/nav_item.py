from PyQt6.QtCore import QEvent, QRectF, QSize, Qt
from PyQt6.QtGui import QColor, QFont, QPainter, QPainterPath
from PyQt6.QtWidgets import QAbstractButton, QHBoxLayout, QLabel, QSizePolicy

from maria_cacau.design_system.v6.tokens import (COLORS, LAYOUT, TYPOGRAPHY,
                                                 DSIcon, DSIconSize,
                                                 DSLabelStyle, with_alpha)

from ..badges import DSBadge, DSBadgeSize, DSBadgeStyle
from ..icons._icon_label import DSIconLabel

_OBJECT_NAME = "DSNavItem"
_TEXT_NAME   = "DSNavItemText"

_PADDING_V = LAYOUT.space4
_PADDING_H = LAYOUT.space8
_GAP       = LAYOUT.space8

_HOVER_ALPHA    = 0.08
_ACTIVE_ALPHA   = 0.14
_TAG_GRAY_ALPHA = 0.12

_BAR_WIDTH  = 3
_BAR_HEIGHT = 14
_BAR_RADIUS = 2


class _DSNavItemButton(QAbstractButton):
    """Botão de item da sidebar (privado do pacote; a API pública é `DSNavItem` + `DSSidebar`): ícone, texto e tag opcional.

    É um botão checkable: `setChecked(True)` marca o item ativo, e vários itens
    num QButtonGroup exclusivo se coordenam sozinhos. Desabilitado, perde o
    hover e não recebe cliques.
    """

    def __init__(
        self,
        text: str,
        icon: DSIcon | None = None,
        tag: str | None = None,
        tag_color: QColor | None = None,
        parent=None,
    ) -> None:
        super().__init__(parent)
        self.setObjectName(_OBJECT_NAME)
        self.setCheckable(True)
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)

        self._hovered = False
        self._icon = icon
        self._icon_label: DSIconLabel | None = None
        self._tag = tag
        self._tag_color = tag_color

        self._text_label = QLabel(text)
        self._text_label.setObjectName(_TEXT_NAME)
        self._text_label.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents, True)
        self._tag_badge = DSBadge(DSBadgeStyle(COLORS.bg_brand, COLORS.bg_accent, dot=False), DSBadgeSize.SM)
        self._tag_badge.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents, True)
        self._tag_badge.setSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)

        self._layout = QHBoxLayout(self)
        self._layout.setContentsMargins(_PADDING_H, _PADDING_V, _PADDING_H, _PADDING_V)
        self._layout.setSpacing(_GAP)
        self._layout.addWidget(self._text_label, 1)
        self._layout.addWidget(self._tag_badge)

        self._sync_icon()
        self._sync_tag()
        self._apply_state()
        self.toggled.connect(lambda _: self._apply_state())

    # ── API pública ──────────────────────────────────────────────────────────

    def text(self) -> str:
        return self._text_label.text()

    def setText(self, text: str) -> None:
        self._text_label.setText(text)

    @property
    def icon_glyph(self) -> DSIcon | None:
        return self._icon

    def set_icon(self, icon: DSIcon | None) -> None:
        """`None` remove o ícone."""
        self._icon = icon
        self._sync_icon()
        self._apply_state()

    @property
    def tag(self) -> str | None:
        return self._tag

    @property
    def tag_color(self) -> QColor | None:
        return self._tag_color

    def set_tag(self, text: str | None, color: QColor | None = None) -> None:
        """Pílula à direita. `color` é o fundo; `None` usa o acento (ou o cinza, se desabilitado).
        `text=None` remove a tag."""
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
                overlay = with_alpha(COLORS.fg_inverse, _ACTIVE_ALPHA)
            elif self._hovered:
                overlay = with_alpha(COLORS.fg_inverse, _HOVER_ALPHA)
        if overlay is not None:
            painter.setPen(Qt.PenStyle.NoPen)
            painter.setBrush(overlay)
            painter.drawRoundedRect(rect, LAYOUT.radius6, LAYOUT.radius6)

        if self.isChecked() and self.isEnabled():
            top = (rect.height() - _BAR_HEIGHT) / 2
            bar = QPainterPath()
            bar.addRoundedRect(
                QRectF(-_BAR_RADIUS, top, _BAR_WIDTH + _BAR_RADIUS, _BAR_HEIGHT),
                _BAR_RADIUS, _BAR_RADIUS,
            )
            painter.setBrush(COLORS.bg_accent)
            painter.drawPath(bar)

    # ── Interno ──────────────────────────────────────────────────────────────

    def _foreground(self) -> QColor:
        if not self.isEnabled():
            return COLORS.fg_on_brand_muted
        return DSLabelStyle.nav_item.text_style.color

    def _sync_icon(self) -> None:
        if self._icon is None:
            if self._icon_label is not None:
                self._icon_label.deleteLater()
                self._icon_label = None
            return
        if self._icon_label is None:
            self._icon_label = DSIconLabel(self._icon, DSIconSize.MD, self._foreground())
            self._icon_label.setFixedSize(int(DSIconSize.MD), int(DSIconSize.MD))
            self._icon_label.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents, True)
            self._layout.insertWidget(0, self._icon_label)
        else:
            self._icon_label.set_icon(self._icon)

    def _sync_tag(self) -> None:
        self._tag_badge.setVisible(self._tag is not None)
        if self._tag is None:
            return
        if self._tag_color is not None:
            background, foreground = self._tag_color, COLORS.bg_brand
        elif self.isEnabled():
            background, foreground = COLORS.bg_accent, COLORS.bg_brand
        else:
            background = with_alpha(COLORS.fg_inverse, _TAG_GRAY_ALPHA)
            foreground = COLORS.fg_on_brand_muted
        self._tag_badge.apply(DSBadgeStyle(foreground, background, self._tag, dot=False))

    def _apply_state(self) -> None:
        color = self._foreground()
        font = TYPOGRAPHY.nav_item.to_qfont()
        if self.isChecked():
            font.setWeight(QFont.Weight.DemiBold)
        self._text_label.setFont(font)
        self._text_label.setStyleSheet(
            f"#{_TEXT_NAME} {{ color: {color.name()}; background: transparent; border: none; }}"
        )
        if self._icon_label is not None:
            self._icon_label.set_color(color)
        self.setCursor(
            Qt.CursorShape.PointingHandCursor if self.isEnabled() else Qt.CursorShape.ArrowCursor
        )
        self._sync_tag()
        self.update()
