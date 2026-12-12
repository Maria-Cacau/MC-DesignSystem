"""Scenarios of DSCellKind (components/tables/types.py):

- Cell kind label style
"""

import pytest

from mc_designsystem.components import (
    DSCellKind,
)
from mc_designsystem.tokens import DSLabelStyle


class TestCellKind:
    @pytest.mark.parametrize(
        ("kind", "style"),
        [
            (DSCellKind.TEXT, DSLabelStyle.body),
            (DSCellKind.MONO, DSLabelStyle.mono),
            (DSCellKind.NUMBER, DSLabelStyle.mono_strong),
            (DSCellKind.BADGE, DSLabelStyle.body),
        ],
        ids=lambda v: v.name,
    )
    def test_cell_kind_label_style(self, kind, style):
        # When / Then
        assert kind.label_style is style
