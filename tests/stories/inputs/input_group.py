"""Stories of DSInputGroup (components/inputs/input_group.py)."""

from PyQt6.QtCore import QSize

from mc_designsystem.components import (
    DSButton,
    DSButtonType,
    DSInputGroup,
    DSTextInput,
)
from tests.support.story import DSStory, DSStoryState

COMPONENT = DSInputGroup
DECLARED_STATES = frozenset({DSStoryState.DEFAULT})
PENDING = []
_SIZE = QSize(620, 130)


def _group(trailing: bool) -> DSInputGroup:
    group = DSInputGroup(
        [DSTextInput("Customer", "Full name"), DSTextInput("Phone", "(00) 00000-0000")],
        [DSButton("Search")],
        trailing=[DSButton("Clear", DSButtonType.SECONDARY)] if trailing else (),
    )
    group.setFixedWidth(580)
    return group


STORIES = [
    DSStory(
        DSInputGroup,
        "inputs-actions",
        DSStoryState.DEFAULT,
        lambda: _group(False),
        _SIZE,
    ),
    DSStory(
        DSInputGroup,
        "with-trailing",
        DSStoryState.DEFAULT,
        lambda: _group(True),
        _SIZE,
    ),
]
