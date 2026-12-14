"""Stories of DSProgressBar (components/indicators/progress_bar.py)."""

from PyQt6.QtCore import QSize
from PyQt6.QtGui import QColor
from PyQt6.QtWidgets import QWidget

from mc_designsystem.components import DSProgressBar
from mc_designsystem.tokens import DSPalette
from tests.support.story import DSMotionStory, DSStory, DSStoryState

COMPONENT = DSProgressBar
DECLARED_STATES = frozenset({DSStoryState.DEFAULT, DSStoryState.LOADING})
PENDING = []
_PALETTE = DSPalette(fill=QColor("#2F7D4F"), border_subtle=QColor("#CFE5D8"))
_SIZE = QSize(232, 40)
_FROZEN_MS = 500
_DEFAULT = DSStoryState.DEFAULT


def _bar(value: float = 35, **kwargs) -> DSProgressBar:
    bar = DSProgressBar(value, **kwargs)
    bar.setFixedWidth(200)
    return bar


def _freeze(widget: QWidget) -> None:
    widget.slide.pause()
    widget.slide.setCurrentTime(_FROZEN_MS)


def _freeze_shimmer(widget: QWidget) -> None:
    widget.shimmer_animation.pause()
    widget.shimmer_animation.setCurrentTime(widget.shimmer_animation.cycle_ms // 2)


STORIES = [
    DSStory(DSProgressBar, "empty", _DEFAULT, lambda: _bar(0), _SIZE),
    DSStory(DSProgressBar, "value", _DEFAULT, _bar, _SIZE),
    DSStory(DSProgressBar, "full", _DEFAULT, lambda: _bar(100), _SIZE),
    DSStory(DSProgressBar, "tall", _DEFAULT, lambda: _bar(height=8), _SIZE),
    DSStory(
        DSProgressBar,
        "custom-palette",
        _DEFAULT,
        lambda: _bar(palette=_PALETTE),
        _SIZE,
    ),
    DSStory(
        DSProgressBar,
        "accent",
        _DEFAULT,
        lambda: _bar(accent=QColor("#2F7D4F")),
        _SIZE,
    ),
    DSStory(
        DSProgressBar,
        "shimmer",
        _DEFAULT,
        lambda: _bar(70, shimmer=True, height=8),
        _SIZE,
        interact=_freeze_shimmer,
    ),
    DSStory(
        DSProgressBar,
        "segment",
        DSStoryState.LOADING,
        lambda: _bar(loading=True),
        _SIZE,
        interact=_freeze,
    ),
]

MOTION = [
    DSMotionStory(
        DSProgressBar,
        "shimmer",
        _DEFAULT,
        lambda: _bar(70, shimmer=True, height=8),
        _SIZE,
        duration_ms=1500,
    ),
    DSMotionStory(
        DSProgressBar,
        "segment",
        DSStoryState.LOADING,
        lambda: _bar(loading=True),
        _SIZE,
        duration_ms=2000,
    ),
]
