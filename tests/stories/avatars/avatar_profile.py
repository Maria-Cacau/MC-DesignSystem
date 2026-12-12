"""Stories of DSAvatarProfile (components/avatars/avatar_profile.py)."""

from PyQt6.QtCore import QSize

from mc_designsystem.components import DSAvatarProfile
from tests.support.interactions import solid_image
from tests.support.story import DSStory, DSStoryState

COMPONENT = DSAvatarProfile
DECLARED_STATES = frozenset({DSStoryState.DEFAULT})
PENDING = []
_SIZE = QSize(280, 80)
_DEFAULT = DSStoryState.DEFAULT

STORIES = [
    DSStory(
        DSAvatarProfile,
        "title-only",
        _DEFAULT,
        lambda: DSAvatarProfile("Maria Cacau"),
        _SIZE,
    ),
    DSStory(
        DSAvatarProfile,
        "title-subtitle",
        _DEFAULT,
        lambda: DSAvatarProfile("Maria Cacau", subtitle="Owner"),
        _SIZE,
    ),
    DSStory(
        DSAvatarProfile,
        "image",
        _DEFAULT,
        lambda: DSAvatarProfile("Maria Cacau", "Owner", image=solid_image()),
        _SIZE,
    ),
]
