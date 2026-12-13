"""Scenarios of docs_site/api.py:

- Parameters show type, default and description
- A union type does not break the table
- The description comes from Args, from the base class or from the property
- Members leave out private names and Qt events
- Members include the ones of the package bases
- An override without docstring points to the documented base
- Signals say what they emit
- Support types include the ones their fields mention
- An enum lists its members and a dataclass its fields
"""

from docs_site import api
from mc_designsystem.components import (
    DSButton,
    DSButtonType,
    DSDialog,
    DSSegmented,
    DSTable,
    DSTableColumn,
    DSTextInput,
)


def _row(table: str, name: str) -> list[str]:
    line = next(x for x in table.split("\n") if x.startswith(f"| <code>{name}<"))
    return [cell.strip() for cell in line.strip("|").split("|")]


class TestParameters:
    def test_parameters_show_type_default_and_description(self):
        # When
        row = _row(api.parameters(DSButton), "type")
        # Then
        assert row[1] == "<code>DSButtonType</code>"
        assert row[2] == "<code>DSButtonType.PRIMARY</code>"
        assert row[3].startswith("Tipo visual")

    def test_a_union_type_does_not_break_the_table(self):
        # When
        row = _row(api.parameters(DSButton), "height")
        # Then
        assert len(row) == 4
        assert row[1] == "<code>int &#124; None</code>"

    def test_the_description_comes_from_args_the_base_class_or_the_property(self):
        # When
        table = api.parameters(DSButton)
        # Then
        assert _row(table, "height")[3].startswith("Altura em pixels")
        assert _row(table, "width_mode")[3].startswith("Regra de largura")
        inherited = _row(api.parameters(DSTextInput), "required")
        assert inherited[3].startswith("Mostra o asterisco")


class TestMembers:
    def test_members_leave_out_private_names_and_qt_events(self):
        # When
        members = api.members(DSButton)
        # Then
        names = members.methods | members.properties
        assert {"set_height", "width_mode"} <= set(names)
        assert not any(name.startswith("_") for name in names)
        assert not {"paintEvent", "enterEvent", "sizeHint"} & set(names)

    def test_members_include_the_ones_of_the_package_bases(self):
        # When
        methods = api.members(DSSegmented).methods
        # Then
        assert methods["set_selected"].endswith("DSSelectable.set_selected")
        assert "set_palette" in methods

    def test_an_override_without_docstring_points_to_the_documented_base(self):
        # When / Then
        assert (
            api.members(DSSegmented)
            .methods["set_multiple"]
            .endswith("DSSelectable.set_multiple")
        )
        assert api.members(DSDialog).methods["exec"].endswith("DSDialog.exec")

    def test_signals_say_what_they_emit(self):
        # When
        table = api.signals(DSTextInput)
        # Then
        assert "| <code>text_changed</code> | <code>str</code> |" in table
        assert api.signals(DSButton) == ""


class TestSupportTypes:
    def test_support_types_include_the_ones_their_fields_mention(self):
        # When
        names = [kind.__name__ for kind in api.support_types(DSTable)]
        # Then
        assert names.index("DSTableColumn") < names.index("DSCellKind")
        assert {"DSTableRow", "DSTableBadge"} <= set(names)
        assert "DSPalette" not in names

    def test_an_enum_lists_its_members_and_a_dataclass_its_fields(self):
        # When / Then
        assert "<code>PRIMARY</code>" in api.support_type(DSButtonType)
        assert "| <code>title</code> | <code>str</code> |" in api.support_type(
            DSTableColumn
        )
