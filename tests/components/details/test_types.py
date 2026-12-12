"""Scenarios of DSDetailRow (components/details/types.py):

TestDSDetailRow
- Defaults leave the value empty and every flag off
- Row is immutable
- Rows with the same fields are equal
"""

from dataclasses import FrozenInstanceError

import pytest

from mc_designsystem.components import DSDetailRow
from mc_designsystem.tokens import DSStatusType


class TestDSDetailRow:
    def test_defaults_leave_the_value_empty_and_every_flag_off(self):
        # Given
        row = DSDetailRow("CEP")
        # When
        fields = (row.label, row.value, row.status, row.mono, row.muted)
        # Then
        assert fields == ("CEP", "", None, False, False)

    def test_row_is_immutable(self):
        # Given
        row = DSDetailRow("CEP", "01001-000")
        # When / Then
        with pytest.raises(FrozenInstanceError):
            row.value = "other"  # type: ignore[misc]

    def test_rows_with_the_same_fields_are_equal(self):
        # Given
        first = DSDetailRow("CEP", "01001-000", DSStatusType.SUCCESS, mono=True)
        second = DSDetailRow("CEP", "01001-000", DSStatusType.SUCCESS, mono=True)
        # When / Then
        assert first == second
        assert first != DSDetailRow("CEP", "01001-000", DSStatusType.ERROR, mono=True)
