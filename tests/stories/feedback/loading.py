"""Stories of DSLoading (components/feedback/loading.py)."""

from PyQt6.QtCore import QSize

from mc_designsystem.components import DSLoading
from tests.support.images import loading_animation
from tests.support.story import DSMotionStory, DSStory, DSStoryState

COMPONENT = DSLoading
DECLARED_STATES = frozenset({DSStoryState.DEFAULT})
PENDING = []
_SIZE = QSize(240, 140)
_DEFAULT = DSStoryState.DEFAULT


def _loading(**kwargs):
    def build():
        loading = DSLoading(loading_animation(), **kwargs)
        loading.setFixedWidth(200)
        # A still image needs the same frame on every run.
        loading.pause()
        return loading

    return build


def _moving() -> DSLoading:
    loading = DSLoading(loading_animation(), text="Carregando pedidos")
    loading.setFixedWidth(200)
    return loading


STORIES = [
    DSStory(
        DSLoading, "with-text", _DEFAULT, _loading(text="Carregando pedidos"), _SIZE
    ),
    DSStory(DSLoading, "without-text", _DEFAULT, _loading(), _SIZE),
    DSStory(
        DSLoading,
        "custom-size",
        _DEFAULT,
        _loading(width=144, height=96, text="Carregando pedidos"),
        QSize(240, 172),
    ),
]

MOTION = [
    DSMotionStory(DSLoading, "with-text", _DEFAULT, _moving, _SIZE, duration_ms=800),
]
