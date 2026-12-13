"""Scenarios of DSPaletteRole (tokens/_palette.py):

- Palette has one field per role
- Role enum has nineteen roles matching field names
"""

from dataclasses import fields

from mc_designsystem.tokens import (
    DSPalette,
    DSPaletteRole,
)


class TestPaletteRole:
    def test_palette_has_one_field_per_role(self):
        # When / Then
        assert {f.name for f in fields(DSPalette())} == {r.value for r in DSPaletteRole}

    def test_role_enum_has_nineteen_roles_matching_field_names(self):
        # When / Then
        assert len(DSPaletteRole) == len(fields(DSPalette)) == 19
