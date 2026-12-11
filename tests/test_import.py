import importlib
import pkgutil

import pytest

import mc_designsystem

MODULES = [
    m.name for m in pkgutil.walk_packages(mc_designsystem.__path__, "mc_designsystem.")
]


@pytest.mark.parametrize("name", MODULES)
def test_module_imports(name):
    importlib.import_module(name)


def test_public_api():
    from mc_designsystem.components import DSButton, DSImageAsset
    from mc_designsystem.tokens import COLORS, load_fonts

    assert DSButton and DSImageAsset and COLORS and load_fonts
