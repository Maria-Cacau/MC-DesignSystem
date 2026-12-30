"""One minimal, identified instance of every concrete public component, for the identifier scenarios."""

from collections.abc import Callable

from PyQt6.QtCore import Qt
from PyQt6.QtGui import QColor
from PyQt6.QtWidgets import QLabel, QWidget

from mc_designsystem.components import (
    DSAreaInput,
    DSAvatar,
    DSAvatarProfile,
    DSBadge,
    DSBarChart,
    DSBarChartItem,
    DSButton,
    DSCellKind,
    DSCheckbox,
    DSCircle,
    DSCollapsibleCard,
    DSContainer,
    DSDateInput,
    DSDetailList,
    DSDetailRow,
    DSDialog,
    DSDialogAction,
    DSDialogActionRole,
    DSDialogModel,
    DSEmptyState,
    DSIconLabel,
    DSImage,
    DSInputGroup,
    DSLabel,
    DSLoading,
    DSNavGroup,
    DSNavItem,
    DSNotice,
    DSOption,
    DSProgressBar,
    DSScrollArea,
    DSScrollBar,
    DSSectionHeader,
    DSSegmented,
    DSSelectInput,
    DSSidebar,
    DSStatCard,
    DSStatusBar,
    DSTable,
    DSTableColumn,
    DSTabs,
    DSTextInput,
)
from mc_designsystem.tokens import DSIcon, DSIconSize
from tests.support.images import loading_animation
from tests.support.options import A, B, C

ICON = DSImage.from_icon(DSIcon.CHECK)

TABLE_COLUMNS = [
    DSTableColumn("Order", key="order"),
    DSTableColumn("Actions", DSCellKind.WIDGET, key="actions"),
]


def table_rows() -> list[tuple[str, QLabel]]:
    """New rows with a widget per row: the table owns the widgets it receives."""
    return [("#1", QLabel("Paid")), ("#2", QLabel("Late"))]


def identified_table(identifier: str) -> DSTable:
    """A table with a widget column, both band rows and both custom slots filled."""
    result = DSTable(TABLE_COLUMNS, identifier=identifier)
    result.set_rows(table_rows())
    result.header_row = ("Group", "")
    result.footer_row = ("Total", "2")
    result.custom_header = QLabel("Above")
    result.custom_footer = QLabel("Below")
    return result


def identified_dialog(identifier: str) -> DSDialog:
    """A dialog with title, message, detail and one action per role."""
    return DSDialog(
        title="Delete",
        model=DSDialogModel("Delete?", "It cannot be undone.", detail="Orders stay."),
        actions=[
            DSDialogAction("Delete", DSDialogActionRole.PRIMARY),
            DSDialogAction("Cancel", DSDialogActionRole.CANCEL),
        ],
        identifier=identifier,
    )


FACTORIES: dict[type[QWidget], Callable[[str], QWidget]] = {
    DSAreaInput: lambda i: DSAreaInput("Notes", identifier=i),
    DSAvatar: lambda i: DSAvatar(name="Maria Cacau", identifier=i),
    DSAvatarProfile: lambda i: DSAvatarProfile("Maria", "Admin", identifier=i),
    DSBadge: lambda i: DSBadge("New", identifier=i),
    DSBarChart: lambda i: DSBarChart(
        [DSBarChartItem("A", 2), DSBarChartItem("B", 1)], identifier=i
    ),
    DSButton: lambda i: DSButton("Save", identifier=i),
    DSCheckbox: lambda i: DSCheckbox([A, B], identifier=i),
    DSCircle: lambda i: DSCircle(8, QColor("red"), identifier=i),
    DSProgressBar: lambda i: DSProgressBar(35, identifier=i),
    DSDetailList: lambda i: DSDetailList([DSDetailRow("A", "1")], identifier=i),
    DSContainer: lambda i: DSContainer(identifier=i),
    DSCollapsibleCard: lambda i: DSCollapsibleCard(
        "Client", QLabel("Name"), identifier=i
    ),
    DSScrollArea: lambda i: DSScrollArea(QWidget(), identifier=i),
    DSScrollBar: lambda i: DSScrollBar(Qt.Orientation.Vertical, identifier=i),
    DSDateInput: lambda i: DSDateInput("Date", identifier=i),
    DSDialog: identified_dialog,
    DSEmptyState: lambda i: DSEmptyState("Empty", "Nothing here", identifier=i),
    DSIconLabel: lambda i: DSIconLabel(
        DSIcon.CHECK, DSIconSize.MD, QColor("black"), identifier=i
    ),
    DSInputGroup: lambda i: DSInputGroup(
        [DSTextInput("Name")], [DSButton("Go")], identifier=i
    ),
    DSLabel: lambda i: DSLabel("Hello", identifier=i),
    DSLoading: lambda i: DSLoading(loading_animation(), text="Wait", identifier=i),
    DSNotice: lambda i: DSNotice(
        "Saved", image=ICON, trailing=QLabel("Go"), identifier=i
    ),
    DSSectionHeader: lambda i: DSSectionHeader("Orders", identifier=i),
    DSSegmented: lambda i: DSSegmented([A, B, C], identifier=i),
    DSSelectInput: lambda i: DSSelectInput(
        [DSOption("sp", "São Paulo"), DSOption("rj", "Rio")], "State", identifier=i
    ),
    DSSidebar: lambda i: DSSidebar(
        groups=[DSNavGroup("Menu", [DSNavItem("orders", "Orders")])], identifier=i
    ),
    DSStatCard: lambda i: DSStatCard("Orders", "12", subtitle="today", identifier=i),
    DSStatusBar: lambda i: DSStatusBar("Online", trailing="v1", identifier=i),
    DSTable: identified_table,
    DSTabs: lambda i: DSTabs([A, B, C], identifier=i),
    DSTextInput: lambda i: DSTextInput("Name", identifier=i),
}
