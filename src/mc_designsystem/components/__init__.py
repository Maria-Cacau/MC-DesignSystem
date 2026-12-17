"""Componentes do design system, reexportados para uso direto."""

from .avatars import DSAvatar, DSAvatarProfile
from .badges import DSBadge, DSBadgeSize
from .buttons import (
    DSButton,
    DSButtonBase,
    DSButtonState,
    DSButtonType,
    DSButtonVisualState,
    DSButtonWidth,
)
from .cards import DSStatCard
from .charts import DSBarChart, DSBarChartItem, DSBarChartStyle
from .containers import DSContainer, DSContainerStyle
from .details import DSDetailList, DSDetailRow
from .dialogs import (
    DSDialog,
    DSDialogAction,
    DSDialogActionRole,
    DSDialogModel,
)
from .feedback import DSEmptyState, DSNotice
from .headers import DSSectionHeader
from .icons import DSIconLabel
from .images import DSImage, DSImageable
from .indicators import DSCircle, DSProgressBar
from .inputs import (
    DSAreaInput,
    DSCheckbox,
    DSDateInput,
    DSInputBase,
    DSInputGroup,
    DSInputType,
    DSSelectInput,
    DSTextInput,
)
from .label import DSLabel
from .navigation import DSNavGroup, DSNavItem, DSSidebar
from .palette import DSPalette, DSPaletteable
from .roundable import DSRoundable
from .scroll import DSScrollArea, DSScrollBar, ds_scrollbar_setup, ds_scrollbar_style
from .selectors import DSSegmented, DSSelectorBase, DSTabs
from .status_bar import DSStatusBar
from .tables import (
    DSBadgeCell,
    DSCell,
    DSCellKind,
    DSCellOption,
    DSSectionCell,
    DSTable,
    DSTableBadge,
    DSTableBand,
    DSTableCell,
    DSTableColumn,
    DSTableRow,
    DSTableSection,
    DSTextCell,
)
from .types import DSOption, DSSizeMode
