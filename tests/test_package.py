"""Scenarios of the package as a whole:

- Every module of the package imports
- The public API exposes the main component and tokens
- Removed component names stay gone
- A button with an icon renders
- Each main component instantiates and paints
"""

import importlib
import pkgutil

import pytest
from PyQt6.QtCore import QSize

import mc_designsystem
from mc_designsystem import components
from mc_designsystem.components import (
    DSAvatar,
    DSBadge,
    DSButton,
    DSContainer,
    DSImage,
)
from mc_designsystem.components.status_bar import DSStatusBar
from mc_designsystem.tokens import DSIcon

MODULES = [
    m.name for m in pkgutil.walk_packages(mc_designsystem.__path__, "mc_designsystem.")
]


class TestPackageImports:
    @pytest.mark.parametrize("name", MODULES)
    def test_module_imports(self, name):
        # When / Then
        importlib.import_module(name)


class TestPublicApi:
    def test_public_api(self):
        # When
        from mc_designsystem.components import DSButton
        from mc_designsystem.tokens import COLORS, load_fonts

        # Then
        assert DSButton and COLORS and load_fonts

    @pytest.mark.parametrize("name", ["DSHeightMode", "DSTableHeight"])
    def test_old_names_are_gone(self, name):
        # When / Then
        assert not hasattr(components, name)


class TestComponentsRender:
    def test_button_with_icon_renders(self, qapp):
        # Given
        button = DSButton("Save", image=DSImage.from_icon(DSIcon.CHEVRON_RIGHT))
        # When
        button.resize(button.sizeHint())
        # Then
        assert not button.grab().isNull()

    @pytest.mark.parametrize(
        "build",
        [
            lambda: DSButton("Ok"),
            lambda: DSBadge("New"),
            lambda: DSAvatar(name="Maria Cacau"),
            lambda: DSContainer(),  # noqa: PLW0108  # o id do teste vem do lambda
            lambda: DSStatusBar(),  # noqa: PLW0108  # o id do teste vem do lambda
        ],
    )
    def test_component_instantiates_and_paints(self, qapp, build):
        # Given
        widget = build()
        # When
        widget.resize(
            widget.sizeHint()
            .expandedTo(widget.minimumSizeHint())
            .expandedTo(QSize(40, 20))
        )
        # Then
        assert not widget.grab().isNull()
