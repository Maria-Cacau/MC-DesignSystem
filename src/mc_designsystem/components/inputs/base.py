from PyQt6.QtCore import QEvent, QRectF, Qt
from PyQt6.QtGui import QPainter, QPaintEvent, QPalette, QPen
from PyQt6.QtWidgets import (QHBoxLayout, QLabel, QLineEdit, QSizePolicy,
                             QVBoxLayout, QWidget)

from maria_cacau.design_system.v6.helpers import DSInputMask
from maria_cacau.design_system.v6.tokens import (LAYOUT, TYPOGRAPHY,
                                                 DSStatusType, qss_color,
                                                 with_alpha)

from .style import DSInputStyle

_FIELD_HEIGHT   = 30
_FIELD_MIN_W    = 138
_BORDER         = 1
_PADDING_H      = 9
_RING           = 2
_STATUS_RING_ALPHA = 0.15
_RADIUS         = LAYOUT.radius4
_SPACING        = 1


class _DSInputFrame(QWidget):

    def __init__(
        self, editor: QWidget, style: DSInputStyle, extra_qss: str = "", placeholder: bool = False, parent=None
    ) -> None:
        super().__init__(parent)
        self._style = style
        self._placeholder = placeholder
        self._status: DSStatusType | None = None
        self._focused = False

        self.edit = editor
        self.edit.setParent(self)
        self.edit.installEventFilter(self)
        for line_edit in self.edit.findChildren(QLineEdit):
            line_edit.installEventFilter(self)

        margin = _RING + _BORDER + _PADDING_H
        layout = QHBoxLayout(self)
        layout.setContentsMargins(margin, _RING + _BORDER, margin, _RING + _BORDER)
        layout.addWidget(self.edit)

        self.set_field_height(_FIELD_HEIGHT)
        self.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        self.apply_style(style, extra_qss)

    def set_field_height(self, height: int) -> None:
        self.setFixedHeight(height + 2 * _RING)

    def apply_style(self, style: DSInputStyle, extra_qss: str = "") -> None:
        self._style = style
        self.edit.setStyleSheet(
            "#DSInputEditor { background: transparent; border: none; padding: 0; "
            f"color: {qss_color(style.text)}; }}"
            f"#DSInputEditor:disabled {{ color: {qss_color(style.text_disabled)}; }}"
            f"{extra_qss}"
        )
        if self._placeholder:
            palette = self.edit.palette()
            palette.setColor(QPalette.ColorRole.PlaceholderText, style.placeholder)
            self.edit.setPalette(palette)
        self.update()

    def set_status(self, status: DSStatusType | None) -> None:
        self._status = status
        self.update()

    def eventFilter(self, watched, event) -> bool:
        if event.type() in (QEvent.Type.FocusIn, QEvent.Type.FocusOut):
            self._focused = event.type() == QEvent.Type.FocusIn
            self.update()
        return super().eventFilter(watched, event)

    def changeEvent(self, event) -> None:
        if event.type() == QEvent.Type.EnabledChange:
            self.update()
        super().changeEvent(event)

    def paintEvent(self, event: QPaintEvent) -> None:
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        enabled = self.isEnabled()
        focused = self._focused and enabled

        if self._status is not None:
            border = self._status.color
            ring = with_alpha(self._status.color, _STATUS_RING_ALPHA)
        elif focused:
            border, ring = self._style.border_focus, self._style.focus_ring
        else:
            border, ring = self._style.border, self._style.focus_ring

        field = QRectF(self.rect()).adjusted(_RING, _RING, -_RING, -_RING)

        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(self._style.background if enabled else self._style.background_disabled)
        painter.drawRoundedRect(field, _RADIUS, _RADIUS)

        if focused:
            half = _RING / 2
            painter.setBrush(Qt.BrushStyle.NoBrush)
            painter.setPen(QPen(ring, _RING))
            painter.drawRoundedRect(field.adjusted(-half, -half, half, half), _RADIUS + half, _RADIUS + half)

        half = _BORDER / 2
        painter.setPen(QPen(border, _BORDER))
        painter.setBrush(Qt.BrushStyle.NoBrush)
        painter.drawRoundedRect(field.adjusted(half, half, -half, -half), _RADIUS - half, _RADIUS - half)


