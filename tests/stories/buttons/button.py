"""Stories of DSButton (components/buttons/button.py)."""

from PyQt6.QtCore import QSize
from PyQt6.QtGui import QColor

from mc_designsystem.components import (
    DSButton,
    DSButtonState,
    DSButtonType,
    DSButtonWidth,
    DSImage,
)
from mc_designsystem.tokens import DSIcon, DSPalette
from tests.support.interactions import focus, hover
from tests.support.story import DSMotionStory, DSPendingStory, DSStory, DSStoryState

COMPONENT = DSButton
DECLARED_STATES = frozenset(
    {
        DSStoryState.DEFAULT,
        DSStoryState.HOVER,
        DSStoryState.DISABLED,
        DSStoryState.LOADING,
        DSStoryState.PRESSED,
        DSStoryState.FOCUS,
    }
)
_SIZE = QSize(200, 76)
_ICON_SIZE = QSize(76, 76)


def _build(button_type, state=DSButtonState.DEFAULT, text="Salvar pedido", **kwargs):
    def build():
        is_icon = button_type is DSButtonType.ICON
        options = {"image": DSImage.from_icon(DSIcon.SEARCH)} if is_icon else {}
        button = DSButton("" if is_icon else text, button_type, **options, **kwargs)
        if state is not DSButtonState.DEFAULT:
            button.update_state(state)
        return button

    return build


def _build_constrained(width):
    def build():
        button = _build(DSButtonType.PRIMARY, text="Salvar pedido e enviar")()
        button.setFixedWidth(width)
        return button

    return build


def _stories_of(variant: str, button_type: DSButtonType) -> list[DSStory]:
    size = _ICON_SIZE if button_type is DSButtonType.ICON else _SIZE
    return [
        DSStory(DSButton, variant, DSStoryState.DEFAULT, _build(button_type), size),
        DSStory(
            DSButton,
            variant,
            DSStoryState.HOVER,
            _build(button_type),
            size,
            interact=hover,
        ),
        DSStory(
            DSButton,
            variant,
            DSStoryState.DISABLED,
            _build(button_type, DSButtonState.DISABLED),
            size,
        ),
    ]


def _press(button: DSButton) -> None:
    button.setDown(True)


def _accent_palette():
    palette = DSPalette.from_accent(QColor("#7C3AED"), on_color=QColor("#FFFFFF"))
    return _build(DSButtonType.PRIMARY, palette=palette)()


STORIES = [
    *_stories_of("primary", DSButtonType.PRIMARY),
    *_stories_of("secondary", DSButtonType.SECONDARY),
    *_stories_of("destructive", DSButtonType.DESTRUCTIVE),
    *_stories_of("icon", DSButtonType.ICON),
    *_stories_of("text", DSButtonType.TEXT),
    DSStory(
        DSButton,
        "text",
        DSStoryState.PRESSED,
        _build(DSButtonType.TEXT),
        _SIZE,
        interact=_press,
    ),
    DSStory(
        DSButton,
        "text",
        DSStoryState.FOCUS,
        _build(DSButtonType.TEXT),
        _SIZE,
        interact=focus,
    ),
    DSStory(
        DSButton,
        "primary-height-26",
        DSStoryState.DEFAULT,
        _build(DSButtonType.PRIMARY, height=26),
        _SIZE,
    ),
    DSStory(
        DSButton,
        "primary-height-36",
        DSStoryState.DEFAULT,
        _build(DSButtonType.PRIMARY, height=36),
        _SIZE,
    ),
    DSStory(
        DSButton,
        "icon-height-36",
        DSStoryState.DEFAULT,
        _build(DSButtonType.ICON, height=36),
        _ICON_SIZE,
    ),
    DSStory(
        DSButton,
        "primary-auto-width",
        DSStoryState.DEFAULT,
        _build(DSButtonType.PRIMARY, text="OK", width_mode=DSButtonWidth.AUTO),
        _SIZE,
    ),
    DSStory(
        DSButton,
        "primary-elided-text",
        DSStoryState.DEFAULT,
        _build_constrained(120),
        _SIZE,
    ),
    DSStory(
        DSButton,
        "primary-with-icon",
        DSStoryState.DEFAULT,
        _build(DSButtonType.PRIMARY, image=DSImage.from_icon(DSIcon.SAVE)),
        _SIZE,
    ),
    DSStory(
        DSButton,
        "primary-accent-palette",
        DSStoryState.DEFAULT,
        _accent_palette,
        _SIZE,
    ),
]

MOTION = [
    DSMotionStory(
        DSButton,
        button_type.name.lower(),
        DSStoryState.LOADING,
        _build(button_type, DSButtonState.LOADING),
        _ICON_SIZE if button_type is DSButtonType.ICON else _SIZE,
        duration_ms=800,
    )
    for button_type in DSButtonType
]

PENDING = [
    DSPendingStory(DSButton, "all", state, "no visual of its own outside the text type")
    for state in (DSStoryState.PRESSED, DSStoryState.FOCUS)
]
