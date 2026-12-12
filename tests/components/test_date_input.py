from datetime import date

import pytest
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QColor

from mc_designsystem.components import DSDateInput, DSInputBase, DSPalette
from mc_designsystem.tokens import DSStatusType


@pytest.fixture
def make(qtbot):
    def build(*args, **kwargs):
        field = DSDateInput(*args, **kwargs)
        qtbot.addWidget(field)
        return field

    return build


def test_default_is_today(make):
    field = make()
    assert field.date == date.today()
    assert isinstance(field, DSInputBase)


def test_set_date_round_trip_and_display_format(make):
    field = make()
    field.set_date(date(2026, 12, 24))
    assert field.date == date(2026, 12, 24)
    assert type(field.date) is date
    assert field._edit.text() == "24/12/2026"


def test_date_changed_emits_python_date(make):
    field = make()
    values = []
    field.date_changed.connect(values.append)
    field.set_date(date(2027, 1, 5))
    assert values == [date(2027, 1, 5)]
    assert type(values[0]) is date


def test_setting_the_same_date_does_not_emit(make, qtbot):
    field = make(date=date(2026, 3, 4))
    with qtbot.assertNotEmitted(field.date_changed):
        field.set_date(date(2026, 3, 4))


def test_value_is_clamped_to_minimum_and_maximum(make):
    field = make(
        date=date(2026, 12, 10),
        minimum=date(2026, 12, 1),
        maximum=date(2026, 12, 31),
    )
    field.set_date(date(2025, 1, 1))
    assert field.date == date(2026, 12, 1)
    field.set_date(date(2030, 1, 1))
    assert field.date == date(2026, 12, 31)


def test_explicit_date(make):
    assert make(date=date(2026, 3, 4)).date == date(2026, 3, 4)


def test_calendar_popup_starts_on_sunday(make):
    field = make()
    assert field._edit.calendarPopup()
    assert field._edit.calendarWidget().firstDayOfWeek() == Qt.DayOfWeek.Sunday


def test_label_required_status_and_enabled(make):
    field = make("Data", required=True)
    field.show()
    assert field._label_row.isVisible()
    assert field._mark.isVisible()
    field.set_status(DSStatusType.ERROR, "Erro")
    assert field._message.isVisible()
    assert field._message.text() == "Erro"
    field.set_status(None)
    assert not field._message.isVisible()
    field.set_enabled(False)
    assert not field.isEnabled()
    assert not field._edit.isEnabled()
    field.set_enabled(True)
    assert field.isEnabled()


def test_set_palette_updates_arrow_color(make):
    field = make()
    palette = DSPalette(text=QColor("#112233"))
    field.set_palette(palette)
    assert field.palette is palette
    assert field._edit.arrow_color == QColor("#112233")
