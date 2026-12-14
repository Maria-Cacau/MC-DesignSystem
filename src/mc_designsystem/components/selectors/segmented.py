"""Controle segmentado do design system."""

from collections.abc import Hashable, Iterable, Sequence
from typing import override

from PyQt6.QtCore import QRectF, QSize, Qt, pyqtSignal
from PyQt6.QtGui import QFontMetricsF, QPainter, QPainterPath, QPaintEvent
from PyQt6.QtWidgets import QSizePolicy, QWidget

from mc_designsystem.components.types import DSOption
from mc_designsystem.helpers import (
    DSIdentifierPart,
    ds_apply_part_name,
    ds_unique_segments,
)
from mc_designsystem.helpers.selection import DSSelectable
from mc_designsystem.tokens import LAYOUT, TYPOGRAPHY, DSPalette

from ..palette import DSPaletteable
from ._segment_button import _DSSegmentButton
from ._segment_layout import _DSSegmentLayout
from .base import _DEFAULT_ANIMATION_MS, DSSelectorBase

_HEIGHT = 30
_BORDER = 1
_PADDING_H = 6
_RADIUS = LAYOUT.radius4


class DSSegmented(DSPaletteable, DSSelectable, DSSelectorBase, QWidget):
    """Controle segmentado: opções coladas numa faixa, com seleção única ou múltipla.

    Cada opção é um botão nativo do Qt: o clique, o foco e as setas vêm dele, e com `identifier`
    ele leva o nome `<id>.option.<chave>`. Com `multiple` ligado, cada segmento marcado fica
    preenchido e não há indicador deslizante; `allow_empty=False` garante ao menos uma opção
    marcada. A seleção vem de `DSSelectable`, e `selection_changed` emite a tupla de opções marcadas.

    Quando usar:
        - Para trocar um filtro ou modo entre poucas opções curtas, todas visíveis.
        - Com `multiple`, para marcar mais de uma.

    Quando evitar:
        - Para trocar o conteúdo da tela: use `DSTabs`.
        - Para muitas opções ou textos longos: use `DSSelectInput`.

    Acessibilidade:
        - As setas trocam a opção, e Espaço ou Enter marca ou desmarca a que está com foco.
        - O leitor de tela fala o texto de cada opção.

    Args:
        selected: Opção marcada no início, ou várias com `multiple`; aceita a opção ou a chave dela.

    ```python
    period = DSSegmented(
        [DSOption("day", "Dia"), DSOption("week", "Semana"), DSOption("month", "Mês")],
        selected="week",
        allow_empty=False,
    )
    period.selection_changed.connect(on_period)
    ```
    """

    selection_changed = pyqtSignal(tuple)

    def __init__(
        self,
        options: Sequence[DSOption],
        selected: DSOption | Hashable | Iterable[DSOption | Hashable] | None = None,
        multiple: bool = False,
        allow_empty: bool = True,
        animated: bool = True,
        animation_ms: int = _DEFAULT_ANIMATION_MS,
        palette: DSPalette | None = None,
        parent=None,
        *,
        identifier: str | None = None,
    ) -> None:
        self._setup_palette(palette)
        self._font = TYPOGRAPHY.label.to_qfont()
        self._buttons: list[_DSSegmentButton] = []
        self._button_keys: list[Hashable] = []
        self._init_selectable(options, multiple, allow_empty)
        super().__init__(parent)
        self._init_selector(options, animated, animation_ms)
        self._layout = _DSSegmentLayout(self)
        self._layout.setContentsMargins(_BORDER, _BORDER, _BORDER, _BORDER)
        self._layout.setSpacing(_BORDER)
        self.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        self.setFixedHeight(_HEIGHT)
        self._rebuild_buttons()
        self._indicator_rect = self._target_indicator_rect()
        initial = self._initial_selection(selected)
        if initial:
            self.set_selected(initial)
        self._init_identifier(identifier)

    def _apply_palette(self) -> None:
        for button in self._buttons:
            button.set_palette(self.palette)
        self.update()

    @override
    def set_multiple(self, multiple: bool) -> None:
        super().set_multiple(multiple)
        self._sync_buttons()
        self._sync_indicator()

    def _apply_identifier(self, identifier: str | None) -> None:
        super()._apply_identifier(identifier)
        if identifier is not None:
            ds_unique_segments([option.key for option in self._options])
        for button, option in zip(self._buttons, self._options, strict=False):
            ds_apply_part_name(button, identifier, DSIdentifierPart.OPTION, option.key)

    # ── Hooks da seleção ─────────────────────────────────────────────────────

    @override
    def _validate_options(self, options: Sequence[DSOption]) -> None:
        if self._identifier is not None:
            ds_unique_segments([option.key for option in options])

    def _on_options_changed(self) -> None:
        if [option.key for option in self._options] != self._button_keys:
            self._rebuild_buttons()
        else:
            self._sync_buttons()
        self._sync_indicator()
        self.updateGeometry()

    def _on_selection_changed(self) -> None:
        self._sync_buttons()
        self._sync_indicator()

    # ── Geometria ────────────────────────────────────────────────────────────

    @override
    def sizeHint(self) -> QSize:
        metrics = QFontMetricsF(self._font)
        widest = max(metrics.horizontalAdvance(option.text) for option in self._options)
        count = len(self._options)
        width = count * (widest + 2 * _PADDING_H) + (count + 1) * _BORDER
        return QSize(int(width + 0.999), _HEIGHT)

    @override
    def minimumSizeHint(self) -> QSize:
        return self.sizeHint()

    @override
    def _option_rect(self, index: int) -> QRectF:
        self._layout.setGeometry(self.rect())
        return QRectF(self._buttons[index].geometry())

    @override
    def resizeEvent(self, event) -> None:
        super().resizeEvent(event)
        self._animation.stop()
        self._indicator_rect = self._target_indicator_rect()
        self._on_indicator_changed()

    # ── Desenho ──────────────────────────────────────────────────────────────

    @override
    def paintEvent(self, event: QPaintEvent) -> None:
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        rect = QRectF(self.rect())
        outer = QPainterPath()
        outer.addRoundedRect(rect, _RADIUS, _RADIUS)
        painter.setClipPath(outer)
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(self.palette.surface)
        painter.drawRect(rect)
        painter.setBrush(self.palette.border)
        for index in range(1, len(self._options)):
            painter.drawRect(
                QRectF(
                    self._option_rect(index).left() - _BORDER, 0, _BORDER, rect.height()
                )
            )
        inner = QPainterPath()
        inner.addRect(rect)
        inner.addRoundedRect(
            rect.adjusted(_BORDER, _BORDER, -_BORDER, -_BORDER),
            _RADIUS - _BORDER,
            _RADIUS - _BORDER,
        )
        painter.drawPath(inner)
        painter.setBrush(self.palette.surface_subtle)
        for index, button in enumerate(self._buttons):
            if button.shows_hover:
                painter.drawRect(self._option_rect(index))
        painter.setBrush(self.palette.fill)
        if self.multiple:
            for index, option in enumerate(self._options):
                if self.is_selected(option):
                    painter.drawRect(self._bled(self._option_rect(index)))
        elif self._current_index != -1:
            painter.drawRect(self._bled(self._indicator_rect))

    @override
    def _on_indicator_changed(self) -> None:
        for index, button in enumerate(self._buttons):
            button.set_filled(self._is_filled(index))
        self.update()

    # ── Interno ──────────────────────────────────────────────────────────────

    def _is_filled(self, index: int) -> bool:
        if self.multiple:
            return self.is_selected(self._options[index])
        return self._indicator_rect.contains(self._option_rect(index).center())

    def _rebuild_buttons(self) -> None:
        for button in self._buttons:
            self._layout.removeWidget(button)
            ds_apply_part_name(button, None)
            button.setParent(None)
            button.deleteLater()
        self._buttons = []
        self._button_keys = [option.key for option in self._options]
        for option in self._options:
            button = _DSSegmentButton(option.text, self.palette, self)
            button.hover_changed.connect(self.update)
            button.clicked.connect(
                lambda _checked=False, key=option.key: self._on_clicked(key)
            )
            self._layout.addWidget(button)
            self._buttons.append(button)
        self._apply_identifier(self._identifier)
        self._sync_buttons()

    def _on_clicked(self, key: Hashable) -> None:
        self.toggle(key)
        self._sync_buttons()

    def _sync_buttons(self) -> None:
        chosen = {option.key for option in self.selected_options}
        exclusive = not self.multiple
        for button in self._buttons:
            button.setAutoExclusive(False)
        for button, option in zip(self._buttons, self._options, strict=False):
            button.setChecked(option.key in chosen)
            button.setEnabled(option.enabled)
            button.setText(option.text)
            button.set_focus_hover(self.multiple)
            if option.enabled:
                button.setCursor(Qt.CursorShape.PointingHandCursor)
            else:
                button.unsetCursor()
        for button in self._buttons:
            button.setAutoExclusive(exclusive)
        for index, button in enumerate(self._buttons):
            button.set_filled(self._is_filled(index))

    def _initial_selection(self, selected) -> list:
        if selected is None:
            chosen = []
        elif isinstance(selected, (str, DSOption)) or not isinstance(
            selected, Iterable
        ):
            chosen = [selected]
        else:
            chosen = list(selected)
        if not chosen and not self.allow_empty:
            first = next((option for option in self._options if option.enabled), None)
            chosen = [first] if first else []
        return chosen

    def _sync_indicator(self) -> None:
        chosen = self.selected_options
        index = self._options.index(chosen[0]) if chosen and not self.multiple else -1
        self._move_indicator(index)

    @staticmethod
    def _bled(rect: QRectF) -> QRectF:
        return rect.adjusted(-_BORDER, -_BORDER, _BORDER, _BORDER)
