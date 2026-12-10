from datetime import date as Date

from PyQt6.QtCore import QDate, QLocale, QPointF, Qt, pyqtSignal
from PyQt6.QtGui import QColor, QPainter, QPen, QTextCharFormat
from PyQt6.QtWidgets import QCalendarWidget, QDateEdit, QWidget

from maria_cacau.design_system.v6.tokens import (COLORS, TYPOGRAPHY, qss_color,
                                                 with_alpha)

from .base import DSFieldBase
from .style import DSInputStyle

_DISPLAY_FORMAT = "dd/MM/yyyy"
_DROP_DOWN_W    = 20
_ARROW_HALF_W   = 4
_ARROW_HALF_H   = 2.5
_ARROW_PEN      = 1.4
_ARROW_DISABLED_ALPHA = 0.6
_BOLD           = 700


class _DateEdit(QDateEdit):

    def __init__(self, arrow_color: QColor, parent=None) -> None:
        super().__init__(parent)
        self.arrow_color = arrow_color

    def paintEvent(self, event) -> None:
        super().paintEvent(event)
        x = self.width() - _DROP_DOWN_W / 2
        y = self.height() / 2
        color = self.arrow_color if self.isEnabled() else with_alpha(self.arrow_color, _ARROW_DISABLED_ALPHA)
        pen = QPen(color, _ARROW_PEN)
        pen.setCapStyle(Qt.PenCapStyle.RoundCap)
        pen.setJoinStyle(Qt.PenJoinStyle.RoundJoin)
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        painter.setPen(pen)
        painter.drawPolyline([
            QPointF(x - _ARROW_HALF_W, y - _ARROW_HALF_H),
            QPointF(x, y + _ARROW_HALF_H),
            QPointF(x + _ARROW_HALF_W, y - _ARROW_HALF_H),
        ])


class DSDateInput(DSFieldBase):

    date_changed = pyqtSignal(object)

    def __init__(
        self,
        label: str | None = None,
        date: Date | None = None,
        required: bool = False,
        minimum: Date | None = None,
        maximum: Date | None = None,
        style: DSInputStyle | None = None,
        parent=None,
    ) -> None:
        super().__init__(label, required, style, parent)
        self._edit: _DateEdit = self._editor
        self._edit.setFont(TYPOGRAPHY.body.to_qfont())
        if minimum is not None:
            self._edit.setMinimumDate(_to_qdate(minimum))
        if maximum is not None:
            self._edit.setMaximumDate(_to_qdate(maximum))
        self._edit.setDate(_to_qdate(date) if date is not None else QDate.currentDate())
        self._style_calendar()
        self._edit.dateChanged.connect(lambda value: self.date_changed.emit(value.toPyDate()))

    def _create_editor(self) -> QWidget:
        editor = _DateEdit(self._style.text)
        editor.setDisplayFormat(_DISPLAY_FORMAT)
        editor.setCalendarPopup(True)
        editor.setFrame(False)
        return editor

    def _editor_qss(self, style: DSInputStyle) -> str:
        return (
            "QDateEdit::drop-down { subcontrol-origin: padding; subcontrol-position: center right; "
            f"width: {_DROP_DOWN_W}px; border: none; background: transparent; }}"
            "QDateEdit::down-arrow { image: none; width: 0; height: 0; }"
        )

    # ── API pública ──────────────────────────────────────────────────────────

    @property
    def date(self) -> Date:
        return self._edit.date().toPyDate()

    def set_date(self, date: Date) -> None:
        self._edit.setDate(_to_qdate(date))

    def set_style(self, style: DSInputStyle) -> None:
        super().set_style(style)
        self._edit.arrow_color = style.text
        self._edit.update()

    # ── Internos ─────────────────────────────────────────────────────────────

    def _style_calendar(self) -> None:
        calendar = self._edit.calendarWidget()
        calendar.setLocale(QLocale(QLocale.Language.Portuguese, QLocale.Country.Brazil))
        calendar.setFirstDayOfWeek(Qt.DayOfWeek.Sunday)
        calendar.setVerticalHeaderFormat(QCalendarWidget.VerticalHeaderFormat.NoVerticalHeader)
        calendar.setGridVisible(False)
        calendar.setFont(TYPOGRAPHY.body.to_qfont())
        calendar.setStyleSheet(_calendar_qss())

        weekday = QTextCharFormat()
        weekday.setForeground(COLORS.fg_default)
        for day in (Qt.DayOfWeek.Saturday, Qt.DayOfWeek.Sunday):
            calendar.setWeekdayTextFormat(day, weekday)
        header = QTextCharFormat()
        header.setForeground(COLORS.fg_muted)
        header.setBackground(COLORS.bg_surface_subtle)
        calendar.setHeaderTextFormat(header)

        today = QTextCharFormat()
        today.setFontWeight(_BOLD)
        today.setForeground(COLORS.fg_default)
        today.setBackground(COLORS.bg_surface_subtle)
        calendar.setDateTextFormat(QDate.currentDate(), today)


def _to_qdate(value: Date) -> QDate:
    return QDate(value.year, value.month, value.day)


def _calendar_qss() -> str:
    return (
        f"QCalendarWidget {{ background: {qss_color(COLORS.bg_surface)}; }}"
        f"QCalendarWidget QWidget#qt_calendar_navigationbar {{ background: {qss_color(COLORS.bg_surface_subtle)}; }}"
        f"QCalendarWidget QToolButton {{ color: {qss_color(COLORS.fg_default)}; background: transparent; "
        "border: none; padding: 2px 6px; border-radius: 4px; }"
        f"QCalendarWidget QToolButton:hover {{ background: {qss_color(COLORS.bg_surface)}; }}"
        "QCalendarWidget QToolButton::menu-indicator { image: none; width: 0; }"
        f"QCalendarWidget QSpinBox {{ color: {qss_color(COLORS.fg_default)}; background: {qss_color(COLORS.bg_surface)}; "
        f"border: 1px solid {qss_color(COLORS.border_default)}; }}"
        f"QCalendarWidget QMenu {{ background: {qss_color(COLORS.bg_surface)}; color: {qss_color(COLORS.fg_default)}; }}"
        f"QCalendarWidget QAbstractItemView:enabled {{ background: {qss_color(COLORS.bg_surface)}; "
        f"color: {qss_color(COLORS.fg_default)}; outline: 0; "
        f"selection-background-color: {qss_color(COLORS.bg_brand)}; "
        f"selection-color: {qss_color(COLORS.fg_inverse)}; }}"
        f"QCalendarWidget QAbstractItemView:disabled {{ color: {qss_color(COLORS.fg_subtle)}; }}"
    )
