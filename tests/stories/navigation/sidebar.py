"""Stories of DSSidebar (components/navigation/sidebar.py)."""

from PyQt6.QtCore import QSize
from PyQt6.QtGui import QColor

from mc_designsystem.components import DSImage, DSNavGroup, DSNavItem, DSSidebar
from mc_designsystem.tokens import DSIcon
from tests.support.interactions import hover
from tests.support.story import DSPendingStory, DSStory, DSStoryState

COMPONENT = DSSidebar
DECLARED_STATES = frozenset(
    {
        DSStoryState.DEFAULT,
        DSStoryState.SELECTED,
        DSStoryState.HOVER,
        DSStoryState.DISABLED,
        DSStoryState.PRESSED,
    }
)
_SIZE = QSize(260, 320)
_HEIGHT = 288


def _groups(**second_item) -> list[DSNavGroup]:
    return [
        DSNavGroup(
            None,
            [
                DSNavItem("home", "Dashboard", DSImage.from_icon(DSIcon.MONITOR)),
                DSNavItem("orders", "Orders", DSImage.from_icon(DSIcon.NEW_ORDER)),
            ],
        ),
        DSNavGroup(
            "Catalog",
            [
                DSNavItem(
                    "products",
                    "Products",
                    DSImage.from_icon(DSIcon.PRODUCTS),
                    **second_item,
                ),
                DSNavItem("delivery", "Delivery", DSImage.from_icon(DSIcon.DELIVERY)),
            ],
        ),
    ]


def _sidebar(**second_item) -> DSSidebar:
    sidebar = DSSidebar(groups=_groups(**second_item))
    sidebar.setFixedHeight(_HEIGHT)
    return sidebar


def _selected() -> DSSidebar:
    sidebar = _sidebar()
    sidebar.set_current("orders")
    return sidebar


STORIES = [
    DSStory(DSSidebar, "groups", DSStoryState.SELECTED, _selected, _SIZE, dark=True),
    DSStory(
        DSSidebar,
        "groups",
        DSStoryState.HOVER,
        _selected,
        _SIZE,
        interact=lambda widget: hover(widget._buttons["delivery"]),
        dark=True,
    ),
    DSStory(
        DSSidebar,
        "item-disabled",
        DSStoryState.DISABLED,
        lambda: _sidebar(enabled=False),
        _SIZE,
        dark=True,
    ),
    DSStory(
        DSSidebar,
        "item-tag",
        DSStoryState.DEFAULT,
        lambda: _sidebar(tag="3", tag_color=QColor("#E0A458")),
        _SIZE,
        dark=True,
    ),
]

PENDING = [
    DSPendingStory(
        DSSidebar, "all", DSStoryState.PRESSED, "no visual in the component"
    ),
]
