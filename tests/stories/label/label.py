"""Stories of DSLabel (components/label/label.py)."""

from PyQt6.QtCore import QSize

from mc_designsystem.components import DSLabel
from mc_designsystem.tokens import DSLabelStyle, DSPalette
from tests.support.story import DSStory, DSStoryState

COMPONENT = DSLabel
DECLARED_STATES = frozenset({DSStoryState.DEFAULT})
PENDING = []
_SIZE = QSize(320, 72)
_TEXT = "Trufa de chocolate 12,50"
_ON_DARK = frozenset(
    {
        DSLabelStyle.nav_title,
        DSLabelStyle.nav_name,
        DSLabelStyle.nav_item,
        DSLabelStyle.nav_group,
    }
)


def _label(style: DSLabelStyle) -> DSLabel:
    palette = DSPalette.dark_brand() if style in _ON_DARK else None
    label = DSLabel(_TEXT, style, palette=palette)
    label.setFixedWidth(280)
    return label


def _multiline() -> DSLabel:
    label = DSLabel(
        "Trufas de chocolate artesanais recheadas com ganache, embaladas em caixa de presente",
        DSLabelStyle.body,
        number_of_lines=2,
    )
    label.setFixedWidth(220)
    return label


STORIES = [
    *(
        DSStory(
            DSLabel,
            style.name.replace("_", "-"),
            DSStoryState.DEFAULT,
            lambda style=style: _label(style),
            _SIZE,
            dark=style in _ON_DARK,
        )
        for style in DSLabelStyle
    ),
    DSStory(DSLabel, "multiline", DSStoryState.DEFAULT, _multiline, QSize(280, 100)),
]
