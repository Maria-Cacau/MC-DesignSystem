"""Escolhe o desenho das células de uma coluna."""

from ..types import DSCellKind, DSTableColumn
from .metrics import column_style
from .painted_cells import DSBadgeCell, DSCell, DSTextCell
from .view_cells import _DSViewPainter


def column_cell(column: DSTableColumn) -> DSCell | None:
    """Célula que desenha a coluna; `None` na coluna WIDGET, que recebe widgets prontos."""
    if column.cell is not None:
        return _DSViewPainter(column.cell)
    match column.kind:
        case DSCellKind.WIDGET:
            return None
        case DSCellKind.BADGE:
            return DSBadgeCell()
        case _:
            return DSTextCell(column_style(column), wrap=column.wrap)
