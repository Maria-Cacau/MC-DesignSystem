"""Scenarios of DSDateInput (components/inputs/date_input.py):

- Default is today
- Set date round trip and display format
- Date changed emits python date
- Setting the same date does not emit
- Value is clamped to minimum and maximum
- Explicit date
- Calendar popup starts on sunday
- Label required status and enabled
- Set palette updates arrow color
- Identifier names field label error and calendar
- Calendar window is a top level widget found by name
- Calendar does not exist before the first click
- Palette and identifier set before opening reach the calendar
- Palette set after opening reaches the calendar
- Open calendar shows the calendar window
- Day rect locates the day to click
- Day rect skips days of neighbour months
- Set identifier none clears the parts
"""

from dataclasses import replace
from datetime import date

import pytest
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QColor
from PyQt6.QtWidgets import QApplication, QCalendarWidget, QDateEdit, QLabel

from mc_designsystem.components import DSDateInput, DSInputBase, DSPalette
from mc_designsystem.tokens import DSStatusType, qss_color
from tests.mocks import SignalRecorderMock


@pytest.fixture
def make(qtbot):
    def build(*args, **kwargs):
        field = DSDateInput(*args, **kwargs)
        qtbot.addWidget(field)
        return field

    return build


class TestDateInput:
    def test_default_is_today(self, make):
        # When
        field = make()
        # Then
        assert field.date == date.today()
        assert isinstance(field, DSInputBase)

    def test_set_date_round_trip_and_display_format(self, make):
        # Given
        field = make()
        # When
        field.set_date(date(2026, 12, 24))
        # Then
        assert field.date == date(2026, 12, 24)
        assert type(field.date) is date
        assert field._edit.text() == "24/12/2026"

    def test_date_changed_emits_python_date(self, make):
        # Given
        field = make()
        values = SignalRecorderMock(field.date_changed)
        # When
        field.set_date(date(2027, 1, 5))
        # Then
        assert values == [date(2027, 1, 5)]
        assert type(values[0]) is date

    def test_setting_the_same_date_does_not_emit(self, make, qtbot):
        # Given
        field = make(date=date(2026, 3, 4))
        # When / Then
        with qtbot.assertNotEmitted(field.date_changed):
            field.set_date(date(2026, 3, 4))

    def test_value_is_clamped_to_minimum_and_maximum(self, make):
        # Given
        field = make(
            date=date(2026, 12, 10),
            minimum=date(2026, 12, 1),
            maximum=date(2026, 12, 31),
        )
        # When
        field.set_date(date(2025, 1, 1))
        # Then
        assert field.date == date(2026, 12, 1)
        # When
        field.set_date(date(2030, 1, 1))
        # Then
        assert field.date == date(2026, 12, 31)

    def test_explicit_date(self, make):
        # When / Then
        assert make(date=date(2026, 3, 4)).date == date(2026, 3, 4)

    def test_calendar_popup_starts_on_sunday(self, make):
        # When
        field = make()
        # Then
        assert field._edit.calendarPopup()
        assert field._edit.calendarWidget().firstDayOfWeek() == Qt.DayOfWeek.Sunday

    def test_label_required_status_and_enabled(self, make):
        # Given
        field = make("Data", required=True)
        field.show()
        # When / Then
        assert field._label_row.isVisible()
        assert field._mark.isVisible()
        # When
        field.set_status(DSStatusType.ERROR, "Erro")
        # Then
        assert field._message.isVisible()
        assert field._message.text() == "Erro"
        # When
        field.set_status(None)
        # Then
        assert not field._message.isVisible()
        # When
        field.set_enabled(False)
        # Then
        assert not field.isEnabled()
        assert not field._edit.isEnabled()
        # When
        field.set_enabled(True)
        # Then
        assert field.isEnabled()

    def test_set_palette_updates_arrow_color(self, make):
        # Given
        field = make()
        palette = DSPalette(text=QColor("#112233"))
        # When
        field.set_palette(palette)
        # Then
        assert field.palette is palette
        assert field._edit.arrow_color == QColor("#112233")


