"""Stories of DSTable (components/tables/table.py)."""

from PyQt6.QtCore import QPoint, QSize, Qt
from PyQt6.QtWidgets import QHBoxLayout, QWidget

from mc_designsystem.components import (
    DSButton,
    DSButtonType,
    DSButtonWidth,
    DSCellKind,
    DSTable,
    DSTableBadge,
    DSTableColumn,
)
from mc_designsystem.tokens import DSLabelStyle, DSStatusType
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
_SIZE = QSize(560, 230)
_ROWS = [
    ["Maria Cacau", "ORD-0001", "128.50", DSTableBadge("Pago", DSStatusType.SUCCESS)],
    ["João Silva", "ORD-0002", "64.00", DSTableBadge("Pendente", DSStatusType.WARNING)],
    ["Ana Souza", "ORD-0003", "212.90", DSTableBadge("Atrasado", DSStatusType.ERROR)],
]


def _columns() -> list[DSTableColumn]:
    return [
        DSTableColumn("Cliente", DSCellKind.TEXT, width=150),
        DSTableColumn("Pedido", DSCellKind.MONO, width=120),
        DSTableColumn(
            "Total", DSCellKind.NUMBER, align=Qt.AlignmentFlag.AlignRight, width=100
        ),
        DSTableColumn("Status", DSCellKind.BADGE, width=130),
    ]


def _actions_cell() -> QWidget:
    cell = QWidget()
    layout = QHBoxLayout(cell)
    layout.setContentsMargins(0, 0, 0, 0)
    layout.setSpacing(8)
    for text, button_type, enabled in (
        ("Usar", DSButtonType.SECONDARY, False),
        ("Renomear", DSButtonType.SECONDARY, True),
        ("Remover", DSButtonType.DESTRUCTIVE, True),
    ):
        button = DSButton(text, button_type, DSButtonWidth.AUTO, height=26)
        if not enabled:
            button.setEnabled(False)
        layout.addWidget(button)
    return cell


def _widget_cells() -> DSTable:
    table = DSTable(
        [
            DSTableColumn("Cliente", DSCellKind.TEXT, width=130),
            DSTableColumn("Pedido", DSCellKind.MONO, width=120),
            DSTableColumn("Ações", DSCellKind.WIDGET),
        ]
    )
    table.set_rows([[*row[:2], _actions_cell()] for row in _ROWS])
    table.setFixedWidth(580)
    return table


def _column_style() -> DSTable:
    table = DSTable(
        [
            DSTableColumn(
                "Cliente",
                DSCellKind.TEXT,
                width=150,
                style=DSLabelStyle.body_strong,
            ),
            *_columns()[1:],
        ]
    )
    table.set_rows(_ROWS)
    table.setFixedWidth(520)
    return table


def _table(rows=_ROWS) -> DSTable:
    table = DSTable(_columns())
    table.set_rows(rows)
    table.setFixedWidth(520)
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
        DSTable, "widget-cells", DSStoryState.FILLED, _widget_cells, QSize(600, 230)
    ),
    DSStory(DSTable, "column-style", DSStoryState.FILLED, _column_style, _SIZE),
    DSStory(
        DSTable, "kinds", DSStoryState.HOVER, _table, _SIZE, interact=_hover_second_row
    ),
]

PENDING = [
    DSPendingStory(DSTable, "row", DSStoryState.FOCUS, "no visual in the component"),
    DSPendingStory(DSTable, "row", DSStoryState.PRESSED, "no visual in the component"),
]
