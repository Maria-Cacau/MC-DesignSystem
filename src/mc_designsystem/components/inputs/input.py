from PyQt6.QtCore import QEvent, QRectF, QRegularExpression, Qt, pyqtSignal
from PyQt6.QtGui import (QFont, QPainter, QPaintEvent, QPalette, QPen,
                         QRegularExpressionValidator)
from PyQt6.QtWidgets import (QHBoxLayout, QLabel, QLineEdit, QSizePolicy,
                             QVBoxLayout, QWidget)

from maria_cacau.design_system.v6.tokens import (LAYOUT, TYPOGRAPHY,
                                                 DSStatusType, with_alpha)

from .style import DSInputStyle
from .types import DSInputType

_FIELD_HEIGHT   = 30
_FIELD_MIN_W    = 138
_BORDER         = 1
_PADDING_H      = 9
_RING           = 2
_STATUS_RING_ALPHA = 0.15
_RADIUS         = LAYOUT.radius4
_SPACING        = 1
_MONO_SPACING   = 0.5

_VALIDATORS = {
    DSInputType.INTEGER: r"^\d*$",
    DSInputType.DECIMAL: r"^\d*(,\d{0,2})?$",
}


def _css(color) -> str:
    return color.name(color.NameFormat.HexArgb)


class _DSInputFrame(QWidget):

    def __init__(self, style: DSInputStyle, parent=None) -> None:
        super().__init__(parent)
        self._style = style
        self._status: DSStatusType | None = None
        self._focused = False

        self.edit = QLineEdit(self)
        self.edit.setFrame(False)
        self.edit.installEventFilter(self)

        margin = _RING + _BORDER + _PADDING_H
        layout = QHBoxLayout(self)
        layout.setContentsMargins(margin, _RING + _BORDER, margin, _RING + _BORDER)
        layout.addWidget(self.edit)

        self.setFixedHeight(_FIELD_HEIGHT + 2 * _RING)
        self.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        self.apply_style(style)

    def apply_style(self, style: DSInputStyle) -> None:
        self._style = style
        self.edit.setStyleSheet(
            "QLineEdit { background: transparent; border: none; padding: 0; "
            f"color: {_css(style.text)}; }}"
            f"QLineEdit:disabled {{ color: {_css(style.text_disabled)}; }}"
        )
        palette = self.edit.palette()
        palette.setColor(QPalette.ColorRole.PlaceholderText, style.placeholder)
        self.edit.setPalette(palette)
        self.update()

    def set_status(self, status: DSStatusType | None) -> None:
        self._status = status
        self.update()

    def eventFilter(self, watched, event) -> bool:
        if watched is self.edit and event.type() in (QEvent.Type.FocusIn, QEvent.Type.FocusOut):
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


class DSInput(QWidget):

    text_changed = pyqtSignal(str)
    submitted    = pyqtSignal(str)

    def __init__(
        self,
        label: str | None = None,
        placeholder: str = "",
        text: str = "",
        required: bool = False,
        input_type: DSInputType = DSInputType.TEXT,
        mono: bool = False,
        alignment: Qt.AlignmentFlag = Qt.AlignmentFlag.AlignLeft,
        style: DSInputStyle | None = None,
        parent=None,
    ) -> None:
        super().__init__(parent)
        self._style = style or DSInputStyle()
        self._required = required
        self._status: DSStatusType | None = None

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

        self._frame = _DSInputFrame(self._style)
        self._edit = self._frame.edit
        self._edit.setFont(self._field_font(mono))
        self._edit.setAlignment(alignment)
        self._edit.setPlaceholderText(placeholder)
        self._edit.setText(text)
        self._apply_input_type(input_type)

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

        self._edit.textChanged.connect(self.text_changed)
        self._edit.returnPressed.connect(lambda: self.submitted.emit(self._edit.text()))
        self.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        self.setMinimumWidth(_FIELD_MIN_W + 2 * _RING)

        self.set_label(label)
        self._apply_label_colors()

    # ── API pública ──────────────────────────────────────────────────────────

    @property
    def text(self) -> str:
        return self._edit.text()

    def set_text(self, text: str) -> None:
        self._edit.setText(text)

    @property
    def style(self) -> DSInputStyle:
        return self._style

    def set_style(self, style: DSInputStyle) -> None:
        self._style = style
        self._frame.apply_style(style)
        self._apply_label_colors()
        self._apply_message_color()

    def set_label(self, label: str | None) -> None:
        self._label.setText(label or "")
        self._label_row.setVisible(bool(label))
        self._mark.setVisible(self._required)

    def set_placeholder(self, placeholder: str) -> None:
        self._edit.setPlaceholderText(placeholder)

    def set_required(self, required: bool) -> None:
        self._required = required
        self._mark.setVisible(required)

    def set_status(self, status: DSStatusType | None, message: str | None = None) -> None:
        self._status = status
        self._frame.set_status(status)
        self._message.setText(message or "")
        self._apply_message_color()
        self._message.setVisible(status is not None and bool(message))

    def set_enabled(self, enabled: bool) -> None:
        self.setEnabled(enabled)

    # ── Internos ─────────────────────────────────────────────────────────────

    @staticmethod
    def _field_font(mono: bool) -> QFont:
        if not mono:
            return TYPOGRAPHY.body.to_qfont()
        font = TYPOGRAPHY.mono.to_qfont()
        font.setLetterSpacing(QFont.SpacingType.AbsoluteSpacing, _MONO_SPACING)
        return font

    def _apply_input_type(self, input_type: DSInputType) -> None:
        pattern = _VALIDATORS.get(input_type)
        validator = QRegularExpressionValidator(QRegularExpression(pattern), self._edit) if pattern else None
        self._edit.setValidator(validator)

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
