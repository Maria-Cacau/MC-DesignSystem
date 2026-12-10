from collections.abc import Hashable, Sequence
from dataclasses import replace

from PyQt6.QtCore import (QEasingCurve, QEvent, QPointF, QRectF, QSize, Qt,
                          QVariantAnimation, pyqtSignal)
from PyQt6.QtGui import (QFocusEvent, QKeyEvent, QMouseEvent, QPainter,
                         QPaintEvent)
from PyQt6.QtWidgets import QSizePolicy, QWidget

from .types import DSSelectorOption

_DEFAULT_ANIMATION_MS = 150


class DSSelectorBase(QWidget):

    current_changed = pyqtSignal(object)

    def __init__(
        self,
        options: Sequence[DSSelectorOption],
        current: Hashable | None = None,
        animated: bool = True,
        animation_ms: int = _DEFAULT_ANIMATION_MS,
        parent=None,
    ) -> None:
        super().__init__(parent)
        if animation_ms < 0:
            raise ValueError(f"animation_ms must be >= 0, got {animation_ms}")
        if not options:
            raise ValueError("DSSelectorBase requires at least one option")
        keys = [option.key for option in options]
        if len(set(keys)) != len(keys):
            raise ValueError(f"Duplicate option keys: {keys!r}")

        self._options = list(options)
        self._current_index = self._initial_index(current)
        self._hover_index = -1
        self._focus_index = self._current_index
        self._animated = animated
        self._indicator_rect = QRectF()

        self._animation = QVariantAnimation(self)
        self._animation.setDuration(animation_ms)
        self._animation.setEasingCurve(QEasingCurve.Type.OutCubic)
        self._animation.valueChanged.connect(self._on_indicator_value)

        self.setMouseTracking(True)
        self.setFocusPolicy(Qt.FocusPolicy.StrongFocus)
        self.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        self.setFixedHeight(self._control_height())
        self._indicator_rect = self._target_indicator_rect()

    # ── API pública ──────────────────────────────────────────────────────────

    @property
    def current_key(self) -> Hashable | None:
        if self._current_index == -1:
            return None
        return self._options[self._current_index].key

    @property
    def animated(self) -> bool:
        return self._animated

    def set_animated(self, animated: bool) -> None:
        self._animated = animated
        if not animated:
            self._animation.stop()
            self._indicator_rect = self._target_indicator_rect()
            self.update()

    @property
    def animation_ms(self) -> int:
        return self._animation.duration()

    def set_animation_ms(self, animation_ms: int) -> None:
        if animation_ms < 0:
            raise ValueError(f"animation_ms must be >= 0, got {animation_ms}")
        self._animation.setDuration(animation_ms)

    def set_current(self, key: Hashable) -> None:
        """Ignora opções desabilitadas; levanta ValueError para chave desconhecida."""
        index = self._index_of(key)
        if index == self._current_index or not self._options[index].enabled:
            return
        self._select(index)

    def set_option_enabled(self, key: Hashable, enabled: bool) -> None:
        index = self._index_of(key)
        self._options[index] = replace(self._options[index], enabled=enabled)
        if not enabled and index == self._hover_index:
            self._hover_index = -1
        self.updateGeometry()
        self.update()

    # ── Hooks para as subclasses ─────────────────────────────────────────────

    def _control_height(self) -> int:
        raise NotImplementedError

    def _minimum_width(self) -> int:
        raise NotImplementedError

    def _content_rect(self) -> QRectF:
        raise NotImplementedError

    def _gap(self) -> float:
        raise NotImplementedError

    def _is_selected(self, index: int) -> bool:
        return index == self._current_index

    def _arrows_select(self) -> bool:
        return True

    def _has_indicator(self) -> bool:
        return self._current_index != -1

    def _activate(self, index: int) -> None:
        if index != self._current_index and self._options[index].enabled:
            self._select(index)

    def _paint_track(self, painter: QPainter, rect: QRectF) -> None:
        raise NotImplementedError

    def _paint_indicator(self, painter: QPainter, rect: QRectF) -> None:
        raise NotImplementedError

    def _paint_option(
        self,
        painter: QPainter,
        rect: QRectF,
        option: DSSelectorOption,
        selected: bool,
        hovered: bool,
    ) -> None:
        raise NotImplementedError

    # ── Geometria ────────────────────────────────────────────────────────────

    def sizeHint(self) -> QSize:
        return QSize(self._minimum_width(), self._control_height())

    def minimumSizeHint(self) -> QSize:
        return self.sizeHint()

    def _option_rect(self, index: int) -> QRectF:
        content = self._content_rect()
        count = len(self._options)
        gap = self._gap()
        width = (content.width() - gap * (count - 1)) / count
        return QRectF(content.left() + index * (width + gap), content.top(), width, content.height())

    def _target_indicator_rect(self) -> QRectF:
        if self._current_index == -1:
            return QRectF()
        return self._option_rect(self._current_index)

    def _index_at(self, pos: QPointF) -> int:
        for index in range(len(self._options)):
            if self._option_rect(index).adjusted(-self._gap() / 2, 0, self._gap() / 2, 0).contains(pos):
                return index
        return -1

    # ── Eventos ──────────────────────────────────────────────────────────────

    def paintEvent(self, event: QPaintEvent) -> None:
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        painter.setRenderHint(QPainter.RenderHint.TextAntialiasing)
        self._paint_track(painter, QRectF(self.rect()))
        if self._has_indicator():
            self._paint_indicator(painter, self._indicator_rect)
        for index, option in enumerate(self._options):
            self._paint_option(
                painter,
                self._option_rect(index),
                option,
                selected=self._is_selected(index),
                hovered=index == self._hover_index or self._is_focus_hovered(index),
            )

    def resizeEvent(self, event) -> None:
        super().resizeEvent(event)
        self._animation.stop()
        self._indicator_rect = self._target_indicator_rect()

    def mouseMoveEvent(self, event: QMouseEvent) -> None:
        index = self._index_at(event.position())
        if index != -1 and not self._options[index].enabled:
            index = -1
        self.setCursor(Qt.CursorShape.PointingHandCursor if index != -1 else Qt.CursorShape.ArrowCursor)
        if index != self._hover_index:
            self._hover_index = index
            self.update()

    def leaveEvent(self, event: QEvent) -> None:
        self._hover_index = -1
        self.unsetCursor()
        self.update()

    def mouseReleaseEvent(self, event: QMouseEvent) -> None:
        if event.button() != Qt.MouseButton.LeftButton:
            return
        index = self._index_at(event.position())
        if index != -1:
            self._activate(index)

    def keyPressEvent(self, event: QKeyEvent) -> None:
        key = event.key()
        if key in (Qt.Key.Key_Left, Qt.Key.Key_Right):
            self._move_focus(-1 if key == Qt.Key.Key_Left else 1)
            if self._arrows_select() and self._focus_index != -1 and not self._is_selected(self._focus_index):
                self._activate(self._focus_index)
        elif key in (Qt.Key.Key_Space, Qt.Key.Key_Return, Qt.Key.Key_Enter):
            if self._focus_index != -1:
                self._activate(self._focus_index)
        else:
            super().keyPressEvent(event)

    def focusInEvent(self, event: QFocusEvent) -> None:
        super().focusInEvent(event)
        if self._focus_index == -1:
            self._focus_index = self._first_focusable()
        self.update()

    def focusOutEvent(self, event: QFocusEvent) -> None:
        super().focusOutEvent(event)
        self.update()

    # ── Interno ──────────────────────────────────────────────────────────────

    def _initial_index(self, current: Hashable | None) -> int:
        if current is not None:
            return self._index_of(current)
        return next((i for i, option in enumerate(self._options) if option.enabled), 0)

    def _index_of(self, key: Hashable) -> int:
        for index, option in enumerate(self._options):
            if option.key == key:
                return index
        raise ValueError(f"Unknown option key: {key!r}")

    def _first_focusable(self) -> int:
        enabled = [i for i, option in enumerate(self._options) if option.enabled]
        selected = [i for i in enabled if self._is_selected(i)]
        return next(iter(selected or enabled), -1)

    def _move_focus(self, step: int) -> None:
        index = self._focus_index + step
        while 0 <= index < len(self._options):
            if self._options[index].enabled:
                self._focus_index = index
                self.update()
                return
            index += step

    def _is_focus_hovered(self, index: int) -> bool:
        return not self._arrows_select() and self.hasFocus() and index == self._focus_index

    def _select(self, index: int) -> None:
        start = self._indicator_rect
        slides = self._current_index != -1 and index != -1
        self._current_index = index
        if self._arrows_select():
            self._focus_index = index
        target = self._target_indicator_rect()
        self._animation.stop()
        if slides and self._animated and self._animation.duration() > 0 and self.isVisible():
            self._animation.setStartValue(start)
            self._animation.setEndValue(target)
            self._animation.start()
        else:
            self._indicator_rect = target
        self.update()
        self.current_changed.emit(self.current_key)

    def _on_indicator_value(self, value) -> None:
        self._indicator_rect = value
        self.update()
