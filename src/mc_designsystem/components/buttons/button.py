"""Botão de comando do design system."""

from collections.abc import Callable
from typing import override

from PyQt6.QtCore import QRectF, QSize, Qt
from PyQt6.QtGui import QColor, QFont, QPainter, QPen, QPixmap
from PyQt6.QtWidgets import (
    QWIDGETSIZE_MAX,
    QPushButton,
    QSizePolicy,
)

from mc_designsystem.handlers import DSLoadingHandler
from mc_designsystem.tokens import (
    LAYOUT,
    DSFontFamily,
    DSIconSize,
    DSPalette,
    DSStatusType,
    DSTypographyToken,
)

from ..images.image import DSImage
from ..images.imageable import DSImageable
from .base import DSButtonBase
from .states import DSButtonState, DSButtonVisualState
from .types import DSButtonType, DSButtonWidth

_ICON_SPACING = 4
_ICON_SPACING_WITH_TEXT = 7

_BUTTON_FONT = DSTypographyToken(DSFontFamily.SANS, 13, QFont.Weight.Medium)

_DISABLED_OPACITY = 0.35


class DSButton(DSButtonBase, DSImageable, DSLoadingHandler, QPushButton):
    """Botão de comando com tipo visual, estado e ícone opcional.

    O `width_mode` decide se o botão respeita a largura mínima do tipo ou se ajusta ao texto. As cores
    vêm da `palette` — `color` e `text_color` sobrescrevem fundo e texto, e exigem `refresh_style()`
    depois de alterados.

    Em `LOADING`, o botão mantém exatamente o tamanho que tinha, ícone e texto somem e só o
    indicador de carregamento aparece centralizado; cliques e teclas são ignorados. Ao sair de
    `LOADING`, texto, ícone e regra de largura voltam.

    Quando usar:
        - Para uma ação imediata, como salvar, consultar ou remover.
        - `PRIMARY` na ação principal da tela, `SECONDARY` nas que apoiam e `DESTRUCTIVE` na que
          apaga.

    Quando evitar:
        - Para trocar de tela: use `DSSidebar` ou `DSTabs`.
        - Para escolher entre opções: use `DSSegmented` ou `DSSelectInput`.

    Acessibilidade:
        - Espaço aciona o botão com foco; Enter só aciona o botão padrão de um diálogo.
        - Botão só com ícone precisa de `setAccessibleName`, porque não tem texto para o leitor de
          tela.

    Args:
        type: Tipo visual: define altura, cores e largura mínima. `DESTRUCTIVE` é contornado na cor de
            erro.
        height: Altura em pixels no lugar da do tipo (30), para contextos densos como a célula de uma
            tabela; o botão de ícone continua quadrado. `None` usa a do tipo.

    ```python
    save = DSButton("Salvar", image=DSImage.from_icon(DSIcon.CHECK))
    save.set_action(on_save)
    save.update_state(DSButtonState.LOADING)
    ```
    """

    def __init__(
        self,
        text: str,
        type: DSButtonType = DSButtonType.PRIMARY,  # noqa: A002  # nome público do parâmetro
        width_mode: DSButtonWidth = DSButtonWidth.DEFAULT,
        image: DSImage | None = None,
        palette: DSPalette | None = None,
        parent=None,
        *,
        height: int | None = None,
        identifier: str | None = None,
    ) -> None:
        super().__init__(text, parent)
        self._init_loading()
        self._init_imageable(image)
        self._init_button_base(_BUTTON_FONT, palette)
        self.setFont(self._content_font)

        self._label = text
        self._type = type
        self._state = DSButtonState.DEFAULT
        self._width_mode = width_mode
        self._height = height

        self.color: QColor | None = None
        self.text_color: QColor | None = None

        self.setFixedHeight(self.button_height)
        self._apply_width()

        self._apply_image()
        self._init_identifier(identifier)

    # ── API pública ──────────────────────────────────────────────────────────

    @property
    def width_mode(self) -> DSButtonWidth:
        """Regra de largura; alterar reaplica a largura na hora."""
        return self._width_mode

    @width_mode.setter
    def width_mode(self, width_mode: DSButtonWidth) -> None:
        self._width_mode = width_mode
        self._apply_width()

    @property
    def button_height(self) -> int:
        """Altura efetiva, em pixels: a definida em `set_height` ou, sem ela, a do `type`."""
        return self._type.height if self._height is None else self._height

    def set_height(self, height: int | None) -> None:
        """Define a altura do botão; `None` volta à altura do `type`."""
        self._height = height
        self.setFixedHeight(self.button_height)
        self._apply_width()
        self.updateGeometry()

    def _apply_image(self) -> None:
        self.updateGeometry()
        self.update()

    @override
    def visual_state(self) -> DSButtonVisualState:
        if self.is_loading:
            return DSButtonVisualState.NORMAL
        state = super().visual_state()
        if state is not DSButtonVisualState.DISABLED and self.isDown():
            return DSButtonVisualState.PRESSED
        return state

    @override
    def sizeHint(self) -> QSize:
        metrics = self.fontMetrics()
        image = None if self.is_loading else self.image
        text = self.text()
        if text:
            width = metrics.horizontalAdvance(text)
        elif image is None:
            width = metrics.size(Qt.TextFlag.TextShowMnemonic, "XXXX").width()
        else:
            width = 0
        if image is not None:
            width += DSIconSize.SM + (
                _ICON_SPACING_WITH_TEXT if text else _ICON_SPACING
            )
        border = 2 if self._resolve_colors()[3] is not None else 0
        return QSize(width + 2 * LAYOUT.space14 + border, self.button_height)

    @override
    def minimumSizeHint(self) -> QSize:
        return self.sizeHint()

    @override
    def paintEvent(self, event) -> None:
        if self.isEnabled() or self.is_loading:
            painter = QPainter(self)
            self._paint_button(painter)
            painter.end()
            return
        ratio = self.devicePixelRatioF()
        layer = QPixmap(self.size() * ratio)
        layer.setDevicePixelRatio(ratio)
        layer.fill(Qt.GlobalColor.transparent)
        layer_painter = QPainter(layer)
        self._paint_button(layer_painter)
        layer_painter.end()
        painter = QPainter(self)
        painter.setOpacity(_DISABLED_OPACITY)
        painter.drawPixmap(0, 0, layer)
        painter.end()

    def _paint_button(self, painter: QPainter) -> None:
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        background, border = self._surface_colors(self.visual_state())
        rect = QRectF(self.rect())
        radius = LAYOUT.radius4
        if border is not None:
            painter.setPen(QPen(border, 1))
            rect = rect.adjusted(0.5, 0.5, -0.5, -0.5)
            radius -= 0.5
        else:
            painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(background)
        painter.drawRoundedRect(rect, radius, radius)
        padding = 0 if self._type.is_square else LAYOUT.space14
        content = QRectF(self.rect()).adjusted(padding, 0, -padding, 0)
        self._paint_content(painter, content, None if self.is_loading else self.image)

    @override
    def _content_color(self, state: DSButtonVisualState) -> QColor:
        return self._resolve_colors()[2]

    def _surface_colors(
        self, state: DSButtonVisualState
    ) -> tuple[QColor, QColor | None]:
        background, hover, _, border = self._resolve_colors()
        match state:
            case DSButtonVisualState.HOVER | DSButtonVisualState.PRESSED:
                return hover, border
            case _:
                return background, border

    def update_state(self, state: DSButtonState) -> None:
        """Aplica o estado; toda transição parte do estado padrão, sem herdar o anterior."""
        self._state = state
        self.set_loading(state == DSButtonState.LOADING)
        self.setEnabled(state == DSButtonState.DEFAULT)
        if state != DSButtonState.LOADING:
            self.setText(self._label)

    def set_action(self, callback: Callable[[], None]) -> None:
        """Conecta `callback` ao clique."""
        self.clicked.connect(callback)

    def refresh_style(self) -> None:
        """Reaplica as cores; necessário após alterar `color` ou `text_color`."""
        self.update()

    def _apply_palette(self) -> None:
        self.updateGeometry()
        self.update()

    # ── Largura ──────────────────────────────────────────────────────────────

    def _apply_width(self) -> None:
        # Zera tudo antes de aplicar: alternar de modo não pode herdar o
        # mínimo/máximo fixo do modo anterior.
        self.setMinimumWidth(0)
        self.setMaximumWidth(QWIDGETSIZE_MAX)
        self.setSizePolicy(QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed)

        if self._type.is_square:
            self.setFixedWidth(self.button_height)
            return

        if self._width_mode.fits_text:
            self.setMinimumWidth(self._width_mode.min_width)
            self.setSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)
        elif self._type.min_width is not None:
            self.setMinimumWidth(self._type.min_width)

    # ── Estilo ───────────────────────────────────────────────────────────────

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
            case DSButtonType.DESTRUCTIVE:
                error = DSStatusType.ERROR
                bg, bg_hover, text, border = (
                    palette.surface,
                    error.palette.tint,
                    error.color,
                    error.color,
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

    def _hide_loading_content(self) -> None:
        self.setText("")

    def _show_loading_content(self) -> None:
        self.setText(self._label)
        self.updateGeometry()

    def _on_loading_tick(self, frame: str) -> None:
        self.setText(frame)
