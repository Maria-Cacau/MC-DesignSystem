"""Scenarios of the component docstrings, the source of the documentation site:

- Every component says when to use it, when to avoid it and its accessibility
- Every component has a python example that compiles
"""

import inspect
import re

import pytest

from tests.stories.registry import MODULES

SECTIONS = ("Quando usar", "Quando evitar", "Acessibilidade")
COMPONENTS = [module.COMPONENT for module in MODULES]


def _items(component: type, section: str) -> list[str]:
    """Bullets under `section` in the docstring of `component`."""
    found = re.search(
        rf"^{section}:\n((?:    .*\n?)+)", inspect.getdoc(component), re.MULTILINE
    )
    return re.findall(r"^    - (\S.*)", found[1], re.MULTILINE) if found else []


@pytest.mark.parametrize("component", COMPONENTS, ids=lambda c: c.__name__)
class TestComponentDocs:
    @pytest.mark.parametrize("section", SECTIONS)
    def test_every_component_says_how_to_use_it(self, component, section):
        # When / Then
        assert _items(component, section), f"{component.__name__}: missing '{section}:'"

    def test_every_component_has_an_example_that_compiles(self, component):
        # Given
        example = re.search(
            r"```python\n(.*?)```", inspect.getdoc(component), re.DOTALL
        )
        # When / Then
        assert example, f"{component.__name__}: missing a python example"
        compile(example[1], component.__name__, "exec")
