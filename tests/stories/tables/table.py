"""Stories of DSTable (components/tables/table.py)."""

from PyQt6.QtCore import QPoint, QSize, Qt

from mc_designsystem.components import (
    DSCellKind,
    DSTable,
    DSTableBadge,
    DSTableColumn,
)
from mc_designsystem.tokens import DSStatusType
from tests.support.interactions import hover
from tests.support.story import DSPendingStory, DSStory, DSStoryState

COMPONENT = DSTable
DECLARED_STATES = frozenset(
    {
        DSStoryState.FILLED,
        DSStoryState.EMPTY,
        DSStoryState.DEFAULT,
        DSStoryState.HOVER,
        DSStoryState.FOCUS,
        DSStoryState.PRESSED,
    }
)
_SIZE = QSize(500, 230)
_ROWS = [
    ["Maria Cacau", "ORD-0001", "128.50", DSTableBadge("Pago", DSStatusType.SUCCESS)],
    ["João Silva", "ORD-0002", "64.00", DSTableBadge("Pendente", DSStatusType.WARNING)],
    ["Ana Souza", "ORD-0003", "212.90", DSTableBadge("Atrasado", DSStatusType.ERROR)],
]


def _columns() -> list[DSTableColumn]:
    return [
        DSTableColumn("Cliente", DSCellKind.TEXT, width=120),
        DSTableColumn("Pedido", DSCellKind.MONO, width=120),
        DSTableColumn(
            "Total", DSCellKind.NUMBER, align=Qt.AlignmentFlag.AlignRight, width=100
        ),
        DSTableColumn("Status", DSCellKind.BADGE, width=110),
    ]


def _table(rows=_ROWS) -> DSTable:
    table = DSTable(_columns())
    table.set_rows(rows)
    table.setFixedWidth(460)
    return table


def _row_highlight() -> DSTable:
    table = _table()
    table.set_row_highlight(1, DSStatusType.WARNING)
    return table


def _column_highlight() -> DSTable:
    table = _table()
    table.set_column_highlight(2, DSStatusType.SUCCESS)
    return table


def _hover_second_row(widget: DSTable) -> None:
    view = widget._view
    row_center = view.visualRect(view.model().index(1, 0)).center()
    hover(view.viewport(), QPoint(row_center.x(), row_center.y()))


STORIES = [
    DSStory(DSTable, "kinds", DSStoryState.FILLED, _table, _SIZE),
    DSStory(DSTable, "kinds", DSStoryState.EMPTY, lambda: _table([]), _SIZE),
    DSStory(DSTable, "row-highlight", DSStoryState.DEFAULT, _row_highlight, _SIZE),
    DSStory(
        DSTable, "column-highlight", DSStoryState.DEFAULT, _column_highlight, _SIZE
    ),
    DSStory(
        DSTable, "kinds", DSStoryState.HOVER, _table, _SIZE, interact=_hover_second_row
    ),
]

PENDING = [
    DSPendingStory(DSTable, "row", DSStoryState.FOCUS, "no visual in the component"),
    DSPendingStory(DSTable, "row", DSStoryState.PRESSED, "no visual in the component"),
]
