import pytest
from PyQt6.QtCore import QSize

from mc_designsystem.components import (
    DSAvatar,
    DSBadge,
    DSButton,
    DSContainer,
    DSEmptyState,
    DSIconLabel,
    DSImage,
    DSNotice,
    DSStatCard,
)
from mc_designsystem.components.status_bar import DSStatusBar
from mc_designsystem.tokens import DSIcon, load_fonts


@pytest.fixture(autouse=True)
def fonts(qapp):
    load_fonts()


def test_button_with_icon_renders(qapp):
    button = DSButton("Save", image=DSImage.from_icon(DSIcon.CHEVRON_RIGHT))
    button.resize(button.sizeHint())
    assert not button.icon().isNull()
    assert not button.grab().isNull()


@pytest.mark.parametrize(
    "build",
    [
        lambda: DSButton("Ok"),
        lambda: DSBadge("New"),
        lambda: DSAvatar(name="Maria Cacau"),
        lambda: DSContainer(),
        lambda: DSStatusBar(),
    ],
)
def test_component_instantiates_and_paints(qapp, build):
    widget = build()
    widget.resize(
        widget.sizeHint().expandedTo(widget.minimumSizeHint()).expandedTo(QSize(40, 20))
    )
    assert not widget.grab().isNull()
