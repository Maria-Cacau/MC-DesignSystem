"""Scenarios of DSContainer (components/containers/container.py):

- Container defaults
- Container without shadow has no effect
- Container border is toggled
- Container style background
- Container follows palette
- Container border takes the palette border color
- Identifier names the root
- Set identifier none clears the name
"""

from dataclasses import replace

import pytest
from PyQt6.QtWidgets import QWidget

from mc_designsystem.components import (
    DSContainer,
    DSContainerStyle,
)
from mc_designsystem.tokens import DSPalette, qss_color
from tests.support.values import BLUE


class TestContainer:
    def test_container_defaults(self, add):
        # When
        host = add(QWidget())
        container = DSContainer(parent=host)
        # Then
        assert container.bordered
        assert container.graphicsEffect() is None
        assert container._backdrop is not None
        assert container.padding == 16

    def test_container_without_shadow_has_no_effect(self, add):
        # When / Then
        assert add(DSContainer(shadow=False)).graphicsEffect() is None

    def test_container_border_is_toggled(self, add):
        # When
        container = add(DSContainer())
        # Then
        assert "1px solid" in container.styleSheet()
        # When
        container.set_bordered(False)
        # Then
        assert container.bordered is False
        assert "border: none" in container.styleSheet()

    @pytest.mark.parametrize(
        ("style", "expected"),
        [
            (DSContainerStyle.PLAIN, qss_color(DSPalette().surface)),
            (DSContainerStyle.SOFT, qss_color(DSPalette().surface_subtle)),
            (DSContainerStyle.TRANSPARENT, "rgba(0, 0, 0, 0)"),
        ],
        ids=lambda v: v.name if isinstance(v, DSContainerStyle) else None,
    )
    def test_container_style_background(self, add, style, expected):
        # When / Then
        assert f"background-color: {expected}" in add(DSContainer(style)).styleSheet()

    def test_container_follows_palette(self, add):
        # Given
        container = add(DSContainer())
        # When
        container.set_palette(replace(DSPalette(), surface=BLUE))
        # Then
        assert qss_color(BLUE) in container.styleSheet()

    def test_container_border_takes_the_palette_border_color(self, add):
        # When
        container = add(DSContainer(palette=replace(DSPalette(), border_subtle=BLUE)))
        # Then
        assert f"border: 1px solid {qss_color(BLUE)}" in container.styleSheet()


class TestContainerIdentifier:
    def test_identifier_names_the_root(self, add):
        # Given
        host = add(QWidget())
        # When
        widget = DSContainer(identifier="status", parent=host)
        # Then
        assert widget.identifier == "status"
        assert host.findChild(DSContainer, "status") is widget

    def test_set_identifier_none_clears_the_name(self, add):
        # Given
        widget = add(DSContainer(identifier="status"))
        # When
        widget.set_identifier(None)
        # Then
        assert widget.identifier is None
        assert widget.objectName() == ""
