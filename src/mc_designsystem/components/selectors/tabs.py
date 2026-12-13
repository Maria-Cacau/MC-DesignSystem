"""Abas do design system."""

from collections.abc import Hashable, Sequence
from dataclasses import replace
from typing import override

from PyQt6.QtCore import QEvent, QRectF, QSignalBlocker, QSize, Qt, pyqtSignal
from PyQt6.QtGui import (
    QFocusEvent,
    QFontMetricsF,
    QKeyEvent,
    QMouseEvent,
    QPainter,
    QPaintEvent,
    QPen,
)
from PyQt6.QtWidgets import QProxyStyle, QSizePolicy, QStyle, QTabBar

from mc_designsystem.components.types import DSOption
from mc_designsystem.helpers import (
    DSIdentifierPart,
    ds_part_name,
    ds_unique_segments,
)
from mc_designsystem.tokens import LAYOUT, TYPOGRAPHY, DSPalette

from ..palette import DSPaletteable
from .base import _DEFAULT_ANIMATION_MS, DSSelectorBase

_TAB_HEIGHT = 28
_PADDING = 3
_GAP = 2
_BORDER = 1
_PADDING_H = LAYOUT.space12
_TRACK_RADIUS = LAYOUT.radius8
_TAB_RADIUS = LAYOUT.radius6
_SHADOW_OFFSET = 1
_RING_WIDTH = 2
_INSET = _PADDING + _BORDER
_KEYBOARD_FOCUS = (
    Qt.FocusReason.TabFocusReason,
    Qt.FocusReason.BacktabFocusReason,
    Qt.FocusReason.ShortcutFocusReason,
)


class _DSTabBarStyle(QProxyStyle):
    @override
    def pixelMetric(self, metric, option=None, widget=None) -> int:
        if metric == QStyle.PixelMetric.PM_TabBarTabOverlap:
            return 0
        return super().pixelMetric(metric, option, widget)


