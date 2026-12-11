import importlib
import pkgutil

import mc_designsystem


def test_import_every_module():
    for module in pkgutil.walk_packages(mc_designsystem.__path__, "mc_designsystem."):
        importlib.import_module(module.name)


def test_asset_resolves_bundled_icon():
    from pathlib import Path

    assert Path(mc_designsystem.asset("images/logo-icone.png")).is_file()
