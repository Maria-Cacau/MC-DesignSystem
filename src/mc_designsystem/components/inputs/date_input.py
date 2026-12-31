"""Campo de data com calendário do design system."""

from collections.abc import Callable
from datetime import date as Date  # noqa: N812  # `date` é o nome do parâmetro e da propriedade
from typing import override

from PyQt6.QtCore import (
    QDate,
    QEvent,
    QLocale,
    QPointF,
    QRect,
    QSize,
    Qt,
    pyqtSignal,
)
from PyQt6.QtGui import QColor, QMouseEvent, QTextCharFormat
from PyQt6.QtWidgets import (
    QApplication,
    QCalendarWidget,
    QDateEdit,
    QTableView,
    QToolButton,
    QWidget,
)

from mc_designsystem.helpers import DSIdentifierPart, ds_apply_part_name
from mc_designsystem.tokens import TYPOGRAPHY, DSIcon, DSIconSize, DSPalette, qss_color

from ..images.image import DSImage
from ._drop_icon import DROP_DOWN_W, paint_drop_icon
from .base import DSInputBase

_DISPLAY_FORMAT = "dd/MM/yyyy"
_BOLD = 700
_CALENDAR_VIEW_NAME = "qt_calendar_calendarview"
_FIRST_WEEK_ROW = 1
_WEEK_ROWS = 6
_LAST_LEADING_DAY = 14
_NAV_BUTTONS = (
    ("qt_calendar_prevmonth", DSIcon.CHEVRON_LEFT),
    ("qt_calendar_nextmonth", DSIcon.CHEVRON_RIGHT),
)


class _DSDateEdit(QDateEdit):
    def __init__(
        self,
        arrow_color: QColor,
        prepare_calendar: Callable[[QCalendarWidget], None],
        parent=None,
    ) -> None:
        super().__init__(parent)
        self.arrow_color = arrow_color
        self.has_calendar = False
        self._prepare_calendar = prepare_calendar

    @override
    def calendarWidget(self) -> QCalendarWidget:
        # O Qt monta o calendário na primeira vez que alguém o pede.
        calendar = super().calendarWidget()
        if not self.has_calendar:
            self.has_calendar = True
            self._prepare_calendar(calendar)
        return calendar

    @override
    def mousePressEvent(self, event: QMouseEvent) -> None:
        # O clique abre o calendário por dentro do Qt, sem passar por `calendarWidget`.
        self.calendarWidget()
        super().mousePressEvent(event)

    def paintEvent(self, event) -> None:
        super().paintEvent(event)
        paint_drop_icon(self, DSIcon.CALENDAR, self.arrow_color)


class DSDateInput(DSInputBase):
    """Campo de data no formato `dd/MM/yyyy`, com calendário em português ao clicar.

    O calendário só é criado no primeiro clique no campo, em `open_calendar` ou em `calendar_view`.
    Sem `date`, começa no dia de hoje. `date_changed` emite um `datetime.date`.

    Quando usar:
        - Para uma data conhecida, digitada ou escolhida no calendário.
        - Com `minimum` e `maximum`, quando só parte das datas vale.

    Quando evitar:
        - Para um período: use dois campos, num `DSInputGroup`.

    Acessibilidade:
        - A data pode ser digitada, e as setas mudam a parte em que está o cursor.
        - Nenhuma escolha depende do calendário, que abre ao clicar.

    Args:
        minimum: Primeiro dia que pode ser escolhido; `None` não limita.
        maximum: Último dia que pode ser escolhido; `None` não limita.

    ```python
    delivery = DSDateInput("Entrega", minimum=datetime.date.today())
    delivery.date_changed.connect(load_deliveries)
    ```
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
        parent=None,
        *,
        identifier: str | None = None,
    ) -> None:
        super().__init__(label, required, palette, parent=parent)
        self._edit: _DSDateEdit = self._editor
        self._edit.setFont(TYPOGRAPHY.body.to_qfont())
        if minimum is not None:
            self._edit.setMinimumDate(_to_qdate(minimum))
        if maximum is not None:
            self._edit.setMaximumDate(_to_qdate(maximum))
        self._edit.setDate(_to_qdate(date) if date is not None else QDate.currentDate())
        self._edit.dateChanged.connect(
            lambda value: self.date_changed.emit(value.toPyDate())
        )
        self._init_identifier(identifier)

    def _create_editor(self) -> QWidget:
        editor = _DSDateEdit(self.palette.text, self._prepare_calendar)
        editor.setDisplayFormat(_DISPLAY_FORMAT)
        editor.setCalendarPopup(True)
        editor.setFrame(False)
        return editor

    def _editor_qss(self, palette: DSPalette) -> str:  # noqa: ARG002  # hook da base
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

    def open_calendar(self) -> None:
        """Abre o calendário, como o clique no ícone do campo; depois dele, `day_rect` localiza cada dia."""
        edit = self._edit
        position = QPointF(edit.width() - DROP_DOWN_W / 2, edit.height() / 2)
        for kind in (QEvent.Type.MouseButtonPress, QEvent.Type.MouseButtonRelease):
            QApplication.sendEvent(
                edit,
                QMouseEvent(
                    kind,
                    position,
                    edit.mapToGlobal(position),
                    Qt.MouseButton.LeftButton,
                    Qt.MouseButton.LeftButton,
                    Qt.KeyboardModifier.NoModifier,
                ),
            )

    def calendar_view(self) -> QTableView:
        """Grade de dias do calendário; clique nos dias por `calendar_view().viewport()` na posição de `day_rect`."""
        return self._edit.calendarWidget().findChild(QTableView, _CALENDAR_VIEW_NAME)

    def day_rect(self, date: Date) -> QRect:
        """Retângulo do dia de `date` na grade, nas coordenadas do viewport dela.

        Leva o calendário ao mês de `date` sem selecioná-lo, para o dia estar na grade. Os dias de
        meses vizinhos que a grade mostra não são considerados.
        """
        calendar = self._edit.calendarWidget()
        calendar.setCurrentPage(date.year, date.month)
        view = self.calendar_view()
        model = view.model()
        cells = [
            model.index(row, column)
            for row in range(_FIRST_WEEK_ROW, _FIRST_WEEK_ROW + _WEEK_ROWS)
            for column in range(model.columnCount())
            if model.index(row, column).data() == date.day
        ]
        cell = cells[0] if date.day <= _LAST_LEADING_DAY else cells[-1]
        return view.visualRect(cell)

    def _apply_identifier(self, identifier: str | None) -> None:
        super()._apply_identifier(identifier)
        if self._edit.has_calendar:
            self._name_calendar(self._edit.calendarWidget())

    def _apply_palette(self) -> None:
        super()._apply_palette()
        self._edit.arrow_color = self.palette.text
        self._edit.update()
        if self._edit.has_calendar:
            self._style_calendar(self._edit.calendarWidget())

    # ── Internos ─────────────────────────────────────────────────────────────

    def _prepare_calendar(self, calendar: QCalendarWidget) -> None:
        self._style_calendar(calendar)
        self._name_calendar(calendar)

    def _name_calendar(self, calendar: QCalendarWidget) -> None:
        ds_apply_part_name(calendar, self._identifier, DSIdentifierPart.CALENDAR)

    def _style_calendar(self, calendar: QCalendarWidget) -> None:
        palette = self.palette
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
