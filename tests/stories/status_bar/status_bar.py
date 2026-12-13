"""Stories of DSStatusBar (components/status_bar/status_bar.py)."""

from PyQt6.QtCore import QSize

from mc_designsystem.components import DSButton, DSProgressBar, DSStatusBar
from mc_designsystem.components.buttons.types import DSButtonWidth
from mc_designsystem.tokens import DSStatusType
from tests.support.story import DSMotionStory, DSStory, DSStoryState

COMPONENT = DSStatusBar
DECLARED_STATES = frozenset({DSStoryState.DEFAULT, DSStoryState.LOADING})
_SIZE = QSize(380, 64)
_DEFAULT = DSStoryState.DEFAULT


def _bar(
    status: DSStatusType = DSStatusType.SUCCESS,
    text: str = "Sincronizado com a loja",
    **kwargs,
) -> DSStatusBar:
    bar = DSStatusBar(text, status, **kwargs)
    bar.setFixedWidth(340)
    return bar


def _progress() -> DSProgressBar:
    progress = DSProgressBar(35)
    progress.setFixedWidth(96)
    return progress


STORIES = [
    *(
        DSStory(
            DSStatusBar,
            f"status-{status.value}",
            _DEFAULT,
            lambda status=status: _bar(status),
            _SIZE,
        )
        for status in DSStatusType
    ),
    DSStory(DSStatusBar, "no-dot", _DEFAULT, lambda: _bar(dot=False), _SIZE),
    DSStory(
        DSStatusBar, "trailing", _DEFAULT, lambda: _bar(trailing="12:40:07"), _SIZE
    ),
    DSStory(
        DSStatusBar,
        "accessory",
        _DEFAULT,
        lambda: _bar(text="Pronto", trailing="v6.0", accessory=_progress()),
        _SIZE,
    ),
    DSStory(
        DSStatusBar,
        "accessory-button",
        _DEFAULT,
        lambda: _bar(
            text="Pronto",
            trailing="v6.0",
            accessory=DSButton("Abrir", width_mode=DSButtonWidth.AUTO, height=24),
        ),
        _SIZE,
    ),
]

MOTION = [
    DSMotionStory(
        DSStatusBar,
        "blinking",
        DSStoryState.LOADING,
        lambda: _bar(DSStatusType.INFO, "Sincronizando", blinking=True),
        _SIZE,
    ),
]

PENDING = []