class DSTabs(DSPaletteable, DSSelectorBase, QTabBar):
    """Abas de seleção única, com um indicador que desliza até a aba escolhida.

    É um `QTabBar`: cada aba é nativa, com seleção por clique, setas, foco e acessibilidade do Qt,
    e o design system só redesenha. O anel de foco só aparece quando o foco veio do teclado.
    `current_changed` emite a chave da aba escolhida.

    As abas não são widgets, então com `identifier` o nome `<id>.option.<chave>` fica em
    `tabData(posição)`, e o texto da aba é o `accessibleTabName` que o leitor de tela fala.
    `option_index` e `option_rect` acham a posição e o retângulo da opção.

    Quando usar:
        - Para dividir uma tela em visões do mesmo assunto, uma por vez.

    Quando evitar:
        - Para ir a outra parte do app: use `DSSidebar`.
        - Para filtrar a mesma lista: use `DSSegmented`.

    Acessibilidade:
        - As setas trocam a aba, e o anel de foco aparece só para quem usa o teclado.
        - O leitor de tela fala o texto da aba.

    Args:
        options: Abas, da esquerda para a direita.
        current: Chave da aba escolhida no início; sem ela, vale a primeira habilitada.

    ```python
    tabs = DSTabs([DSOption("orders", "Pedidos"), DSOption("clients", "Clientes")])
    tabs.current_changed.connect(show_page)
    ```
    """

    _IDENTIFIER_PARTS = ()

    current_changed = pyqtSignal(object)

    def __init__(
        self,
        options: Sequence[DSOption],
        current: Hashable | None = None,
        animated: bool = True,
        animation_ms: int = _DEFAULT_ANIMATION_MS,
        palette: DSPalette | None = None,
        parent=None,
        *,
        identifier: str | None = None,
    ) -> None:
        self._setup_palette(palette)
        self._font = TYPOGRAPHY.caption_medium.to_qfont()
        self._font_active = TYPOGRAPHY.caption_strong.to_qfont()
        self._keyboard_focus = False
        self._hover_index = -1
        self._options = list(options)
        super().__init__(parent)
        self._init_selector(options, animated, animation_ms)
        self._tab_style = _DSTabBarStyle()
        self.setStyle(self._tab_style)
        self.setExpanding(False)
        self.setDrawBase(False)
        self.setUsesScrollButtons(False)
        self.setElideMode(Qt.TextElideMode.ElideNone)
        self.setMouseTracking(True)
        self.setFocusPolicy(Qt.FocusPolicy.StrongFocus)
        self.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        self.setFixedHeight(_TAB_HEIGHT + 2 * _INSET)
        for index, option in enumerate(self._options):
            self.addTab(option.text)
            self.setAccessibleTabName(index, option.text)
            self.setTabEnabled(index, option.enabled)
        initial = self._initial_index(current)
        self.setCurrentIndex(initial)
        self._move_indicator(initial)
        self._indicator_rect = self._target_indicator_rect()
        self.currentChanged.connect(self._on_current_changed)
        self._init_identifier(identifier)

    def _apply_palette(self) -> None:
        self.update()

    def _apply_identifier(self, identifier: str | None) -> None:
        super()._apply_identifier(identifier)
        if identifier is not None:
            ds_unique_segments([option.key for option in self._options])
        for index, option in enumerate(self._options):
            self.setTabData(
                index, ds_part_name(identifier, DSIdentifierPart.OPTION, option.key)
            )

    @property
    def current_key(self) -> Hashable | None:
        """Chave da aba selecionada."""
        if self._current_index == -1:
            return None
        return self._options[self._current_index].key

    def set_current(self, key: Hashable) -> None:
        """Seleciona a aba de `key`; aba desabilitada é ignorada e chave desconhecida levanta `ValueError`."""
        index = self._index_of(key)
        if index == self._current_index or not self._options[index].enabled:
            return
        self.setCurrentIndex(index)

    def set_option_enabled(self, key: Hashable, enabled: bool) -> None:
        """Habilita ou desabilita uma aba, sem mudar a atual; chave desconhecida levanta `ValueError`."""
        index = self._index_of(key)
        self._options[index] = replace(self._options[index], enabled=enabled)
        if not enabled and index == self._hover_index:
            self._hover_index = -1
        with QSignalBlocker(self):
            self.setTabEnabled(index, enabled)
            self.setCurrentIndex(self._current_index)
        self.update()

    # ── Geometria ────────────────────────────────────────────────────────────

    @override
    def sizeHint(self) -> QSize:
        metrics = QFontMetricsF(self._font_active)
        widest = max(metrics.horizontalAdvance(option.text) for option in self._options)
        count = len(self._options)
        width = count * (widest + 2 * _PADDING_H) + (count - 1) * _GAP + 2 * _INSET
        return QSize(int(width + 0.999), self.height())

    @override
    def minimumSizeHint(self) -> QSize:
        return self.sizeHint()

    @override
    def tabSizeHint(self, index: int) -> QSize:
        edges = self._tab_edges()
        return QSize(edges[index + 1] - edges[index], self.height())

    @override
    def _option_rect(self, index: int) -> QRectF:
        count = len(self._options)
        content = QRectF(self.rect()).adjusted(_INSET, _INSET, -_INSET, -_INSET)
        width = (content.width() - _GAP * (count - 1)) / count
        return QRectF(
            content.left() + index * (width + _GAP),
            content.top(),
            width,
            content.height(),
        )

    def _tab_edges(self) -> list[int]:
        count = len(self._options)
        step = (self.width() - 2 * _INSET - _GAP * (count - 1)) / count + _GAP
        middles = [round(_INSET + i * step - _GAP / 2) for i in range(1, count)]
        return [0, *middles, self.width()]

    @override
    def resizeEvent(self, event) -> None:
        super().resizeEvent(event)
        self._animation.stop()
        self._indicator_rect = self._target_indicator_rect()
        self.update()

    # ── Desenho ──────────────────────────────────────────────────────────────

    @override
    def paintEvent(self, event: QPaintEvent) -> None:
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        painter.setRenderHint(QPainter.RenderHint.TextAntialiasing)
        half = _BORDER / 2
        painter.setPen(self.palette.border_subtle)
        painter.setBrush(self.palette.surface_subtle)
        painter.drawRoundedRect(
            QRectF(self.rect()).adjusted(half, half, -half, -half),
            _TRACK_RADIUS,
            _TRACK_RADIUS,
        )
        if self._current_index != -1:
            self._paint_indicator(painter)
        for index, option in enumerate(self._options):
            selected = index == self._current_index
            if not option.enabled:
                color = self.palette.text_disabled
            elif selected or index == self._hover_index:
                color = self.palette.text
            else:
                color = self.palette.text_muted
            painter.setFont(self._font_active if selected else self._font)
            painter.setPen(color)
            painter.drawText(
                self._option_rect(index), Qt.AlignmentFlag.AlignCenter, option.text
            )
        painter.end()
        if self.shows_focus_ring and self._current_index != -1:
            self._paint_focus_ring()

    def _paint_indicator(self, painter: QPainter) -> None:
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(self.palette.shadow)
        painter.drawRoundedRect(
            self._indicator_rect.translated(0, _SHADOW_OFFSET),
            _TAB_RADIUS,
            _TAB_RADIUS,
        )
        painter.setBrush(self.palette.surface)
        painter.drawRoundedRect(self._indicator_rect, _TAB_RADIUS, _TAB_RADIUS)

    def _paint_focus_ring(self) -> None:
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        half = _RING_WIDTH / 2
        rect = self._option_rect(self._current_index).adjusted(-half, -half, half, half)
        pen = QPen(self.palette.border_focus)
        pen.setWidthF(_RING_WIDTH)
        painter.setPen(pen)
        painter.setBrush(Qt.BrushStyle.NoBrush)
        painter.drawRoundedRect(rect, _TAB_RADIUS + half, _TAB_RADIUS + half)

    # ── Mouse e foco ─────────────────────────────────────────────────────────

    @property
    def shows_focus_ring(self) -> bool:
        """Anel de foco visível: só com foco vindo do teclado, nunca de clique."""
        return self.hasFocus() and self._keyboard_focus

    @override
    def mouseMoveEvent(self, event: QMouseEvent) -> None:
        index = self.tabAt(event.position().toPoint())
        if index != -1 and not self._options[index].enabled:
            index = -1
        self.setCursor(
            Qt.CursorShape.PointingHandCursor
            if index != -1
            else Qt.CursorShape.ArrowCursor
        )
        if index != self._hover_index:
            self._hover_index = index
            self.update()
        super().mouseMoveEvent(event)

    @override
    def leaveEvent(self, event: QEvent) -> None:
        self._hover_index = -1
        self.unsetCursor()
        self.update()
        super().leaveEvent(event)

    @override
    def focusInEvent(self, event: QFocusEvent) -> None:
        self._keyboard_focus = event.reason() in _KEYBOARD_FOCUS
        super().focusInEvent(event)
        self.update()

    @override
    def focusOutEvent(self, event: QFocusEvent) -> None:
        self._keyboard_focus = False
        super().focusOutEvent(event)
        self.update()

    @override
    def keyPressEvent(self, event: QKeyEvent) -> None:
        if not self._keyboard_focus:
            self._keyboard_focus = True
            self.update()
        super().keyPressEvent(event)

    @override
    def mousePressEvent(self, event: QMouseEvent) -> None:
        self._keyboard_focus = False
        self.update()
        super().mousePressEvent(event)

    # ── Interno ──────────────────────────────────────────────────────────────

    def _initial_index(self, current: Hashable | None) -> int:
        if current is not None:
            return self._index_of(current)
        return next((i for i, option in enumerate(self._options) if option.enabled), 0)

    def _on_current_changed(self, index: int) -> None:
        self._move_indicator(index)
        self.current_changed.emit(self.current_key)
