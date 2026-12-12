"""Stories of DSNotice (components/feedback/notice.py)."""

from PyQt6.QtCore import QSize
from PyQt6.QtGui import QColor

from mc_designsystem.components import DSImage, DSNotice
from mc_designsystem.tokens import DSIcon, DSStatusType
from tests.support.story import DSStory, DSStoryState

COMPONENT = DSNotice
DECLARED_STATES = frozenset({DSStoryState.DEFAULT})
PENDING = []
_SIZE = QSize(340, 80)
_DEFAULT = DSStoryState.DEFAULT


def _notice(**kwargs) -> DSNotice:
    notice = DSNotice(
        "O pedido foi atualizado.", image=DSImage.from_icon(DSIcon.INFO), **kwargs
    )
    notice.setFixedWidth(300)
    return notice


STORIES = [
    DSStory(DSNotice, "neutral", _DEFAULT, lambda: _notice(), _SIZE),
    *(
        DSStory(
            DSNotice,
            f"status-{status.value}",
            _DEFAULT,
            lambda status=status: _notice(status=status),
            _SIZE,
        )
        for status in DSStatusType
    ),
    DSStory(
        DSNotice,
        "accent",
        _DEFAULT,
        lambda: _notice(accent=QColor("#7C3AED")),
        _SIZE,
    ),
]
