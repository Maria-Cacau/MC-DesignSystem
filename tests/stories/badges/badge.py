"""Stories of DSBadge (components/badges/badge.py)."""

from PyQt6.QtCore import QSize
from PyQt6.QtGui import QColor

from mc_designsystem.components import DSBadge, DSBadgeSize
from mc_designsystem.tokens import DSStatusType
from tests.support.story import DSStory, DSStoryState

COMPONENT = DSBadge
DECLARED_STATES = frozenset({DSStoryState.DEFAULT})
PENDING = []
_SIZE = QSize(160, 64)


def _story(variant: str, **kwargs) -> DSStory:
    return DSStory(
        DSBadge,
        variant,
        DSStoryState.DEFAULT,
        lambda: DSBadge("Delivered", **kwargs),
        _SIZE,
    )


STORIES = [
    _story("neutral"),
    *(_story(f"status-{status.value}", status=status) for status in DSStatusType),
    _story("size-sm", status=DSStatusType.SUCCESS, size=DSBadgeSize.SM),
    _story("no-dot", status=DSStatusType.SUCCESS, dot=False),
    _story("accent", accent=QColor("#7C3AED")),
]
