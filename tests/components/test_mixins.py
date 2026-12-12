from dataclasses import replace

import pytest
from PyQt6.QtGui import QColor, QPixmap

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
    DSImage,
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
from mc_designsystem.components.navigation.nav_item import _DSNavItemButton

OPTIONS = [DSOption("a", "A"), DSOption("b", "B")]
DARK = DSPalette.dark_brand()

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

IMAGE_COMPONENTS = {
    "button": lambda: DSButton("x"),
    "avatar": lambda: DSAvatar(initials="MC"),
    "avatar-profile": lambda: DSAvatarProfile("Title"),
    "notice": lambda: DSNotice("x"),
    "empty-state": lambda: DSEmptyState("t"),
    "nav-item": lambda: _DSNavItemButton("x"),
}


@pytest.fixture(params=list(PALETTE_COMPONENTS))
def palette_case(request, qtbot):
    build, default = PALETTE_COMPONENTS[request.param]

    def make(**kwargs):
        widget = build(**kwargs)
        qtbot.addWidget(widget)
        return widget

    return make, default


@pytest.fixture(params=list(IMAGE_COMPONENTS))
def image_widget(request, qtbot):
    widget = IMAGE_COMPONENTS[request.param]()
    qtbot.addWidget(widget)
    return widget


@pytest.fixture
def image():
    pixmap = QPixmap(20, 20)
    pixmap.fill(QColor("red"))
    return DSImage.from_pixmap(pixmap)


def spy_on(widget, name):
    calls = []
    original = getattr(widget, name)

    def spy(*args, **kwargs):
        calls.append(1)
        return original(*args, **kwargs)

    setattr(widget, name, spy)
    return calls


def test_default_palette(palette_case):
    make, default = palette_case
    assert make().palette == default


def test_constructor_palette_is_kept(palette_case):
    make, _ = palette_case
    custom = replace(DSPalette(), fill=QColor("#112233"))
    assert make(palette=custom).palette is custom


def test_set_palette_stores_it_and_runs_the_hook_once(palette_case):
    make, _ = palette_case
    widget = make()
    calls = spy_on(widget, "_apply_palette")
    custom = replace(DSPalette(), fill=QColor("#112233"))
    widget.set_palette(custom)
    assert widget.palette is custom
    assert calls == [1]


def test_set_palette_none_returns_to_the_default_palette(palette_case):
    make, _ = palette_case
    widget = make(palette=replace(DSPalette(), fill=QColor("#112233")))
    widget.set_palette(None)
    assert widget.palette == widget._default_palette()


def test_sidebar_set_palette_none_returns_to_dark_brand(qtbot):
    sidebar = DSSidebar()
    qtbot.addWidget(sidebar)
    sidebar.set_palette(replace(DSPalette(), fill=QColor("#112233")))
    sidebar.set_palette(None)
    assert sidebar.palette == DARK


def test_image_defaults_to_none(image_widget):
    assert image_widget.image is None


def test_set_image_stores_it_and_runs_the_hook_once(image_widget, image):
    calls = spy_on(image_widget, "_apply_image")
    image_widget.set_image(image)
    assert image_widget.image is image
    assert calls == [1]


def test_set_image_none_clears_it_and_runs_the_hook(image_widget, image):
    image_widget.set_image(image)
    calls = spy_on(image_widget, "_apply_image")
    image_widget.set_image(None)
    assert image_widget.image is None
    assert calls == [1]