class DSInputBase(QWidget):

    def __init__(
        self,
        label: str | None = None,
        required: bool = False,
        style: DSInputStyle | None = None,
        parent=None,
    ) -> None:
        super().__init__(parent)
        self._style = style or DSInputStyle()
        self._required = required
        self._status: DSStatusType | None = None
        self._mask: DSInputMask | None = None

        self._label = QLabel()
        self._label.setFont(TYPOGRAPHY.label.to_qfont())
        self._mark = QLabel("*")
        self._mark.setFont(TYPOGRAPHY.label.to_qfont())
        self._label_row = QWidget()
        row = QHBoxLayout(self._label_row)
        row.setContentsMargins(_RING, 0, _RING, 0)
        row.setSpacing(1)
        row.addWidget(self._label)
        row.addWidget(self._mark)
        row.addStretch(1)

        self._editor = self._create_editor()
        self._editor.setObjectName("DSInputEditor")
        self.setFocusProxy(self._editor)
        self._frame = _DSInputFrame(
            self._editor, self._style, self._editor_qss(self._style), self._supports_placeholder()
        )

        self._message = QLabel()
        self._message.setFont(TYPOGRAPHY.caption_muted.to_qfont())
        self._message.setContentsMargins(_RING, 0, _RING, 0)
        self._message.hide()

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(_SPACING)
        layout.addWidget(self._label_row)
        layout.addWidget(self._frame)
        layout.addWidget(self._message)

        self.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        self.setMinimumWidth(_FIELD_MIN_W + 2 * _RING)

        self.set_label(label)
        self._apply_label_colors()

    # ── Ganchos ──────────────────────────────────────────────────────────────

    def _create_editor(self) -> QWidget:
        raise NotImplementedError

    def _supports_placeholder(self) -> bool:
        return False

    def _editor_qss(self, style: DSInputStyle) -> str:
        return ""

    def _supports_mask(self) -> bool:
        return False

    def _apply_mask(self, mask: DSInputMask | None) -> None:
        pass

    # ── API pública ──────────────────────────────────────────────────────────

    @property
    def style(self) -> DSInputStyle:
        return self._style

    def set_style(self, style: DSInputStyle) -> None:
        self._style = style
        self._frame.apply_style(style, self._editor_qss(style))
        self._apply_label_colors()
        self._apply_message_color()

    def set_label(self, label: str | None) -> None:
        self._label.setText(label or "")
        self._label_row.setVisible(bool(label))
        self._mark.setVisible(self._required)

    def set_required(self, required: bool) -> None:
        self._required = required
        self._mark.setVisible(required)

    def set_status(self, status: DSStatusType | None, message: str | None = None) -> None:
        self._status = status
        self._frame.set_status(status)
        self._message.setText(message or "")
        self._apply_message_color()
        self._message.setVisible(status is not None and bool(message))

    @property
    def field_top(self) -> int:
        top = _RING
        if not self._label_row.isHidden():
            top += self._label_row.sizeHint().height() + _SPACING
        return top

    @property
    def mask(self) -> DSInputMask | None:
        return self._mask

    def set_mask(self, mask: DSInputMask | None) -> None:
        if not self._supports_mask():
            return
        self._mask = mask
        self._apply_mask(mask)

    def set_enabled(self, enabled: bool) -> None:
        self.setEnabled(enabled)

    # ── Internos ─────────────────────────────────────────────────────────────

    def _apply_label_colors(self) -> None:
        for label, color in ((self._label, self._style.label), (self._mark, self._style.required_mark)):
            palette = label.palette()
            palette.setColor(QPalette.ColorRole.WindowText, color)
            label.setPalette(palette)

    def _apply_message_color(self) -> None:
        if self._status is None:
            return
        palette = self._message.palette()
        palette.setColor(QPalette.ColorRole.WindowText, self._status.color)
        self._message.setPalette(palette)
