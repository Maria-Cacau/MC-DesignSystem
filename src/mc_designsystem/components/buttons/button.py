from collections.abc import Callable
from dataclasses import dataclass, replace

from PyQt6.QtCore import QSize
from PyQt6.QtGui import QColor, QFont, QIcon
from PyQt6.QtWidgets import (QWIDGETSIZE_MAX, QGraphicsOpacityEffect,
                             QPushButton, QSizePolicy)

from maria_cacau.design_system.handlers import DSLoadingHandler
from maria_cacau.design_system.v6.tokens import (COLORS, LAYOUT, DSFontFamily,
                                                 DSIcon, DSIconSize,
                                                 DSTypographyToken)

from ..icons._icon_paint import icon_pixmap

from .states import DSButtonState
from .types import DSButtonType, DSButtonWidth

_DISABLED_OPACITY = 0.35

_BUTTON_FONT = DSTypographyToken(DSFontFamily.SANS, 13, QFont.Weight.Medium)


@dataclass(frozen=True)
class _DSButtonPalette:
    bg:       QColor
    bg_hover: QColor
    text:     QColor
    border:   QColor | None = None


class DSButton(QPushButton, DSLoadingHandler):

    def __init__(
        self,
        text: str,
        type: DSButtonType = DSButtonType.PRIMARY,
        width_mode: DSButtonWidth = DSButtonWidth.DEFAULT,
        icon: DSIcon | None = None,
        parent=None,
    ) -> None:
        super().__init__(text, parent)
        self.setFont(_BUTTON_FONT.to_qfont())

        self._label = text
        self._type  = type
        self._state = DSButtonState.DEFAULT
        self._width_mode = width_mode
        self._icon = icon

        self.color:      QColor | None = None
        self.text_color: QColor | None = None

        self.setFixedHeight(type.height)
        self._apply_width()

        self._setup_loading()
        self._apply_style()

    # ── API pública ──────────────────────────────────────────────────────────

    @property
    def width_mode(self) -> DSButtonWidth:
        return self._width_mode

    @width_mode.setter
    def width_mode(self, width_mode: DSButtonWidth) -> None:
        self._width_mode = width_mode
        self._apply_width()

    @property
    def icon_glyph(self) -> DSIcon | None:
        return self._icon

    def set_icon(self, icon: DSIcon | None) -> None:
        self._icon = icon
        self._apply_style()

    def update_state(self, state: DSButtonState) -> None:
        self._state = state

        # Todo estado parte da mesma base — sem isso, um DISABLED anterior
        # deixaria a opacidade e o enabled=False presos numa transição pra
        # LOADING, já que só DEFAULT limpava esses dois explicitamente.
        self._stop_loading()
        self.setEnabled(True)
        self.setGraphicsEffect(None)

        match state:
            case DSButtonState.DEFAULT:
                self.setText(self._label)

            case DSButtonState.DISABLED:
                self.setText(self._label)
                self.setEnabled(False)
                effect = QGraphicsOpacityEffect(self)
                effect.setOpacity(_DISABLED_OPACITY)
                self.setGraphicsEffect(effect)

            case DSButtonState.LOADING:
                self._start_loading()

    def set_action(self, callback: Callable[[], None]) -> None:
        self.clicked.connect(callback)

    def refresh_style(self) -> None:
        """Reaplica o QSS — chamar após mudar `color`/`text_color` manualmente."""
        self._apply_style()

    # ── Largura ──────────────────────────────────────────────────────────────

    def _apply_width(self) -> None:
        # Zera tudo antes de aplicar: alternar de modo não pode herdar o
        # mínimo/máximo fixo do modo anterior.
        self.setMinimumWidth(0)
        self.setMaximumWidth(QWIDGETSIZE_MAX)
        self.setSizePolicy(QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed)

        if self._type.is_square:
            self.setFixedWidth(self._type.height)
            return

        if self._width_mode.fits_text:
            self.setMinimumWidth(self._width_mode.min_width)
            self.setSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)
        elif self._type.min_width is not None:
            self.setMinimumWidth(self._type.min_width)

    # ── Estilo ───────────────────────────────────────────────────────────────

    def _apply_style(self) -> None:
        palette = self._resolve_palette()

        border_css = f"1px solid {palette.border.name()}" if palette.border else "none"
        rules = [
            "QPushButton {"
            f"  background-color: {palette.bg.name()};"
            f"  color: {palette.text.name()};"
            f"  border-radius: {LAYOUT.radius4}px;"
            f"  border: {border_css};"
            f"  padding: 0 {LAYOUT.space14}px;"
            "}",
            f"QPushButton:hover {{ background-color: {palette.bg_hover.name()}; }}",
        ]
        self.setStyleSheet(" ".join(rules))
        self._apply_icon(palette.text)

    def _apply_icon(self, color: QColor) -> None:
        if self._icon is None:
            self.setIcon(QIcon())
            return
        # QIcon is placed at an integer offset: an odd leftover floors half a pixel above the button center.
        parity_dy = ((self.height() - DSIconSize.SM) % 2) / 2
        self.setIcon(QIcon(icon_pixmap(self._icon, DSIconSize.SM, color, parity_dy)))
        self.setIconSize(QSize(DSIconSize.SM, DSIconSize.SM))

    def _resolve_palette(self) -> _DSButtonPalette:
        match self._type:
            case DSButtonType.PRIMARY:
                palette = _DSButtonPalette(bg=COLORS.bg_brand, bg_hover=COLORS.bg_brand_hovered, text=COLORS.fg_inverse)
            case DSButtonType.SECONDARY:
                palette = _DSButtonPalette(
                    bg=COLORS.bg_surface_subtle, bg_hover=COLORS.border_subtle,
                    text=COLORS.fg_default, border=COLORS.border_default,
                )
            case DSButtonType.ICON:
                # TODO: paleta default ainda não definida
                palette = _DSButtonPalette(bg=COLORS.bg_surface, bg_hover=COLORS.bg_surface_subtle, text=COLORS.fg_muted)

        if self.color is not None:
            palette = replace(palette, bg=self.color)
        if self.text_color is not None:
            palette = replace(palette, text=self.text_color)

        return palette

    # ── DSLoadingHandler ─────────────────────────────────────────────────────

    def _on_loading_tick(self, frame: str) -> None:
        self.setText(frame)

    # ── QPushButton ──────────────────────────────────────────────────────────

    def mousePressEvent(self, event) -> None:
        if self._state == DSButtonState.LOADING:
            return
        super().mousePressEvent(event)
