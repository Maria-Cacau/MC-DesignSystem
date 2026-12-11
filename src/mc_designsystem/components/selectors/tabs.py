from collections.abc import Hashable, Sequence

from PyQt6.QtCore import QRectF, Qt, pyqtSignal
from PyQt6.QtGui import QFontMetricsF, QPainter

from maria_cacau.design_system.v6.components.types import DSOption
from maria_cacau.design_system.v6.tokens import LAYOUT, TYPOGRAPHY

from .base import _DEFAULT_ANIMATION_MS, DSSelectorBase
from .style import DSTabsStyle

_TAB_HEIGHT     = 28
_PADDING        = 3
_GAP            = 2
_BORDER         = 1
_PADDING_H      = LAYOUT.space12
_TRACK_RADIUS   = LAYOUT.radius8
_TAB_RADIUS     = LAYOUT.radius6
_SHADOW_OFFSET  = 1


class DSTabs(DSSelectorBase):

    current_changed = pyqtSignal(object)

    def __init__(
        self,
        options: Sequence[DSOption],
        current: Hashable | None = None,
        animated: bool = True,
        animation_ms: int = _DEFAULT_ANIMATION_MS,
        style: DSTabsStyle | None = None,
        parent=None,
    ) -> None:
        self._style = style or DSTabsStyle()
        self._font = TYPOGRAPHY.caption_medium.to_qfont()
        self._font_active = TYPOGRAPHY.caption_strong.to_qfont()
        super().__init__(options, current, animated, animation_ms, parent)

    @property
    def style(self) -> DSTabsStyle:
        return self._style

    def set_style(self, style: DSTabsStyle) -> None:
        self._style = style
        self.update()

    @property
    def current_key(self) -> Hashable | None:
        if self._current_index == -1:
            return None
        return self._options[self._current_index].key

    def set_current(self, key: Hashable) -> None:
        """Ignora opções desabilitadas; levanta ValueError para chave desconhecida."""
        index = self._index_of(key)
        if index == self._current_index or not self._options[index].enabled:
            return
        self._select(index)

    # ── Hooks ────────────────────────────────────────────────────────────────

    def _control_height(self) -> int:
        return _TAB_HEIGHT + 2 * (_PADDING + _BORDER)

    def _minimum_width(self) -> int:
        metrics = QFontMetricsF(self._font_active)
        widest = max(metrics.horizontalAdvance(option.text) for option in self._options)
        tab = widest + 2 * _PADDING_H
        count = len(self._options)
        inset = 2 * (_PADDING + _BORDER)
        return int(count * tab + (count - 1) * _GAP + inset + 0.999)

    def _content_rect(self) -> QRectF:
        inset = _PADDING + _BORDER
        return QRectF(self.rect()).adjusted(inset, inset, -inset, -inset)

    def _gap(self) -> float:
        return _GAP

    def _activate(self, index: int) -> None:
        if index != self._current_index and self._options[index].enabled:
            self._select(index)

    def _paint_track(self, painter: QPainter, rect: QRectF) -> None:
        half = _BORDER / 2
        painter.setPen(self._style.track_border)
        painter.setBrush(self._style.track)
        painter.drawRoundedRect(rect.adjusted(half, half, -half, -half), _TRACK_RADIUS, _TRACK_RADIUS)

    def _paint_indicator(self, painter: QPainter, rect: QRectF) -> None:
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(self._style.indicator_shadow)
        painter.drawRoundedRect(rect.translated(0, _SHADOW_OFFSET), _TAB_RADIUS, _TAB_RADIUS)
        painter.setBrush(self._style.indicator)
        painter.drawRoundedRect(rect, _TAB_RADIUS, _TAB_RADIUS)

    def _paint_option(
        self,
        painter: QPainter,
        rect: QRectF,
        option: DSOption,
        selected: bool,
        hovered: bool,
    ) -> None:
        if not option.enabled:
            color = self._style.text_disabled
        elif selected:
            color = self._style.text_active
        elif hovered:
            color = self._style.text_hover
        else:
            color = self._style.text
        painter.setFont(self._font_active if selected else self._font)
        painter.setPen(color)
        painter.drawText(rect, Qt.AlignmentFlag.AlignCenter, option.text)

    # ── Interno ──────────────────────────────────────────────────────────────

    def _select(self, index: int) -> None:
        self._move_indicator(index)
        self.current_changed.emit(self.current_key)
