"""Story contract of the visual snapshot tests: what a story is and how it is identified."""

import re
from collections.abc import Callable
from dataclasses import dataclass
from enum import Enum

from PyQt6.QtCore import QSize
from PyQt6.QtWidgets import QWidget


class DSStoryState(Enum):
    DEFAULT = "default"
    HOVER = "hover"
    FOCUS = "focus"
    PRESSED = "pressed"
    DISABLED = "disabled"
    LOADING = "loading"
    ERROR = "error"
    SELECTED = "selected"
    EMPTY = "empty"
    FILLED = "filled"


def component_slug(component: type[QWidget]) -> str:
    """`DSStatCard` -> `ds_stat_card`: folder of the component's baselines."""
    name = component.__name__.removeprefix("DS")
    return "ds_" + re.sub(r"(?<!^)(?=[A-Z])", "_", name).lower()


@dataclass(frozen=True)
class DSStory:
    """One rendered configuration of a component.

    Static states (disabled, error, filled...) are configured in `build`; interactive ones
    (hover, focus) in `interact`, because they only work once the widget is shown.
    """

    component: type[QWidget]
    variant: str
    state: DSStoryState
    build: Callable[[], QWidget]
    size: QSize
    interact: Callable[[QWidget], None] | None = None
    dark: bool = False

    @property
    def id(self) -> str:
        return f"{component_slug(self.component)}/{self.variant}-{self.state.value}"


@dataclass(frozen=True)
class DSMotionStory(DSStory):
    """A story that moves: recorded for the docs site, where it takes the place of its still.

    It lasts `duration_ms` and repeats, so it has to end as it began. `actions` run at their time.
    """

    duration_ms: int = 1000
    actions: tuple[tuple[int, Callable[[QWidget], None]], ...] = ()


@dataclass(frozen=True)
class DSPendingStory:
    """A story that is known to be missing, with the reason it is not rendered yet."""

    component: type[QWidget]
    variant: str
    state: DSStoryState
    reason: str

    @property
    def id(self) -> str:
        return f"{component_slug(self.component)}/{self.variant}-{self.state.value}"
