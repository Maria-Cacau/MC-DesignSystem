"""Faixas de cabeçalho agrupador, rodapé e widgets livres da tabela."""

from PyQt6.QtCore import QRect, Qt
from PyQt6.QtGui import QFontMetrics, QPainter
from PyQt6.QtWidgets import QFrame, QHBoxLayout, QWidget

from mc_designsystem.helpers import DSStyleRole, ds_set_style_role, ds_style_selector
from mc_designsystem.tokens import DSLabelStyle, DSPalette, DSPaletteRole, qss_color

from ..types import DSTableColumn
from .metrics import (
    ALIGN_H_MASK,
    ALIGN_V,
    CELL_PADDING_H,
    CELL_PADDING_V,
    band_style,
    cell_text,
    line_height,
    pad_left,
    text_color,
)

_BAND_HEIGHT_STYLE = DSLabelStyle.body_strong.text_style


class _DSBand(QWidget):
    """Faixa alinhada às colunas (cabeçalho agrupador ou rodapé), pintada à mão a partir das larguras da tabela."""

    def __init__(
        self,
        columns: list[DSTableColumn],
        palette: DSPalette,
        border_top: int,
        border_bottom: int,
        border_role: DSPaletteRole,
    ) -> None:
        super().__init__()
        self.palette = palette
        self._columns = columns
        self._widths: list[int] = []
        self._cells: tuple | None = None
        self._border_top = border_top
        self._border_bottom = border_bottom
        self._border_role = border_role
        self.setFixedHeight(
            line_height(_BAND_HEIGHT_STYLE.token.to_qfont())
            + 2 * CELL_PADDING_V
            + border_top
            + border_bottom
        )
        self.setVisible(False)

    @property
    def cells(self) -> tuple | None:
        return self._cells

    def set_cells(self, cells: tuple | None) -> None:
        self._cells = None if cells is None else tuple(cells)
        self.setVisible(cells is not None)
        self.update()

    def set_widths(self, widths: list[int]) -> None:
        self._widths = widths
        self.update()

    def paintEvent(self, event) -> None:  # noqa: ARG002  # assinatura do Qt
        painter = QPainter(self)
        border = self.palette.color(self._border_role)
        painter.fillRect(self.rect(), self.palette.surface_subtle)
        if self._border_top:
            painter.fillRect(QRect(0, 0, self.width(), self._border_top), border)
        if self._border_bottom:
            painter.fillRect(
                QRect(
                    0,
                    self.height() - self._border_bottom,
                    self.width(),
                    self._border_bottom,
                ),
                border,
            )
        if self._cells:
            self._paint_cells(painter)

    def _paint_cells(self, painter: QPainter) -> None:
        left = 0
        body_height = self.height() - self._border_top - self._border_bottom
        for i, width in enumerate(self._widths[: len(self._cells)]):
            text = cell_text(self._cells[i])
            if text:
                span = width
                # Texto alinhado à esquerda invade as células vazias seguintes (equivale ao colspan do moodboard).
                if (
                    not (self._columns[i].align & ALIGN_H_MASK)
                    & Qt.AlignmentFlag.AlignRight
                ):
                    j = i + 1
                    while (
                        j < len(self._widths)
                        and j < len(self._cells)
                        and not cell_text(self._cells[j])
                    ):
                        span += self._widths[j]
                        j += 1
                style = band_style(self._columns[i], self._cells[i])
                font, color = style.token.to_qfont(), text_color(self.palette, style)
                if style.uppercase:
                    text = text.upper()
                rect = QRect(
                    left + pad_left(i),
                    self._border_top,
                    span - pad_left(i) - CELL_PADDING_H,
                    body_height,
                )
                painter.setFont(font)
                painter.setPen(color)
                painter.drawText(
                    rect,
                    int(self._columns[i].align | ALIGN_V),
                    QFontMetrics(font).elidedText(
                        text, Qt.TextElideMode.ElideRight, rect.width()
                    ),
                )
            left += width


class _DSSlot(QFrame):
    """Moldura de um widget livre (faixa acima ou abaixo da tabela) com o separador voltado para a tabela."""

    def __init__(self, role: DSStyleRole, border_side: str, palette: DSPalette) -> None:
        super().__init__()
        self._role = role
        self._border_side = border_side
        ds_set_style_role(self, role)
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        self.apply_palette(palette)
        self._layout = QHBoxLayout(self)
        self._layout.setContentsMargins(0, 0, 0, 0)
        self._widget: QWidget | None = None
        self.setVisible(False)

    def apply_palette(self, palette: DSPalette) -> None:
        self.setStyleSheet(
            f"{ds_style_selector(self._role)} {{ border: none; {self._border_side}: 1px solid {qss_color(palette.border_subtle)}; }}"
        )

    @property
    def widget(self) -> QWidget | None:
        return self._widget

    def set_widget(self, widget: QWidget | None) -> None:
        if self._widget is not None:
            self._layout.removeWidget(self._widget)
            self._widget.setParent(None)
        self._widget = widget
        if widget is not None:
            self._layout.addWidget(widget)
        self.setVisible(widget is not None)
