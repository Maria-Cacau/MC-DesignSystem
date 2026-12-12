"""Gráfico de barras horizontais, uma linha por item."""

from collections.abc import Iterable
from typing import override

from PyQt6.QtCore import QRect, QRectF, QSize, Qt
from PyQt6.QtGui import QColor, QFontMetrics, QPainter
from PyQt6.QtWidgets import QSizePolicy, QWidget

from mc_designsystem.helpers import DSIdentifiable
from mc_designsystem.tokens import DSLabelStyle, DSPalette, DSPaletteRole, with_alpha

from ..palette import DSPaletteable
from .types import DSBarChartItem, DSBarChartStyle

_DIMMED_ALPHA = 0.7
_MIN_TRACK_WIDTH = 120
_ALIGN_LEFT = Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter
_ALIGN_RIGHT = Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter


class DSBarChart(DSPaletteable, DSIdentifiable, QWidget):
    """Gráfico de barras horizontais: rótulo à esquerda, barra proporcional ao maior valor e valor à direita.

    O rótulo que não cabe na coluna é truncado com "…". Sem `color`, a barra usa `palette.fill`.
    `label_style` e `value_style` trocam a fonte do rótulo e do valor; sem eles, vale a do `style`.
    Com `highlight_max`, as barras abaixo do maior valor ficam com transparência. A altura cresce
    com o número de itens e uma lista vazia não ocupa espaço; a rolagem é de quem consome
    (`DSScrollArea`). `row_rect` devolve o retângulo de cada linha, para localizá-la em testes.

    ```python
    chart = DSBarChart(
        [DSBarChartItem("Motoboy", 3), DSBarChartItem("SEDEX PLP", 1)],
        style=DSBarChartStyle.ROUNDED,
        highlight_max=True,
    )
    ```
    """

    def __init__(
        self,
        items: Iterable[DSBarChartItem] = (),
        *,
        color: QColor | None = None,
        style: DSBarChartStyle = DSBarChartStyle.ROUNDED,
        highlight_max: bool = False,
        label_style: DSLabelStyle | None = None,
        value_style: DSLabelStyle | None = None,
        palette: DSPalette | None = None,
        parent=None,
        identifier: str | None = None,
    ) -> None:
        super().__init__(parent)
        self._setup_palette(palette)
        self._items = tuple(items)
        self._explicit_color = color
        self._style = style
        self._highlight_max = highlight_max
        self._label_style = label_style
        self._value_style = value_style
        self.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        self._init_identifier(identifier)

    # ── API pública ──────────────────────────────────────────────────────────

    @property
    def items(self) -> tuple[DSBarChartItem, ...]:
        """Itens exibidos, na ordem das linhas."""
        return self._items

    def set_items(self, items: Iterable[DSBarChartItem]) -> None:
        """Substitui os itens e recalcula a altura."""
        self._items = tuple(items)
        self.updateGeometry()
        self.update()

    @property
    def color(self) -> QColor:
        """Cor das barras: a explícita ou, na falta dela, `palette.fill`."""
        return self._explicit_color or self.palette.fill

    @color.setter
    def color(self, color: QColor | None) -> None:
        self._explicit_color = color
        self.update()

    @property
    def style(self) -> DSBarChartStyle:
        """Estilo das barras."""
        return self._style

    @style.setter
    def style(self, style: DSBarChartStyle) -> None:
        self._style = style
        self.updateGeometry()
        self.update()

    @property
    def highlight_max(self) -> bool:
        """Se as barras abaixo do maior valor aparecem com transparência."""
        return self._highlight_max

    @highlight_max.setter
    def highlight_max(self, highlight: bool) -> None:
        self._highlight_max = highlight
        self.update()

    @property
    def label_style(self) -> DSLabelStyle:
        """Fonte do rótulo: a explícita ou a do `style`."""
        return self._label_style or self._style.value.label_style

    @label_style.setter
    def label_style(self, style: DSLabelStyle | None) -> None:
        self._label_style = style
        self.updateGeometry()
        self.update()

    @property
    def value_style(self) -> DSLabelStyle:
        """Fonte do valor: a explícita ou a do `style`."""
        return self._value_style or self._style.value.value_style

    @value_style.setter
    def value_style(self, style: DSLabelStyle | None) -> None:
        self._value_style = style
        self.update()

    def row_rect(self, index: int) -> QRect:
        """Retângulo da linha `index` (posição, a partir de 0), nas coordenadas do widget.

        Índice fora da lista levanta `ValueError`.
        """
        if not 0 <= index < len(self._items):
            raise ValueError(f"Unknown row: {index!r}")
        geometry = self._style.value
        row_height = self._row_height()
        top = index * (row_height + geometry.row_gap)
        return QRect(0, top, self.width(), row_height)

    @override
    def sizeHint(self) -> QSize:
        geometry = self._style.value
        width = (
            geometry.label_width
            + geometry.value_width
            + 2 * geometry.column_gap
            + _MIN_TRACK_WIDTH
        )
        return QSize(width, self._total_height())

    @override
    def minimumSizeHint(self) -> QSize:
        return self.sizeHint()

    @override
    def paintEvent(self, event) -> None:
        if not self._items:
            return
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        geometry = self._style.value
        label_font = self.label_style.text_style.to_qfont()
        value_font = self.value_style.text_style.to_qfont()
        label_metrics = QFontMetrics(label_font)
        maximum = max(item.value for item in self._items)
        bar_color = self.color
        dimmed_color = with_alpha(bar_color, _DIMMED_ALPHA)
        track_color = self.palette.color(geometry.track_role)
        text_color = self.palette.color(DSPaletteRole.TEXT)

        label_right = geometry.label_width
        track_left = label_right + geometry.column_gap
        track_right = self.width() - geometry.value_width - geometry.column_gap
        track_width = max(track_right - track_left, 0)

        for index, item in enumerate(self._items):
            row = self.row_rect(index)
            painter.setPen(text_color)
            painter.setFont(label_font)
            painter.drawText(
                QRect(0, row.top(), label_right, row.height()),
                int(_ALIGN_LEFT),
                label_metrics.elidedText(
                    item.label, Qt.TextElideMode.ElideRight, label_right
                ),
            )
            painter.setFont(value_font)
            painter.drawText(
                QRect(
                    track_right + geometry.column_gap,
                    row.top(),
                    geometry.value_width,
                    row.height(),
                ),
                int(_ALIGN_RIGHT),
                item.display_text,
            )

            bar_top = row.top() + (row.height() - geometry.bar_height) / 2
            painter.setPen(Qt.PenStyle.NoPen)
            painter.setBrush(track_color)
            painter.drawRoundedRect(
                QRectF(track_left, bar_top, track_width, geometry.bar_height),
                self._style.radius,
                self._style.radius,
            )
            fill_width = (
                track_width * max(item.value, 0) / maximum if maximum > 0 else 0
            )
            if fill_width <= 0:
                continue
            is_max = item.value >= maximum
            painter.setBrush(
                dimmed_color if self._highlight_max and not is_max else bar_color
            )
            painter.drawRoundedRect(
                QRectF(track_left, bar_top, fill_width, geometry.bar_height),
                self._style.radius,
                self._style.radius,
            )

    # ── Interno ──────────────────────────────────────────────────────────────

    def _apply_palette(self) -> None:
        self.update()

    def _row_height(self) -> int:
        geometry = self._style.value
        font_height = QFontMetrics(self.label_style.text_style.to_qfont()).height()
        return max(geometry.row_height, font_height)

    def _total_height(self) -> int:
        count = len(self._items)
        if count == 0:
            return 0
        return count * self._row_height() + (count - 1) * self._style.value.row_gap
