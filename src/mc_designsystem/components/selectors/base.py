"""Base dos seletores de opção lado a lado, com indicador animado."""

from collections.abc import Hashable, Sequence
from dataclasses import replace
from typing import override

from PyQt6.QtCore import (
    QEasingCurve,
    QEvent,
    QPointF,
    QRect,
    QRectF,
    QSize,
    Qt,
    QVariantAnimation,
)
from PyQt6.QtGui import QFocusEvent, QKeyEvent, QMouseEvent, QPainter, QPaintEvent
from PyQt6.QtWidgets import QSizePolicy, QWidget

from mc_designsystem.components.types import DSOption
from mc_designsystem.helpers import (
    DSIdentifiable,
    DSIdentifierPart,
    ds_apply_part_name,
    ds_unique_segments,
)

_DEFAULT_ANIMATION_MS = 150


class _DSOptionAnchor(QWidget):
    def __init__(self, parent: QWidget) -> None:
        super().__init__(parent)
        self.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents)
        self.setFocusPolicy(Qt.FocusPolicy.NoFocus)


class DSSelectorBase(DSIdentifiable, QWidget):
    """Base dos seletores que dispõem as `options` lado a lado e movem um indicador até a escolhida.

    Cuida de geometria, hover, foco e teclado (setas, Espaço e Enter); as subclasses definem o
    desenho e o que ativar. `current` é a chave inicial; sem ela vale a primeira opção habilitada.
    `animated` e `animation_ms` controlam o deslize do indicador. Sem opções, com chaves repetidas
    ou com `animation_ms` negativo, levanta `ValueError`.

    As opções são pintadas, não widgets. Com `identifier`, cada uma ganha um widget transparente por
    cima (`<id>.option.<chave>`, com o texto da opção como `accessibleName`), que não recebe o mouse
    nem pinta: é o que testes e ferramentas de acessibilidade encontram. `option_index` e
    `option_rect` localizam a opção para o clique.
    """

    _IDENTIFIER_PARTS = (DSIdentifierPart.OPTION,)

    def __init__(
        self,
        options: Sequence[DSOption],
        current: Hashable | None = None,
        animated: bool = True,
        animation_ms: int = _DEFAULT_ANIMATION_MS,
        parent=None,
        *,
        identifier: str | None = None,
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

        self._anchors: list[_DSOptionAnchor] = []
        self._animation = QVariantAnimation(self)
        self._animation.setDuration(animation_ms)
        self._animation.setEasingCurve(QEasingCurve.Type.OutCubic)
        self._animation.valueChanged.connect(self._on_indicator_value)

        self.setMouseTracking(True)
        self.setFocusPolicy(Qt.FocusPolicy.StrongFocus)
        self.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        self.setFixedHeight(self._control_height())
        self._indicator_rect = self._target_indicator_rect()
        self._init_identifier(identifier)

    # ── API pública ──────────────────────────────────────────────────────────

    @property
    def animated(self) -> bool:
        """Se o indicador desliza até a nova opção em vez de pular."""
        return self._animated

    def set_animated(self, animated: bool) -> None:
        """Liga ou desliga a animação; desligar interrompe a que estiver em curso."""
        self._animated = animated
        if not animated:
            self._animation.stop()
            self._indicator_rect = self._target_indicator_rect()
            self.update()

    @property
    def animation_ms(self) -> int:
        """Duração da animação do indicador, em milissegundos."""
        return self._animation.duration()

    def set_animation_ms(self, animation_ms: int) -> None:
        """Define a duração da animação; valor negativo levanta `ValueError`."""
        if animation_ms < 0:
            raise ValueError(f"animation_ms must be >= 0, got {animation_ms}")
        self._animation.setDuration(animation_ms)

    def set_option_enabled(self, key: Hashable, enabled: bool) -> None:
        """Habilita ou desabilita uma opção; chave desconhecida levanta `ValueError`."""
        index = self._index_of(key)
        self._options[index] = replace(self._options[index], enabled=enabled)
        if not enabled and index == self._hover_index:
            self._hover_index = -1
        self._sync_anchors()
        self.updateGeometry()
        self.update()

    def option_index(self, key: Hashable) -> int:
        """Posição da opção de `key`, da esquerda para a direita; chave desconhecida levanta `ValueError`."""
        return self._index_of(key)

    def option_rect(self, key: Hashable) -> QRect:
        """Retângulo da opção de `key` nas coordenadas do widget, para clicar nela em testes.

        Chave desconhecida levanta `ValueError`.
        """
        return self._option_rect(self._index_of(key)).toRect()

    def _apply_identifier(self, identifier: str | None) -> None:
        super()._apply_identifier(identifier)
        self._sync_anchors()

    def _sync_anchors(self) -> None:
        identifier = self._identifier
        wanted = len(self._options) if identifier is not None else 0
        while len(self._anchors) > wanted:
            anchor = self._anchors.pop()
            anchor.setParent(None)
            anchor.deleteLater()
        if identifier is None:
            return
        ds_unique_segments([option.key for option in self._options])
        while len(self._anchors) < wanted:
            self._anchors.append(_DSOptionAnchor(self))
        for index, (anchor, option) in enumerate(zip(self._anchors, self._options)):
            ds_apply_part_name(anchor, identifier, DSIdentifierPart.OPTION, option.key)
            anchor.setAccessibleName(option.text)
            anchor.setEnabled(option.enabled)
            anchor.setGeometry(self._option_rect(index).toRect())
            anchor.show()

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
        raise NotImplementedError

    def _paint_track(self, painter: QPainter, rect: QRectF) -> None:
        raise NotImplementedError

    def _paint_indicator(self, painter: QPainter, rect: QRectF) -> None:
        raise NotImplementedError

    def _paint_option(
        self,
        painter: QPainter,
        rect: QRectF,
        option: DSOption,
        selected: bool,
        hovered: bool,
    ) -> None:
        raise NotImplementedError

    # ── Geometria ────────────────────────────────────────────────────────────

    @override
    def sizeHint(self) -> QSize:
        return QSize(self._minimum_width(), self._control_height())

    @override
    def minimumSizeHint(self) -> QSize:
        return self.sizeHint()

    def _option_rect(self, index: int) -> QRectF:
        content = self._content_rect()
        count = len(self._options)
        gap = self._gap()
        width = (content.width() - gap * (count - 1)) / count
        return QRectF(
            content.left() + index * (width + gap),
            content.top(),
            width,
            content.height(),
        )

    def _target_indicator_rect(self) -> QRectF:
        if self._current_index == -1:
            return QRectF()
        return self._option_rect(self._current_index)

    def _index_at(self, pos: QPointF) -> int:
        for index in range(len(self._options)):
            if (
                self._option_rect(index)
                .adjusted(-self._gap() / 2, 0, self._gap() / 2, 0)
                .contains(pos)
            ):
                return index
        return -1

    # ── Eventos ──────────────────────────────────────────────────────────────

    @override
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

    @override
    def resizeEvent(self, event) -> None:
        super().resizeEvent(event)
        self._animation.stop()
        self._indicator_rect = self._target_indicator_rect()
        self._sync_anchors()

    @override
    def mouseMoveEvent(self, event: QMouseEvent) -> None:
        index = self._index_at(event.position())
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

    @override
    def leaveEvent(self, event: QEvent) -> None:
        self._hover_index = -1
        self.unsetCursor()
        self.update()

    @override
    def mouseReleaseEvent(self, event: QMouseEvent) -> None:
        if event.button() != Qt.MouseButton.LeftButton:
            return
        index = self._index_at(event.position())
        if index != -1:
            self._activate(index)

    @override
    def keyPressEvent(self, event: QKeyEvent) -> None:
        key = event.key()
        if key in (Qt.Key.Key_Left, Qt.Key.Key_Right):
            self._move_focus(-1 if key == Qt.Key.Key_Left else 1)
            if (
                self._arrows_select()
                and self._focus_index != -1
                and not self._is_selected(self._focus_index)
            ):
                self._activate(self._focus_index)
        elif key in (Qt.Key.Key_Space, Qt.Key.Key_Return, Qt.Key.Key_Enter):
            if self._focus_index != -1:
                self._activate(self._focus_index)
        else:
            super().keyPressEvent(event)

    @override
    def focusInEvent(self, event: QFocusEvent) -> None:
        super().focusInEvent(event)
        if self._focus_index == -1:
            self._focus_index = self._first_focusable()
        self.update()

    @override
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
        return (
            not self._arrows_select() and self.hasFocus() and index == self._focus_index
        )

    def _move_indicator(self, index: int) -> None:
        start = self._indicator_rect
        slides = self._current_index != -1 and index != -1
        self._current_index = index
        if self._arrows_select():
            self._focus_index = index
        target = self._target_indicator_rect()
        self._animation.stop()
        if (
            slides
            and self._animated
            and self._animation.duration() > 0
            and self.isVisible()
        ):
            self._animation.setStartValue(start)
            self._animation.setEndValue(target)
            self._animation.start()
        else:
            self._indicator_rect = target
        self.update()

    def _on_indicator_value(self, value) -> None:
        self._indicator_rect = value
        self.update()
