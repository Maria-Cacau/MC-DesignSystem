"""Botão de comando do design system."""

from collections.abc import Callable
from typing import override

from PyQt6.QtCore import QPointF, QRectF, QSize, Qt
from PyQt6.QtGui import QColor, QFont, QIcon, QPainter, QPixmap
from PyQt6.QtWidgets import (
    QWIDGETSIZE_MAX,
    QGraphicsOpacityEffect,
    QPushButton,
    QSizePolicy,
)

from mc_designsystem.handlers import DSLoadingHandler
from mc_designsystem.tokens import (
    LAYOUT,
    DSFontFamily,
    DSIconSize,
    DSPalette,
    DSTypographyToken,
    qss_color,
)

from ..icons._icon_paint import paint_icon
from ..images.image import DSImage
from ..images.imageable import DSImageable
from ..palette import DSPaletteable
from .states import DSButtonState
from .types import DSButtonType, DSButtonWidth

_DISABLED_OPACITY = 0.35
_ICON_TEXT_GAP = 6
_QT_ICON_TEXT_GAP = 3

_BUTTON_FONT = DSTypographyToken(DSFontFamily.SANS, 13, QFont.Weight.Medium)


class DSButton(DSPaletteable, DSImageable, QPushButton, DSLoadingHandler):
    """Botão de comando com tipo visual, estado e ícone opcional.

    O `type` define altura, cores e largura mínima; o `width_mode` decide se o botão respeita essa
    largura mínima ou se ajusta ao texto. As cores vêm da `palette` — `color` e `text_color`
    sobrescrevem fundo e texto, e exigem `refresh_style()` depois de alterados.

    Em `LOADING`, o texto vira uma animação e cliques e teclas são ignorados.

    ```python
    save = DSButton("Salvar", image=DSImage.from_icon(DSIcon.CHECK))
    save.set_action(on_save)
    save.update_state(DSButtonState.LOADING)
    ```
    """

    def __init__(
        self,
        text: str,
        type: DSButtonType = DSButtonType.PRIMARY,
        width_mode: DSButtonWidth = DSButtonWidth.DEFAULT,
        image: DSImage | None = None,
        palette: DSPalette | None = None,
        parent=None,
    ) -> None:
        super().__init__(text, parent)
        self._init_imageable(image)
        self._setup_palette(palette)
        self.setFont(_BUTTON_FONT.to_qfont())

        self._label = text
        self._type = type
        self._state = DSButtonState.DEFAULT
        self._width_mode = width_mode

        self.color: QColor | None = None
        self.text_color: QColor | None = None

        self.setFixedHeight(type.height)
        self._apply_width()

        self._setup_loading()
        self._apply_image()

    # ── API pública ──────────────────────────────────────────────────────────

    @property
    def width_mode(self) -> DSButtonWidth:
        """Regra de largura; alterar reaplica a largura na hora."""
        return self._width_mode

    @width_mode.setter
    def width_mode(self, width_mode: DSButtonWidth) -> None:
        self._width_mode = width_mode
        self._apply_width()

    def _apply_image(self) -> None:
        color = self._apply_style()
        self._icon_color = color
        if self.image is None:
            self.setIcon(QIcon())
            return
        extra = _ICON_TEXT_GAP - _QT_ICON_TEXT_GAP if self._label else 0
        width = DSIconSize.SM + extra
        if self.image.is_icon:
            self.setIcon(_blank_icon(width, DSIconSize.SM))
        else:
            icon = self.image.resolved(DSIconSize.SM, color)
            self.setIcon(
                _with_trailing_space(icon.pixmap, extra) if extra else icon.icon
            )
        self.setIconSize(QSize(width, DSIconSize.SM))

    @override
    def paintEvent(self, event) -> None:
        super().paintEvent(event)
        image = self.image
        if image is None or not image.is_icon:
            return
        resolved = image.resolved(DSIconSize.SM, self._icon_color)
        size = resolved.icon_size
        icon_width = self.iconSize().width()
        text_width = (
            self.fontMetrics().horizontalAdvance(self.text()) + _QT_ICON_TEXT_GAP
            if self.text()
            else 0
        )
        content = self.rect().adjusted(LAYOUT.space14, 0, -LAYOUT.space14, 0)
        left = content.left() + (content.width() - icon_width - text_width) / 2
        top = (self.height() - size) / 2
        painter = QPainter(self)
        paint_icon(
            painter,
            QRectF(
                QPointF(int(left), round(top) + resolved.icon_offset_y),
                QSize(size, size).toSizeF(),
            ),
            resolved.icon_glyph,
            size,
            resolved.icon_color,
        )
        painter.end()

    def update_state(self, state: DSButtonState) -> None:
        """Aplica o estado; toda transição parte do estado padrão, sem herdar o anterior."""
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
        """Conecta `callback` ao clique."""
        self.clicked.connect(callback)

    def refresh_style(self) -> None:
        """Reaplica as cores; necessário após alterar `color` ou `text_color`."""
        self._apply_image()

    def _apply_palette(self) -> None:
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
        bg, bg_hover, text, border = self._resolve_colors()

        border_css = f"1px solid {qss_color(border)}" if border else "none"
        rules = [
            (
                "QPushButton {"
                f"  background-color: {qss_color(bg)};"
                f"  color: {qss_color(text)};"
                f"  border-radius: {LAYOUT.radius4}px;"
                f"  border: {border_css};"
                f"  padding: 0 {LAYOUT.space14}px;"
                "}"
            ),
            f"QPushButton:hover {{ background-color: {qss_color(bg_hover)}; }}",
        ]
        self.setStyleSheet(" ".join(rules))
        return text

    def _resolve_colors(self) -> tuple[QColor, QColor, QColor, QColor | None]:
        palette = self.palette
        match self._type:
            case DSButtonType.PRIMARY:
                bg, bg_hover, text, border = (
                    palette.fill,
                    palette.fill_hover,
                    palette.on_fill,
                    None,
                )
            case DSButtonType.SECONDARY:
                bg, bg_hover, text, border = (
                    palette.surface_subtle,
                    palette.surface_hover,
                    palette.text,
                    palette.border,
                )
            case DSButtonType.ICON:
                bg, bg_hover, text, border = (
                    palette.surface,
                    palette.surface_subtle,
                    palette.text_muted,
                    None,
                )

        if self.color is not None:
            bg = self.color
        if self.text_color is not None:
            text = self.text_color

        return bg, bg_hover, text, border

    # ── DSLoadingHandler ─────────────────────────────────────────────────────

    def _on_loading_tick(self, frame: str) -> None:
        self.setText(frame)

    # ── QPushButton ──────────────────────────────────────────────────────────

    @override
    def mousePressEvent(self, event) -> None:
        if self._state == DSButtonState.LOADING:
            return
        super().mousePressEvent(event)

    @override
    def keyPressEvent(self, event) -> None:
        if self._state == DSButtonState.LOADING:
            return
        super().keyPressEvent(event)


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


def _blank_icon(width: int, height: int) -> QIcon:
    pixmap = QPixmap(width, height)
    pixmap.fill(Qt.GlobalColor.transparent)
    return QIcon(pixmap)
