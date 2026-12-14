"""Stories of DSScrollBar (components/scroll/scroll_bar.py)."""

from PyQt6.QtCore import QSize
from PyQt6.QtWidgets import QListWidget

from mc_designsystem.components import (
    DSScrollBar,
    ds_scrollbar_setup,
    ds_scrollbar_style,
)
from mc_designsystem.tokens import DSPalette
from tests.support.scrolling import DRAG_THE_BAR, DRAG_THE_BAR_MS
from tests.support.story import DSMotionStory, DSStory, DSStoryState

COMPONENT = DSScrollBar
DECLARED_STATES = frozenset({DSStoryState.DEFAULT, DSStoryState.HOVER})
PENDING = []
_SIZE = QSize(240, 160)
_ORDERS = [f"Pedido {number}" for number in range(1, 13)]
_LONG_ORDERS = [
    f"{order} com entrega agendada pela transportadora" for order in _ORDERS
]


def _list(orders: list[str]) -> QListWidget:
    area = QListWidget()
    area.addItems(orders)
    ds_scrollbar_setup(area)
    area.setStyleSheet(ds_scrollbar_style(DSPalette()))
    area.setFixedSize(200, 120)
    return area


STORIES = [
    DSStory(DSScrollBar, "list", DSStoryState.DEFAULT, lambda: _list(_ORDERS), _SIZE),
    DSStory(
        DSScrollBar,
        "both-directions",
        DSStoryState.DEFAULT,
        lambda: _list(_LONG_ORDERS),
        _SIZE,
    ),
]

MOTION = [
    DSMotionStory(
        DSScrollBar,
        "list",
        DSStoryState.HOVER,
        lambda: _list(_ORDERS),
        _SIZE,
        duration_ms=DRAG_THE_BAR_MS,
        actions=DRAG_THE_BAR,
    )
]
