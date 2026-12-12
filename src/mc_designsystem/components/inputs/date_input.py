"""Campo de data com calendário do design system."""

from datetime import date as Date

from PyQt6.QtCore import QDate, QLocale, QSize, Qt, pyqtSignal
from PyQt6.QtGui import QColor, QTextCharFormat
from PyQt6.QtWidgets import QCalendarWidget, QDateEdit, QToolButton, QWidget

from mc_designsystem.helpers import DSIdentifierPart, ds_apply_part_name
from mc_designsystem.tokens import TYPOGRAPHY, DSIcon, DSIconSize, DSPalette, qss_color

from ..images.image import DSImage
from ._drop_icon import DROP_DOWN_W, paint_drop_icon
from .base import DSInputBase

_DISPLAY_FORMAT = "dd/MM/yyyy"
_BOLD = 700
_NAV_BUTTONS = (
    ("qt_calendar_prevmonth", DSIcon.CHEVRON_LEFT),
    ("qt_calendar_nextmonth", DSIcon.CHEVRON_RIGHT),
)


class _DSDateEdit(QDateEdit):
    def __init__(self, arrow_color: QColor, parent=None) -> None:
        super().__init__(parent)
        self.arrow_color = arrow_color

    def paintEvent(self, event) -> None:
        super().paintEvent(event)
        paint_drop_icon(self, DSIcon.CALENDAR, self.arrow_color)


class DSDateInput(DSInputBase):
    """Campo de data no formato `dd/MM/yyyy`, com calendário em português ao clicar.

    Sem `date`, começa no dia de hoje. `minimum` e `maximum` limitam o intervalo selecionável.
    `date_changed` emite um `datetime.date`.
    """

    _IDENTIFIER_PARTS = (
        DSIdentifierPart.FIELD,
        DSIdentifierPart.LABEL,
        DSIdentifierPart.ERROR,
        DSIdentifierPart.CALENDAR,
    )

    date_changed = pyqtSignal(object)

    def __init__(
        self,
        label: str | None = None,
        date: Date | None = None,
        required: bool = False,
        minimum: Date | None = None,
        maximum: Date | None = None,
        palette: DSPalette | None = None,
        identifier: str | None = None,
        parent=None,
    ) -> None:
        super().__init__(label, required, palette, parent=parent)
        self._edit: _DSDateEdit = self._editor
        self._edit.setFont(TYPOGRAPHY.body.to_qfont())
        if minimum is not None:
            self._edit.setMinimumDate(_to_qdate(minimum))
        if maximum is not None:
            self._edit.setMaximumDate(_to_qdate(maximum))
        self._edit.setDate(_to_qdate(date) if date is not None else QDate.currentDate())
        self._style_calendar()
        self._edit.dateChanged.connect(
            lambda value: self.date_changed.emit(value.toPyDate())
        )
        self._init_identifier(identifier)

    def _create_editor(self) -> QWidget:
        editor = _DSDateEdit(self.palette.text)
        editor.setDisplayFormat(_DISPLAY_FORMAT)
        editor.setCalendarPopup(True)
        editor.setFrame(False)
        return editor

    def _editor_qss(self, palette: DSPalette) -> str:
        return (
            "QDateEdit::drop-down { subcontrol-origin: padding; subcontrol-position: center right; "
            f"width: {DROP_DOWN_W}px; border: none; background: transparent; }}"
            "QDateEdit::down-arrow { image: none; width: 0; height: 0; }"
        )

    # ── API pública ──────────────────────────────────────────────────────────

    @property
    def date(self) -> Date:
        """Data selecionada."""
        return self._edit.date().toPyDate()

    def set_date(self, date: Date) -> None:
        """Seleciona a data indicada."""
        self._edit.setDate(_to_qdate(date))

    def _apply_identifier(self, identifier: str | None) -> None:
        super()._apply_identifier(identifier)
        ds_apply_part_name(
            self._edit.calendarWidget(), identifier, DSIdentifierPart.CALENDAR
        )

    def _apply_palette(self) -> None:
        super()._apply_palette()
        self._edit.arrow_color = self.palette.text
        self._edit.update()
        self._style_calendar()

    # ── Internos ─────────────────────────────────────────────────────────────

    def _style_calendar(self) -> None:
        palette = self.palette
        calendar = self._edit.calendarWidget()
        calendar.setLocale(QLocale(QLocale.Language.Portuguese, QLocale.Country.Brazil))
        calendar.setFirstDayOfWeek(Qt.DayOfWeek.Sunday)
        calendar.setVerticalHeaderFormat(
            QCalendarWidget.VerticalHeaderFormat.NoVerticalHeader
        )
        calendar.setGridVisible(False)
        calendar.setFont(TYPOGRAPHY.body.to_qfont())
        calendar.setStyleSheet(_calendar_qss(palette))
        for name, glyph in _NAV_BUTTONS:
            button = calendar.findChild(QToolButton, name)
            button.setIcon(DSImage.from_icon(glyph, DSIconSize.MD, palette.text).icon)
            button.setIconSize(QSize(DSIconSize.MD, DSIconSize.MD))

        weekday = QTextCharFormat()
        weekday.setForeground(palette.text)
        for day in (Qt.DayOfWeek.Saturday, Qt.DayOfWeek.Sunday):
            calendar.setWeekdayTextFormat(day, weekday)
        header = QTextCharFormat()
        header.setForeground(palette.text_muted)
        header.setBackground(palette.surface_subtle)
        calendar.setHeaderTextFormat(header)

        today = QTextCharFormat()
        today.setFontWeight(_BOLD)
        today.setForeground(palette.text)
        today.setBackground(palette.surface_subtle)
        calendar.setDateTextFormat(QDate.currentDate(), today)


def _to_qdate(value: Date) -> QDate:
    return QDate(value.year, value.month, value.day)


def _calendar_qss(palette: DSPalette) -> str:
    return (
        f"QCalendarWidget {{ background: {qss_color(palette.surface)}; }}"
        f"QCalendarWidget QWidget#qt_calendar_navigationbar {{ background: {qss_color(palette.surface_subtle)}; }}"
        f"QCalendarWidget QToolButton {{ color: {qss_color(palette.text)}; background: transparent; "
        "border: none; padding: 2px 6px; border-radius: 4px; }"
        f"QCalendarWidget QToolButton:hover {{ background: {qss_color(palette.surface)}; }}"
        "QCalendarWidget QToolButton::menu-indicator { image: none; width: 0; }"
        f"QCalendarWidget QSpinBox {{ color: {qss_color(palette.text)}; background: {qss_color(palette.surface)}; "
        f"border: 1px solid {qss_color(palette.border)}; }}"
        f"QCalendarWidget QMenu {{ background: {qss_color(palette.surface)}; color: {qss_color(palette.text)}; }}"
        f"QCalendarWidget QAbstractItemView:enabled {{ background: {qss_color(palette.surface)}; "
        f"color: {qss_color(palette.text)}; outline: 0; "
        f"selection-background-color: {qss_color(palette.fill)}; "
        f"selection-color: {qss_color(palette.on_fill)}; }}"
        f"QCalendarWidget QAbstractItemView:disabled {{ color: {qss_color(palette.text_subtle)}; }}"
    )