class TestDateInputIdentifier:
    def test_identifier_names_field_label_error_and_calendar(self, add):
        # When
        field = add(DSDateInput("Date", identifier="due"))
        field.calendar_view()
        # Then
        assert field.objectName() == "due"
        assert field.findChild(QDateEdit, "due.field") is not None
        assert field.findChild(QLabel, "due.label").text() == "Date"
        assert field.findChild(QLabel, "due.error") is not None
        assert field.findChild(QCalendarWidget, "due.calendar") is not None

    def test_calendar_window_is_a_top_level_widget_found_by_name(self, add):
        # Given
        field = add(DSDateInput("Date", identifier="due"))
        field.calendar_view()
        calendar = field.findChild(QCalendarWidget, "due.calendar")
        # When
        top_levels = QApplication.topLevelWidgets()
        # Then
        assert calendar.window() in top_levels
        assert calendar.window() is not field.window()

    def test_calendar_does_not_exist_before_the_first_click(self, add, qtbot):
        # Given
        field = add(DSDateInput("Date", identifier="due"))
        field.show()
        before = field.findChildren(QCalendarWidget)
        # When
        qtbot.mousePress(field._edit, Qt.MouseButton.LeftButton)
        # Then
        assert before == []
        assert field.findChild(QCalendarWidget, "due.calendar") is not None

    def test_palette_and_identifier_set_before_opening_reach_the_calendar(self, add):
        # Given
        field = add(DSDateInput("Date"))
        field.set_palette(replace(DSPalette(), surface=QColor("#112233")))
        field.set_identifier("due")
        # When
        field.calendar_view()
        # Then
        calendar = field.findChild(QCalendarWidget, "due.calendar")
        assert qss_color(QColor("#112233")) in calendar.styleSheet()

    def test_palette_set_after_opening_reaches_the_calendar(self, add):
        # Given
        field = add(DSDateInput("Date", identifier="due"))
        field.calendar_view()
        # When
        field.set_palette(replace(DSPalette(), surface=QColor("#112233")))
        # Then
        calendar = field.findChild(QCalendarWidget, "due.calendar")
        assert qss_color(QColor("#112233")) in calendar.styleSheet()

    def test_open_calendar_shows_the_calendar_window(self, add):
        # Given
        field = add(DSDateInput("Date", identifier="due"))
        field.show()
        # When
        field.open_calendar()
        # Then
        assert field.calendar_view().window().isVisible()

    def test_day_rect_locates_the_day_to_click(self, add, qtbot):
        # Given
        field = add(DSDateInput("Date", date(2026, 12, 12), identifier="due"))
        field.show()
        field.open_calendar()
        view = field.calendar_view()
        # When
        qtbot.mouseClick(
            view.viewport(),
            Qt.MouseButton.LeftButton,
            pos=field.day_rect(date(2026, 12, 20)).center(),
        )
        # Then
        assert field.date == date(2026, 12, 20)

    @pytest.mark.parametrize("day", [date(2026, 12, 1), date(2026, 12, 31)])
    def test_day_rect_skips_days_of_neighbour_months(self, add, qtbot, day):
        # Given
        field = add(DSDateInput("Date", date(2026, 12, 12), identifier="due"))
        field.show()
        field.open_calendar()
        # When
        rect = field.day_rect(day)
        qtbot.mouseClick(
            field.calendar_view().viewport(),
            Qt.MouseButton.LeftButton,
            pos=rect.center(),
        )
        # Then
        assert field.date == day

    def test_set_identifier_none_clears_the_parts(self, add):
        # Given
        field = add(DSDateInput("Date", identifier="due"))
        field.calendar_view()
        # When
        field.set_identifier(None)
        # Then
        assert field.findChild(QCalendarWidget, "due.calendar") is None
        assert field.findChild(QDateEdit, "due.field") is None
