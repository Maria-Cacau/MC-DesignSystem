"""Stories of DSLabel (components/label/label.py)."""

from PyQt6.QtCore import QSize

from mc_designsystem.components import DSImage, DSLabel
from mc_designsystem.tokens import DSIcon, DSLabelStyle, DSPalette
from tests.support.story import DSPendingStory, DSStory, DSStoryState

COMPONENT = DSLabel
DECLARED_STATES = frozenset({DSStoryState.DEFAULT})
PENDING = [
    DSPendingStory(
        DSLabel,
        "multiline",
        DSStoryState.DEFAULT,
        "multi-line limit not implemented (TODO in DSLabel)",
    )
]
_SIZE = QSize(380, 72)
_WIDE_SIZE = QSize(460, 72)
_WIDE = frozenset({DSLabelStyle.numeric})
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
    label.setFixedWidth(420 if style in _WIDE else 340)
    return label


def _icon_label() -> DSLabel:
    label = DSLabel(_TEXT, image=DSImage.from_icon(DSIcon.INFO))
    label.setFixedWidth(340)
    return label


STORIES = [
    DSStory(DSLabel, "icon", DSStoryState.DEFAULT, _icon_label, _SIZE),
    *(
        DSStory(
            DSLabel,
            style.name.replace("_", "-"),
            DSStoryState.DEFAULT,
            lambda style=style: _label(style),
            _WIDE_SIZE if style in _WIDE else _SIZE,
            dark=style in _ON_DARK,
        )
        for style in DSLabelStyle
    ),
]
