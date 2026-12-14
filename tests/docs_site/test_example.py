"""Scenarios of docs_site/example.py:

- Imports come from the module that has each name
- Names the example creates are not imported
- The component is imported even when the example does not mention it
- Every component example finds all its package names
"""

import ast

import pytest

from docs_site.component_pages import COMPONENTS
from docs_site.docstring import parse
from docs_site.example import with_imports


class TestWithImports:
    def test_imports_come_from_the_module_that_has_each_name(self):
        # When
        code = with_imports("DSBadge('x', status=DSStatusType.INFO)", "DSBadge")
        # Then
        assert "from mc_designsystem.components import DSBadge\n" in code
        assert "from mc_designsystem.tokens import DSStatusType\n" in code

    def test_names_the_example_creates_are_not_imported(self):
        # When
        code = with_imports("QWidget = DSBadge('x')\nQWidget.show()", "DSBadge")
        # Then
        assert "PyQt6" not in code

    def test_the_component_is_imported_even_when_not_mentioned(self):
        # When / Then
        assert "import DSBadge" in with_imports("show()", "DSBadge")

    @pytest.mark.parametrize("name", COMPONENTS)
    def test_every_component_example_finds_all_its_package_names(self, name):
        # When
        tree = ast.parse(with_imports(parse(COMPONENTS[name].__doc__).example, name))
        # Then
        imported = {
            alias.name
            for node in ast.walk(tree)
            if isinstance(node, ast.ImportFrom)
            for alias in node.names
        }
        used = {
            node.id
            for node in ast.walk(tree)
            if isinstance(node, ast.Name) and node.id.startswith(("DS", "Q"))
        }
        assert used <= imported
