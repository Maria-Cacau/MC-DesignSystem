from collections.abc import Callable
from dataclasses import dataclass, replace

from PyQt6.QtCore import QSize, Qt
from PyQt6.QtGui import QColor, QFont, QIcon, QPainter, QPixmap
from PyQt6.QtWidgets import (QWIDGETSIZE_MAX, QGraphicsOpacityEffect,
                             QPushButton, QSizePolicy)

from maria_cacau.design_system.handlers import DSLoadingHandler
from maria_cacau.design_system.v6.tokens import (COLORS, LAYOUT, DSFontFamily,
                                                 DSIconSize, DSTypographyToken,
                                                 qss_color)

from ..images.image import DSImage
from ..images.imageable import DSImageable
from .states import DSButtonState
from .types import DSButtonType, DSButtonWidth

_DISABLED_OPACITY = 0.35
_ICON_TEXT_GAP    = 6
_QT_ICON_TEXT_GAP = 3

_BUTTON_FONT = DSTypographyToken(DSFontFamily.SANS, 13, QFont.Weight.Medium)


@dataclass(frozen=True)
class _DSButtonPalette:
    bg:       QColor
    bg_hover: QColor
    text:     QColor
    border:   QColor | None = None


class DSButton(DSImageable, QPushButton, DSLoadingHandler):

    def __init__(
        self,
        text: str,
        type: DSButtonType = DSButtonType.PRIMARY,
        width_mode: DSButtonWidth = DSButtonWidth.DEFAULT,
        image: DSImage | None = None,
        parent=None,
    ) -> None:
        super().__init__(text, parent)
        self.setFont(_BUTTON_FONT.to_qfont())

        self._label = text
        self._type  = type
        self._state = DSButtonState.DEFAULT
        self._width_mode = width_mode

        self.color:      QColor | None = None
        self.text_color: QColor | None = None

        self.setFixedHeight(type.height)
        self._apply_width()

        self._setup_loading()
        self.set_image(image)

    # ── API pública ──────────────────────────────────────────────────────────

    @property
    def width_mode(self) -> DSButtonWidth:
        return self._width_mode

    @width_mode.setter
    def width_mode(self, width_mode: DSButtonWidth) -> None:
        self._width_mode = width_mode
        self._apply_width()

    def _apply_image(self) -> None:
        color = self._apply_style()
        if self.image is None:
            self.setIcon(QIcon())
            return
        parity_dy = ((self.height() - DSIconSize.SM) % 2) / 2
        icon = self.image.resolved(DSIconSize.SM, color, parity_dy)
        extra = _ICON_TEXT_GAP - _QT_ICON_TEXT_GAP if self._label else 0
        self.setIcon(_with_trailing_space(icon.pixmap, extra) if extra else icon.icon)
        self.setIconSize(QSize(DSIconSize.SM + extra, DSIconSize.SM))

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
        self._apply_image()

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

    def _apply_style(self) -> QColor:
        palette = self._resolve_palette()

        border_css = f"1px solid {qss_color(palette.border)}" if palette.border else "none"
        rules = [
            "QPushButton {"
            f"  background-color: {qss_color(palette.bg)};"
            f"  color: {qss_color(palette.text)};"
            f"  border-radius: {LAYOUT.radius4}px;"
            f"  border: {border_css};"
            f"  padding: 0 {LAYOUT.space14}px;"
            "}",
            f"QPushButton:hover {{ background-color: {qss_color(palette.bg_hover)}; }}",
        ]
        self.setStyleSheet(" ".join(rules))
        return palette.text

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


def _with_trailing_space(pixmap: QPixmap | None, width: int) -> QIcon:
    if pixmap is None:
        return QIcon()
    ratio = pixmap.devicePixelRatio()
    padded = QPixmap(pixmap.width() + round(width * ratio), pixmap.height())
    padded.setDevicePixelRatio(ratio)
    padded.fill(Qt.GlobalColor.transparent)
    painter = QPainter(padded)
    painter.drawPixmap(0, 0, pixmap)
    painter.end()
    return QIcon(padded)
