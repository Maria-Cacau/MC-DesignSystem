"""Stories of DSEmptyState (components/feedback/empty_state.py)."""

from PyQt6.QtCore import QSize

from mc_designsystem.components import DSEmptyState, DSImage
from mc_designsystem.tokens import DSIcon, DSIconSize
from tests.support.story import DSStory, DSStoryState

COMPONENT = DSEmptyState
DECLARED_STATES = frozenset({DSStoryState.DEFAULT})
PENDING = []
_SIZE = QSize(320, 200)
_DEFAULT = DSStoryState.DEFAULT


def _empty_state(**kwargs) -> DSEmptyState:
    state = DSEmptyState("Nenhum pedido ainda", **kwargs)
    state.setFixedWidth(280)
    return state


STORIES = [
    DSStory(DSEmptyState, "title-only", _DEFAULT, lambda: _empty_state(), _SIZE),
    DSStory(
        DSEmptyState,
        "full",
        _DEFAULT,
        lambda: _empty_state(
            message="Os novos pedidos aparecem aqui.",
            image=DSImage.from_icon(DSIcon.NEW_ORDER, DSIconSize.LG),
        ),
        QSize(320, 260),
    ),
    DSStory(
        DSEmptyState,
        "bordered",
        _DEFAULT,
        lambda: _empty_state(message="Os novos pedidos aparecem aqui.", bordered=True),
        _SIZE,
    ),
]
