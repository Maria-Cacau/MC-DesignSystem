"""Medidas e funções puras compartilhadas pelas partes da tabela."""

import math
from collections.abc import Iterable

from PyQt6.QtCore import QRect, Qt
from PyQt6.QtGui import QFont, QFontMetrics, QFontMetricsF, QPainter
from PyQt6.QtWidgets import QWidget

from mc_designsystem.tokens import LAYOUT, DSLabelStyle, DSPalette, DSTextStyle

from ..cell import DSBadgeCell, DSCell, DSTextCell
from ..types import DSCellKind, DSTableBadge, DSTableCell, DSTableColumn

CELL_PADDING_V = LAYOUT.space8 + 1  # 9px do moodboard, fora da escala de 4pt
CELL_PADDING_H = LAYOUT.space12 + 1  # 13px do moodboard, fora da escala de 4pt
CELL_PADDING_FIRST = LAYOUT.space16
ROW_BORDER = 1
CELL_EXTRA_V = 2 * CELL_PADDING_V + ROW_BORDER
HEADER_BORDER = 1
FOOTER_BORDER = 2

HEADER_STYLE = DSLabelStyle.overline_sm.text_style
BODY_STYLE = DSLabelStyle.body.text_style

ALIGN_V = Qt.AlignmentFlag.AlignVCenter
ALIGN_H_MASK = Qt.AlignmentFlag.AlignHorizontal_Mask


def header_font() -> QFont:
    """Fonte do título das colunas."""
    # Cabeçalho da tabela em Bold (700), sem alterar o token overline_sm compartilhado.
    font = HEADER_STYLE.token.to_qfont()
    font.setWeight(QFont.Weight.Bold)
    return font


def pad_left(column: int) -> int:
    """Padding esquerdo da célula; a primeira coluna tem um maior."""
    return CELL_PADDING_FIRST if column == 0 else CELL_PADDING_H


def line_height(font: QFont) -> int:
    """Altura de uma linha de texto na fonte."""
    return QFontMetrics(font).height()


def row_height(cells: Iterable[DSCell | None] = ()) -> int:
    """Altura padrão de uma linha: a de uma linha de texto ou a da célula mais alta."""
    content = line_height(BODY_STYLE.token.to_qfont())
    heights = (cell.height for cell in cells if cell is not None)
    return max(content, *(h for h in heights if h is not None), 0) + CELL_EXTRA_V


def header_height() -> int:
    """Altura do cabeçalho de colunas."""
    return line_height(header_font()) + 2 * CELL_PADDING_V + HEADER_BORDER


def cell_text(value) -> str:
    """Texto da célula, qualquer que seja o tipo do valor."""
    if isinstance(value, QWidget):
        return value.accessibleName()
    if isinstance(value, (DSTableBadge, DSTableCell)):
        return value.text or ""
    return "" if value is None else str(value)


def column_style(column: DSTableColumn) -> DSLabelStyle:
    """Estilo de texto da coluna, ou o padrão do tipo dela."""
    return column.style or column.kind.label_style


def column_cell(column: DSTableColumn) -> DSCell | None:
    """Célula que desenha a coluna; `None` na coluna WIDGET, que recebe widgets prontos."""
    if column.cell is not None:
        return column.cell
    match column.kind:
        case DSCellKind.WIDGET:
            return None
        case DSCellKind.BADGE:
            return DSBadgeCell()
        case _:
            return DSTextCell(column_style(column), wrap=column.wrap)


def column_key(column: DSTableColumn, position: int):
    """Chave da coluna; sem `key`, a posição."""
    return position if column.key is None else column.key


def text_color(palette: DSPalette, style: DSTextStyle):
    """Cor do estilo de texto na paleta."""
    return palette.color(style.role)


def band_style(column: DSTableColumn, value):
    """Estilo de texto de uma célula de faixa."""
    # Estilo do consumidor (DSTableCell) ou, por padrão, o da própria coluna, como no corpo.
    style = (
        value.style
        if isinstance(value, DSTableCell) and value.style
        else column_style(column)
    )
    return style.text_style


def text_width(font: QFont, text: str) -> int:
    """Largura do texto numa linha só."""
    # Arredonda para cima: o elide do Qt compara com o avanço fracionário, e truncar cortaria o último px.
    return math.ceil(QFontMetricsF(font).horizontalAdvance(text))


def paint_column_title(
    painter: QPainter,
    rect: QRect,
    position: int,
    column: DSTableColumn,
    palette: DSPalette,
) -> None:
    """Título de uma coluna, com o fundo e a borda inferior do cabeçalho."""
    painter.fillRect(rect, palette.surface_subtle)
    painter.fillRect(
        QRect(
            rect.left(), rect.bottom() - HEADER_BORDER + 1, rect.width(), HEADER_BORDER
        ),
        palette.border,
    )
    box = rect.adjusted(pad_left(position), 0, -CELL_PADDING_H, -HEADER_BORDER)
    title = column.title.upper() if HEADER_STYLE.uppercase else column.title
    font = header_font()
    painter.setFont(font)
    painter.setPen(text_color(palette, HEADER_STYLE))
    painter.drawText(
        box,
        int(column.align | ALIGN_V),
        QFontMetrics(font).elidedText(title, Qt.TextElideMode.ElideRight, box.width()),
    )
