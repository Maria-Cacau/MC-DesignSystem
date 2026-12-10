from PyQt6.QtCore import QEasingCurve, QRectF, QSize, Qt, QVariantAnimation
from PyQt6.QtGui import QColor, QPainter
from PyQt6.QtWidgets import QFrame, QHBoxLayout, QLabel, QSizePolicy, QWidget

from maria_cacau.design_system.v6.tokens import (COLORS, LAYOUT, TYPOGRAPHY,
                                                 DSStatusType, with_alpha)

_HEIGHT        = 28
_DOT_DIAMETER  = 6
_PADDING_H     = LAYOUT.space14
_GAP           = LAYOUT.space8
_RADIUS        = LAYOUT.radius8
_BLINK_MIN_ALPHA = 0.3
_BLINK_CYCLE_MS  = 1000
_OBJECT_NAME   = "DSStatusBar"
_TEXT_NAME     = "DSStatusBarText"
_TRAILING_NAME = "DSStatusBarTrailing"


class _BlinkingDot(QWidget):

    def __init__(self, diameter: int, parent=None) -> None:
        super().__init__(parent)
        self._diameter = diameter
        self._color = QColor()
        self._alpha = 1.0
        self._blinking = False
        self.setFixedWidth(diameter)
        self.setSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Ignored)

        self._animation = QVariantAnimation(self)
        self._animation.setStartValue(1.0)
        self._animation.setKeyValueAt(0.5, _BLINK_MIN_ALPHA)
        self._animation.setEndValue(1.0)
        self._animation.setDuration(_BLINK_CYCLE_MS)
        self._animation.setEasingCurve(QEasingCurve.Type.InOutSine)
        self._animation.setLoopCount(-1)
        self._animation.valueChanged.connect(self._on_alpha_changed)

    def set_color(self, color: QColor) -> None:
        self._color = color
        self.update()

    def set_blinking(self, blinking: bool) -> None:
        self._blinking = blinking
        if blinking and self.isVisible():
            self._animation.start()
        elif not blinking:
            self._stop()

    def sizeHint(self) -> QSize:
        return QSize(self._diameter, self._diameter)

    def showEvent(self, event) -> None:
        super().showEvent(event)
        if self._blinking and self._animation.state() != QVariantAnimation.State.Running:
            self._animation.start()

    def hideEvent(self, event) -> None:
        super().hideEvent(event)
        self._animation.stop()
        self._alpha = 1.0

    def paintEvent(self, event) -> None:
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(with_alpha(self._color, self._alpha))
        top = (self.height() - self._diameter) / 2
        painter.drawEllipse(QRectF(0, top, self._diameter, self._diameter))

    def _on_alpha_changed(self, value) -> None:
        self._alpha = value
        self.update()

    def _stop(self) -> None:
        self._animation.stop()
        self._alpha = 1.0
        self.update()


class DSStatusBar(QFrame):

    def __init__(
        self,
        text: str = "",
        status: DSStatusType = DSStatusType.SUCCESS,
        trailing: str | None = None,
        dot: bool = True,
        blinking: bool = False,
        parent=None,
    ) -> None:
        super().__init__(parent)
        self.setObjectName(_OBJECT_NAME)
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        self.setFixedHeight(_HEIGHT)

        self._dot = _BlinkingDot(_DOT_DIAMETER)

        self._text_label = QLabel(text)
        self._text_label.setObjectName(_TEXT_NAME)
        self._text_label.setFont(TYPOGRAPHY.caption_muted.to_qfont())

        self._trailing_label = QLabel()
        self._trailing_label.setObjectName(_TRAILING_NAME)
        self._trailing_label.setFont(TYPOGRAPHY.mono_muted.to_qfont())

        layout = QHBoxLayout(self)
        layout.setContentsMargins(_PADDING_H, 0, _PADDING_H, 0)
        layout.setSpacing(_GAP)
        layout.addWidget(self._dot)
        layout.addWidget(self._text_label, 1)
        layout.addWidget(self._trailing_label)

        self._status = status
        self._dot_visible = dot
        self._blinking = blinking
        self._apply_style()
        self.set_status(status)
        self.set_trailing(trailing)
        self.set_dot_visible(dot)

    # ── API pública ──────────────────────────────────────────────────────────

    @property
    def text(self) -> str:
        return self._text_label.text()

    @property
    def status(self) -> DSStatusType:
        return self._status

    @property
    def trailing(self) -> str | None:
        return self._trailing_label.text() if not self._trailing_label.isHidden() else None

    @property
    def dot_visible(self) -> bool:
        return self._dot_visible

    @property
    def blinking(self) -> bool:
        return self._blinking

    def set_text(self, text: str) -> None:
        self._text_label.setText(text)

    def set_status(self, status: DSStatusType) -> None:
        self._status = status
        self._dot.set_color(status.color)

    def set_trailing(self, text: str | None) -> None:
        self._trailing_label.setText(text or "")
        self._trailing_label.setVisible(text is not None)

    def set_dot_visible(self, visible: bool) -> None:
        self._dot_visible = visible
        self._dot.setVisible(visible)
        self._dot.set_blinking(self._blinking)

    def set_blinking(self, blinking: bool) -> None:
        self._blinking = blinking
        self._dot.set_blinking(blinking)

    # ── Interno ──────────────────────────────────────────────────────────────

    def _apply_style(self) -> None:
        text = COLORS.fg_subtle.name()
        self.setStyleSheet(
            f"#{_OBJECT_NAME} {{"
            f"  background-color: {COLORS.bg_surface.name()};"
            "  border: none;"
            f"  border-top: 1px solid {COLORS.border_subtle.name()};"
            "  border-top-left-radius: 0px;"
            "  border-top-right-radius: 0px;"
            f"  border-bottom-left-radius: {_RADIUS}px;"
            f"  border-bottom-right-radius: {_RADIUS}px;"
            "}"
            f"#{_TEXT_NAME}, #{_TRAILING_NAME} {{ color: {text}; background: transparent; border: none; }}"
        )
