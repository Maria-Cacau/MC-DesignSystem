"""Scenarios of DSPaletteable (components/palette.py) on every palette component:

- Default palette
- Constructor palette is kept
- Set palette stores it and runs the hook once
- Set palette none returns to the default palette
- Sidebar set palette none returns to dark brand
"""

from dataclasses import replace

import pytest
from PyQt6.QtGui import QColor

from mc_designsystem.components import (
    DSAreaInput,
    DSAvatar,
    DSAvatarProfile,
    DSBadge,
    DSButton,
    DSCellKind,
    DSCheckbox,
    DSContainer,
    DSDateInput,
    DSEmptyState,
    DSInputGroup,
    DSLabel,
    DSNotice,
    DSOption,
    DSPalette,
    DSSectionHeader,
    DSSegmented,
    DSSelectInput,
    DSSidebar,
    DSStatCard,
    DSStatusBar,
    DSTable,
    DSTableColumn,
    DSTabs,
    DSTextInput,
)
from tests.helpers.values import DARK
from tests.mocks import MethodSpy

OPTIONS = [DSOption("a", "A"), DSOption("b", "B")]


PALETTE_COMPONENTS = {
    "button": (lambda **kw: DSButton("x", **kw), DSPalette()),
    "badge": (lambda **kw: DSBadge("x", **kw), DSPalette()),
    "avatar": (lambda **kw: DSAvatar(initials="MC", **kw), DSPalette()),
    "avatar-profile": (lambda **kw: DSAvatarProfile("Title", **kw), DSPalette()),
    "container": (lambda **kw: DSContainer(**kw), DSPalette()),
    "stat-card": (lambda **kw: DSStatCard("t", "1", **kw), DSPalette()),
    "notice": (lambda **kw: DSNotice("x", **kw), DSPalette()),
    "empty-state": (lambda **kw: DSEmptyState("t", **kw), DSPalette()),
    "status-bar": (lambda **kw: DSStatusBar(**kw), DSPalette()),
    "label": (lambda **kw: DSLabel("x", **kw), DSPalette()),
    "section-header": (lambda **kw: DSSectionHeader("t", **kw), DSPalette()),
    "sidebar": (lambda **kw: DSSidebar(**kw), DARK),
    "tabs": (lambda **kw: DSTabs(OPTIONS, **kw), DSPalette()),
    "segmented": (lambda **kw: DSSegmented(OPTIONS, **kw), DSPalette()),
    "checkbox": (lambda **kw: DSCheckbox(OPTIONS, **kw), DSPalette()),
    "text-input": (lambda **kw: DSTextInput(**kw), DSPalette()),
    "date-input": (lambda **kw: DSDateInput(**kw), DSPalette()),
    "area-input": (lambda **kw: DSAreaInput(**kw), DSPalette()),
    "select-input": (lambda **kw: DSSelectInput(**kw), DSPalette()),
    "input-group": (lambda **kw: DSInputGroup([], [], **kw), DSPalette()),
    "table": (
        lambda **kw: DSTable([DSTableColumn("A", DSCellKind.TEXT)], **kw),
        DSPalette(),
    ),
}


@pytest.fixture(params=list(PALETTE_COMPONENTS))
def palette_case(request, qtbot):
    build, default = PALETTE_COMPONENTS[request.param]

    def make(**kwargs):
        widget = build(**kwargs)
        qtbot.addWidget(widget)
        return widget

    return make, default


class TestPaletteable:
    def test_default_palette(self, palette_case):
        # Given
        make, default = palette_case
        # When / Then
        assert make().palette == default

    def test_constructor_palette_is_kept(self, palette_case):
        # Given
        make, _ = palette_case
        # When
        custom = replace(DSPalette(), fill=QColor("#112233"))
        # Then
        assert make(palette=custom).palette is custom

    def test_set_palette_stores_it_and_runs_the_hook_once(self, palette_case):
        # Given
        make, _ = palette_case
        widget = make()
        calls = MethodSpy(widget, "_apply_palette").calls
        custom = replace(DSPalette(), fill=QColor("#112233"))
        # When
        widget.set_palette(custom)
        # Then
        assert widget.palette is custom
        assert calls == [1]

    def test_set_palette_none_returns_to_the_default_palette(self, palette_case):
        # Given
        make, _ = palette_case
        widget = make(palette=replace(DSPalette(), fill=QColor("#112233")))
        # When
        widget.set_palette(None)
        # Then
        assert widget.palette == widget._default_palette()

    def test_sidebar_set_palette_none_returns_to_dark_brand(self, qtbot):
        # Given
        sidebar = DSSidebar()
        qtbot.addWidget(sidebar)
        # When
        sidebar.set_palette(replace(DSPalette(), fill=QColor("#112233")))
        sidebar.set_palette(None)
        # Then
        assert sidebar.palette == DARK
