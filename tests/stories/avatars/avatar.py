"""Stories of DSAvatar (components/avatars/avatar.py)."""

from PyQt6.QtCore import QSize
from PyQt6.QtGui import QColor

from mc_designsystem.components import DSAvatar
from mc_designsystem.tokens import DSPalette
from tests.support.images import logo_image
from tests.support.story import DSStory, DSStoryState

COMPONENT = DSAvatar
DECLARED_STATES = frozenset({DSStoryState.DEFAULT})
PENDING = []
_SIZE = QSize(96, 96)
_DEFAULT = DSStoryState.DEFAULT

STORIES = [
    DSStory(DSAvatar, "initials", _DEFAULT, lambda: DSAvatar(initials="AB"), _SIZE),
    DSStory(
        DSAvatar,
        "from-name",
        _DEFAULT,
        lambda: DSAvatar(name="Guilherme Santiago Reis"),
        _SIZE,
    ),
    DSStory(DSAvatar, "image", _DEFAULT, lambda: DSAvatar(image=logo_image()), _SIZE),
    DSStory(
        DSAvatar,
        "accent-palette",
        _DEFAULT,
        lambda: DSAvatar(
            initials="MC", palette=DSPalette.from_accent(QColor("#7C3AED"))
        ),
        _SIZE,
    ),
]
