"""Medidas e funções puras compartilhadas pelas partes da tabela."""

import math

from PyQt6.QtCore import QRect, Qt
from PyQt6.QtGui import QFont, QFontMetrics, QFontMetricsF
from PyQt6.QtWidgets import QWidget

from mc_designsystem.tokens import LAYOUT, DSLabelStyle, DSPalette, DSTextStyle

from ..types import DSTableBadge, DSTableCell, DSTableColumn

CELL_PADDING_V = LAYOUT.space8 + 1  # 9px do moodboard, fora da escala de 4pt
CELL_PADDING_H = LAYOUT.space12 + 1  # 13px do moodboard, fora da escala de 4pt
CELL_PADDING_FIRST = LAYOUT.space16
ROW_BORDER = 1
HEADER_BORDER = 1
FOOTER_BORDER = 2

HEADER_STYLE = DSLabelStyle.overline_sm.text_style
BODY_STYLE = DSLabelStyle.body.text_style

ALIGN_V = Qt.AlignmentFlag.AlignVCenter
WRAP = Qt.TextFlag.TextWordWrap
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


def row_height() -> int:
    """Altura padrão de uma linha da tabela."""
    return line_height(BODY_STYLE.token.to_qfont()) + 2 * CELL_PADDING_V + ROW_BORDER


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


def as_badge(value) -> DSTableBadge | None:
    """O valor, se for um badge, ou `None`."""
    if isinstance(value, DSTableBadge):
        return value
    return None


def column_style(column: DSTableColumn) -> DSLabelStyle:
    """Estilo de texto da coluna, ou o padrão do tipo dela."""
    return column.style or column.kind.label_style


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


def wrapped_height(font: QFont, text: str, width: int) -> int:
    """Altura do texto quebrado em `width`."""
    # Mesmas flags do drawText do delegate: medir com outras quebraria o texto em linhas diferentes das pintadas.
    return (
        QFontMetrics(font)
        .boundingRect(QRect(0, 0, max(width, 1), 100000), int(WRAP), text)
        .height()
    )


def text_width(font: QFont, text: str) -> int:
    """Largura do texto numa linha só."""
    # Arredonda para cima: o elide do Qt compara com o avanço fracionário, e truncar cortaria o último px.
    return math.ceil(QFontMetricsF(font).horizontalAdvance(text))
