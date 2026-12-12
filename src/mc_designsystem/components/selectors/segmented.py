"""Controle segmentado do design system."""

from collections.abc import Hashable, Iterable, Sequence
from typing import override

from PyQt6.QtCore import QRectF, Qt, pyqtSignal
from PyQt6.QtGui import QFontMetricsF, QPainter, QPainterPath

from mc_designsystem.components.types import DSOption
from mc_designsystem.helpers import ds_unique_segments
from mc_designsystem.helpers.selection import DSSelectable
from mc_designsystem.tokens import LAYOUT, TYPOGRAPHY, DSPalette

from ..palette import DSPaletteable
from .base import _DEFAULT_ANIMATION_MS, DSSelectorBase

_HEIGHT = 30
_BORDER = 1
_PADDING_H = 6
_RADIUS = LAYOUT.radius4


class DSSegmented(DSPaletteable, DSSelectable, DSSelectorBase):
    """Controle segmentado: opções coladas numa faixa, com seleção única ou múltipla.

    `selected` define a seleção inicial. Com `multiple` ligado, cada segmento marcado fica preenchido
    e não há indicador deslizante; `allow_empty=False` garante ao menos uma opção marcada. A seleção
    vem de `DSSelectable`, e `selection_changed` emite a tupla de opções marcadas.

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
        self._init_selectable(options, multiple, allow_empty)
        super().__init__(
            options, None, animated, animation_ms, parent, identifier=identifier
        )
        initial = self._initial_selection(selected)
        if initial:
            self.set_selected(initial)

    def _apply_palette(self) -> None:
        self.update()

    @override
    def set_multiple(self, multiple: bool) -> None:
        super().set_multiple(multiple)
        self._sync_indicator()

    # ── Hooks da seleção ─────────────────────────────────────────────────────

    @override
    def _validate_options(self, options: Sequence[DSOption]) -> None:
        if self._identifier is not None:
            ds_unique_segments([option.key for option in options])

    def _on_options_changed(self) -> None:
        if self._hover_index >= len(self._options) or (
            self._hover_index != -1 and not self._options[self._hover_index].enabled
        ):
            self._hover_index = -1
        self._sync_indicator()
        self._sync_anchors()
        self.updateGeometry()

    def _on_selection_changed(self) -> None:
        self._sync_indicator()

    # ── Hooks ────────────────────────────────────────────────────────────────

    def _control_height(self) -> int:
        return _HEIGHT

    def _minimum_width(self) -> int:
        metrics = QFontMetricsF(self._font)
        widest = max(metrics.horizontalAdvance(option.text) for option in self._options)
        count = len(self._options)
        return int(count * (widest + 2 * _PADDING_H) + (count + 1) * _BORDER + 0.999)

    def _content_rect(self) -> QRectF:
        return QRectF(self.rect()).adjusted(_BORDER, _BORDER, -_BORDER, -_BORDER)

    def _gap(self) -> float:
        return _BORDER

    def _option_rect(self, index: int) -> QRectF:
        content = self._content_rect()
        count = len(self._options)
        step = (content.width() - _BORDER * (count - 1)) / count + _BORDER
        left = round(content.left() + index * step)
        right = round(content.left() + (index + 1) * step - _BORDER)
        return QRectF(left, content.top(), right - left, content.height())

    def _is_selected(self, index: int) -> bool:
        return self.is_selected(self._options[index])

    def _arrows_select(self) -> bool:
        return not self.multiple

    def _activate(self, index: int) -> None:
        self.toggle(self._options[index])

    def _paint_track(self, painter: QPainter, rect: QRectF) -> None:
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

    def _paint_indicator(self, painter: QPainter, rect: QRectF) -> None:
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(self.palette.fill)
        painter.drawRect(self._bled(rect))

    def _paint_option(
        self,
        painter: QPainter,
        rect: QRectF,
        option: DSOption,
        selected: bool,
        hovered: bool,
    ) -> None:
        painter.setPen(Qt.PenStyle.NoPen)
        if self.multiple:
            filled = selected
            if filled:
                painter.setBrush(self.palette.fill)
                painter.drawRect(self._bled(rect))
        else:
            filled = self._indicator_rect.contains(rect.center())
        if hovered and not filled:
            painter.setBrush(self.palette.surface_subtle)
            painter.drawRect(rect)
        if not option.enabled:
            color = self.palette.text_disabled
        elif filled:
            color = self.palette.on_fill
        else:
            color = self.palette.text_muted
        painter.setFont(self._font)
        painter.setPen(color)
        painter.drawText(rect, Qt.AlignmentFlag.AlignCenter, option.text)

    # ── Interno ──────────────────────────────────────────────────────────────

    def _initial_index(self, current: Hashable | None) -> int:
        return -1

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
