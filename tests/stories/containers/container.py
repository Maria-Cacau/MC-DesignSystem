"""Stories of DSContainer (components/containers/container.py)."""

from PyQt6.QtCore import QSize
from PyQt6.QtWidgets import QVBoxLayout

from mc_designsystem.components import DSContainer, DSContainerStyle, DSLabel
from tests.support.story import DSStory, DSStoryState

COMPONENT = DSContainer
DECLARED_STATES = frozenset({DSStoryState.DEFAULT})
PENDING = []
_SIZE = QSize(240, 120)
_DEFAULT = DSStoryState.DEFAULT


def _container(**kwargs) -> DSContainer:
    container = DSContainer(**kwargs)
    container.setFixedSize(200, 72)
    layout = QVBoxLayout(container)
    layout.addWidget(DSLabel("Resumo do pedido"))
    return container


STORIES = [
    DSStory(
        DSContainer,
        "plain",
        _DEFAULT,
        lambda: _container(style=DSContainerStyle.PLAIN),
        _SIZE,
    ),
    DSStory(
        DSContainer,
        "soft",
        _DEFAULT,
        lambda: _container(style=DSContainerStyle.SOFT),
        _SIZE,
    ),
    DSStory(
        DSContainer,
        "transparent",
        _DEFAULT,
        lambda: _container(style=DSContainerStyle.TRANSPARENT),
        _SIZE,
    ),
    DSStory(
        DSContainer, "no-shadow", _DEFAULT, lambda: _container(shadow=False), _SIZE
    ),
    DSStory(
        DSContainer, "unbordered", _DEFAULT, lambda: _container(bordered=False), _SIZE
    ),
]
