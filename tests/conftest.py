import os

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

import pytest

from mc_designsystem.components import DSOption
from mc_designsystem.tokens import load_fonts


@pytest.fixture(scope="session", autouse=True)
def _fonts(qapp):
    load_fonts()


@pytest.fixture
def make_options():
    def build(*keys, disabled=()):
        return [
            DSOption(key, str(key).upper(), enabled=key not in disabled) for key in keys
        ]

    return build
