"""Every story of the design system, gathered in one place by explicit import."""

from tests.stories.avatars import avatar, avatar_profile
from tests.stories.badges import badge
from tests.stories.buttons import button
from tests.stories.cards import collapsible_card, stat_card
from tests.stories.charts import bar_chart
from tests.stories.containers import container
from tests.stories.details import detail_list
from tests.stories.dialogs import dialog
from tests.stories.feedback import empty_state, loading, notice
from tests.stories.headers import section_header
from tests.stories.icons import icon_label
from tests.stories.indicators import circle, progress_bar
from tests.stories.inputs import (
    area_input,
    checkbox,
    date_input,
    input_group,
    select_input,
    text_input,
)
from tests.stories.label import label
from tests.stories.navigation import sidebar
from tests.stories.scroll import scroll_area, scroll_bar
from tests.stories.selectors import segmented, tabs
from tests.stories.status_bar import status_bar
from tests.stories.tables import table

MODULES = (
    avatar,
    avatar_profile,
    badge,
    button,
    stat_card,
    collapsible_card,
    bar_chart,
    container,
    detail_list,
    dialog,
    empty_state,
    loading,
    notice,
    section_header,
    icon_label,
    circle,
    progress_bar,
    text_input,
    area_input,
    date_input,
    select_input,
    checkbox,
    input_group,
    label,
    scroll_area,
    scroll_bar,
    sidebar,
    segmented,
    tabs,
    status_bar,
    table,
)

REGISTRY = tuple(story for module in MODULES for story in module.STORIES)
MOTION = tuple(story for module in MODULES for story in getattr(module, "MOTION", ()))
PENDING = tuple(item for module in MODULES for item in module.PENDING)
