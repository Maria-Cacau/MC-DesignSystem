from collections.abc import Hashable, Iterable, Sequence

from PyQt6.QtCore import QRectF, Qt
from PyQt6.QtGui import QFocusEvent, QFontMetricsF, QKeyEvent, QPainter, QPainterPath
from PyQt6.QtWidgets import QWidget

from maria_cacau.design_system.v6.tokens import LAYOUT, TYPOGRAPHY

from .base import _DEFAULT_ANIMATION_MS, DSSelectorBase
from .style import DSSegmentedStyle
from .types import DSSelectorOption

_HEIGHT    = 30
_BORDER    = 1
_PADDING_H = 6
_RADIUS    = LAYOUT.radius4


class DSSegmented(DSSelectorBase):

    def __init__(
        self,
        options: Sequence[DSSelectorOption],
        current: Hashable | Iterable[Hashable] | None = None,
        multiple: bool = False,
        allow_empty: bool = True,
        animated: bool = True,
        animation_ms: int = _DEFAULT_ANIMATION_MS,
        style: DSSegmentedStyle | None = None,
        parent=None,
    ) -> None:
        self._style = style or DSSegmentedStyle()
        self._font = TYPOGRAPHY.label.to_qfont()
        self._multiple = multiple
        self._allow_empty = allow_empty
        self._selected: set[int] = set()
        self._focus_index = -1
        super().__init__(options, current, animated, animation_ms, parent)

    @property
    def style(self) -> DSSegmentedStyle:
        return self._style

    def set_style(self, style: DSSegmentedStyle) -> None:
        self._style = style
        self.update()

    @property
    def multiple(self) -> bool:
        return self._multiple

    @property
    def allow_empty(self) -> bool:
        return self._allow_empty

    @property
    def current_key(self) -> Hashable | tuple[Hashable, ...] | None:
        if self._multiple:
            return self._selected_keys()
        return super().current_key

    def set_current(self, key: Hashable | Iterable[Hashable] | None) -> None:
        """Ignora opções desabilitadas; levanta ValueError para chave desconhecida ou vazio sem allow_empty."""
        if self._multiple:
            self._set_multiple(key)
            return
        if key is None:
            if not self._allow_empty:
                raise ValueError("Empty selection is not allowed")
            if self._current_index != -1:
                self._select(-1)
            return
        super().set_current(key)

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
        if self._multiple:
            return index in self._selected
        return super()._is_selected(index)

    def _activate(self, index: int) -> None:
        if not self._options[index].enabled:
            return
        if self._multiple:
            self._toggle(index)
        elif index != self._current_index:
            self._select(index)
        elif self._allow_empty:
            self._select(-1)

    def _paint_track(self, painter: QPainter, rect: QRectF) -> None:
        outer = QPainterPath()
        outer.addRoundedRect(rect, _RADIUS, _RADIUS)
        painter.setClipPath(outer)
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(self._style.background)
        painter.drawRect(rect)
        painter.setBrush(self._style.border)
        for index in range(1, len(self._options)):
            painter.drawRect(QRectF(self._option_rect(index).left() - _BORDER, 0, _BORDER, rect.height()))
        inner = QPainterPath()
        inner.addRect(rect)
        inner.addRoundedRect(rect.adjusted(_BORDER, _BORDER, -_BORDER, -_BORDER), _RADIUS - _BORDER, _RADIUS - _BORDER)
        painter.drawPath(inner)

    def _paint_indicator(self, painter: QPainter, rect: QRectF) -> None:
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(self._style.selected)
        painter.drawRect(self._bled(rect))

    def _paint_option(
        self,
        painter: QPainter,
        rect: QRectF,
        option: DSSelectorOption,
        selected: bool,
        hovered: bool,
    ) -> None:
        painter.setPen(Qt.PenStyle.NoPen)
        if self._multiple:
            hovered = hovered or (self.hasFocus() and self._options.index(option) == self._focus_index)
            filled = selected
            if filled:
                painter.setBrush(self._style.selected)
                painter.drawRect(self._bled(rect))
        else:
            filled = self._indicator_rect.contains(rect.center())
        if hovered and not filled:
            painter.setBrush(self._style.background_hover)
            painter.drawRect(rect)
        if not option.enabled:
            color = self._style.text_disabled
        elif filled:
            color = self._style.text_selected
        else:
            color = self._style.text
        painter.setFont(self._font)
        painter.setPen(color)
        painter.drawText(rect, Qt.AlignmentFlag.AlignCenter, option.text)

    # ── Eventos ──────────────────────────────────────────────────────────────

    def keyPressEvent(self, event: QKeyEvent) -> None:
        if not self._multiple:
            super().keyPressEvent(event)
            return
        key = event.key()
        if key in (Qt.Key.Key_Left, Qt.Key.Key_Right):
            self._move_focus(-1 if key == Qt.Key.Key_Left else 1)
        elif key in (Qt.Key.Key_Space, Qt.Key.Key_Return, Qt.Key.Key_Enter):
            if self._focus_index != -1:
                self._activate(self._focus_index)
        else:
            QWidget.keyPressEvent(self, event)

    def focusInEvent(self, event: QFocusEvent) -> None:
        super().focusInEvent(event)
        if self._multiple:
            if self._focus_index == -1:
                self._focus_index = self._first_focusable()
            self.update()

    def focusOutEvent(self, event: QFocusEvent) -> None:
        super().focusOutEvent(event)
        self.update()

    # ── Interno ──────────────────────────────────────────────────────────────

    def _initial_index(self, current: Hashable | Iterable[Hashable] | None) -> int:
        if self._multiple:
            self._selected = {self._index_of(key) for key in (current or ())}
            if not self._selected and not self._allow_empty:
                self._selected = {super()._initial_index(None)}
            return -1
        if current is None and self._allow_empty:
            return -1
        return super()._initial_index(current)

    def _first_focusable(self) -> int:
        enabled = [i for i, option in enumerate(self._options) if option.enabled]
        selected = [i for i in enabled if i in self._selected]
        return next(iter(selected or enabled), -1)

    def _move_focus(self, step: int) -> None:
        index = self._focus_index + step
        while 0 <= index < len(self._options):
            if self._options[index].enabled:
                self._focus_index = index
                self.update()
                return
            index += step

    @staticmethod
    def _bled(rect: QRectF) -> QRectF:
        return rect.adjusted(-_BORDER, -_BORDER, _BORDER, _BORDER)

    def _selected_keys(self) -> tuple[Hashable, ...]:
        return tuple(self._options[index].key for index in sorted(self._selected))

    def _set_multiple(self, keys: Iterable[Hashable] | None) -> None:
        requested = {self._index_of(key) for key in (keys or ())}
        if not requested and not self._allow_empty:
            raise ValueError("Empty selection is not allowed")
        indexes = {index for index in requested if self._options[index].enabled}
        if (requested and not indexes) or indexes == self._selected:
            return
        self._selected = indexes
        self.update()
        self.current_changed.emit(self._selected_keys())

    def _toggle(self, index: int) -> None:
        if index in self._selected:
            if not self._allow_empty and len(self._selected) == 1:
                return
            self._selected.discard(index)
        else:
            self._selected.add(index)
        self.update()
        self.current_changed.emit(self._selected_keys())
