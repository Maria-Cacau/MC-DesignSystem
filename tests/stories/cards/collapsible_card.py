"""Stories of DSCollapsibleCard (components/cards/collapsible_card.py)."""

from PyQt6.QtCore import QSize
from PyQt6.QtGui import QColor
from PyQt6.QtWidgets import QVBoxLayout, QWidget

from mc_designsystem.components import DSCollapsibleCard, DSImage, DSTextInput
from mc_designsystem.tokens import DSIcon, DSStatusType
from tests.support.interactions import focus
from tests.support.story import DSStory, DSStoryState

COMPONENT = DSCollapsibleCard
DECLARED_STATES = frozenset(
    {DSStoryState.DEFAULT, DSStoryState.FOCUS, DSStoryState.DISABLED}
)
PENDING = []
_SIZE = QSize(360, 180)
_COLLAPSED_SIZE = QSize(360, 76)
_DEFAULT = DSStoryState.DEFAULT


def _fields() -> QWidget:
    content = QWidget()
    layout = QVBoxLayout(content)
    layout.setContentsMargins(0, 0, 0, 0)
    layout.addWidget(DSTextInput("Nome"))
    return content


def _card(**kwargs) -> DSCollapsibleCard:
    card = DSCollapsibleCard("Cliente", _fields(), **kwargs)
    card.setFixedWidth(320)
    return card


def _disabled() -> DSCollapsibleCard:
    card = _card()
    card.setEnabled(False)
    return card


def _focus_header(card: DSCollapsibleCard) -> None:
    focus(card.findChild(QWidget, "client.header"))


def _with_icon() -> DSCollapsibleCard:
    icon = DSImage.from_icon(DSIcon.CHECK, color=QColor("#2F7D4F"))
    return _card(image=icon, expanded=False)


STORIES = [
    DSStory(DSCollapsibleCard, "expanded", _DEFAULT, lambda: _card(), _SIZE),
    DSStory(
        DSCollapsibleCard,
        "collapsed",
        _DEFAULT,
        lambda: _card(expanded=False),
        _COLLAPSED_SIZE,
    ),
    DSStory(DSCollapsibleCard, "icon", _DEFAULT, _with_icon, _COLLAPSED_SIZE),
    DSStory(
        DSCollapsibleCard,
        "required",
        _DEFAULT,
        lambda: _card(required=True),
        _SIZE,
    ),
    *(
        DSStory(
            DSCollapsibleCard,
            f"status-{status.value}",
            _DEFAULT,
            lambda status=status: _card(status=status),
            _SIZE,
        )
        for status in DSStatusType
    ),
    DSStory(
        DSCollapsibleCard,
        "expanded",
        DSStoryState.FOCUS,
        lambda: _card(identifier="client"),
        _SIZE,
        interact=_focus_header,
    ),
    DSStory(DSCollapsibleCard, "expanded", DSStoryState.DISABLED, _disabled, _SIZE),
]
