"""Gráfico de barras horizontais, uma linha por item."""

from collections.abc import Iterable
from dataclasses import dataclass
from typing import override

from PyQt6.QtCore import QPoint, QRect, QRectF, QSize, Qt
from PyQt6.QtGui import QColor, QFont, QFontMetrics, QPainter
from PyQt6.QtWidgets import (
    QFrame,
    QScrollArea,
    QSizePolicy,
    QVBoxLayout,
    QWidget,
)

from mc_designsystem.components.indicators._bar_paint import ds_paint_bar
from mc_designsystem.components.scroll.scroll_bar import (
    ds_scrollbar_setup,
    ds_scrollbar_style,
)
from mc_designsystem.helpers import (
    DSIdentifiable,
    DSIdentifierPart,
    ds_apply_part_name,
)
from mc_designsystem.tokens import DSLabelStyle, DSPalette, DSPaletteRole, with_alpha

from ..palette import DSPaletteable
from ..types import DSSizeMode
from .types import DSBarChartItem, DSBarChartStyle

_DIMMED_ALPHA = 0.7
_MIN_TRACK_WIDTH = 120
_DEFAULT_FIXED_HEIGHT = 240
_ALIGN_LEFT = Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter
_ALIGN_RIGHT = Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter


def _check_mode(mode: DSSizeMode) -> None:
    if mode is DSSizeMode.FILL:
        raise ValueError(
            "DSBarChart does not support DSSizeMode.FILL; use FIT or FIXED"
        )


@dataclass(frozen=True)
class _DSBarChartLayout:
    label_font: QFont
    value_font: QFont
    label_metrics: QFontMetrics
    text_color: QColor
    track_color: QColor
    bar_color: QColor
    dimmed_color: QColor
    largest: float
    scale: float
    highlight_max: bool
    label_width: int
    value_left: int
    value_width: int
    track_left: int
    track_width: int
    bar_height: int
    radius: float

    @classmethod
    def build(cls, chart: "DSBarChart", width: int) -> "_DSBarChartLayout":
        geometry = chart.style.value
        label_font = chart.label_style.text_style.to_qfont()
        bar_color = chart.color
        largest = max(item.value for item in chart.items)
        track_left = geometry.label_width + geometry.column_gap
        value_width = chart.value_column_width()
        track_right = width - value_width - geometry.column_gap
        return cls(
            label_font=label_font,
            value_font=chart.value_style.text_style.to_qfont(),
            label_metrics=QFontMetrics(label_font),
            text_color=chart.palette.color(DSPaletteRole.TEXT),
            track_color=chart.palette.color(geometry.track_role),
            bar_color=bar_color,
            dimmed_color=with_alpha(bar_color, _DIMMED_ALPHA),
            largest=largest,
            scale=largest if chart.maximum is None else chart.maximum,
            highlight_max=chart.highlight_max,
            label_width=geometry.label_width,
            value_left=track_right + geometry.column_gap,
            value_width=value_width,
            track_left=track_left,
            track_width=max(track_right - track_left, 0),
            bar_height=geometry.bar_height,
            radius=chart.style.radius,
        )

    def fill_width(self, item: DSBarChartItem) -> float:
        if self.scale <= 0:
            return 0
        return self.track_width * min(max(item.value / self.scale, 0), 1)

    def fill_color(self, item: DSBarChartItem) -> QColor:
        if self.highlight_max and item.value < self.largest:
            return self.dimmed_color
        return self.bar_color


class _DSBarChartCanvas(QWidget):
    def __init__(self, chart: "DSBarChart") -> None:
        super().__init__()
        self._chart = chart

    def row_height(self) -> int:
        font_height = QFontMetrics(
            self._chart.label_style.text_style.to_qfont()
        ).height()
        return max(self._chart.style.value.row_height, font_height)

    def total_height(self) -> int:
        count = len(self._chart.items)
        if count == 0:
            return 0
        return count * self.row_height() + (count - 1) * self._chart.style.value.row_gap

    def row_rect(self, index: int) -> QRect:
        row_height = self.row_height()
        top = index * (row_height + self._chart.style.value.row_gap)
        return QRect(0, top, self.width(), row_height)

    @override
    def sizeHint(self) -> QSize:
        return QSize(0, self.total_height())

    @override
    def minimumSizeHint(self) -> QSize:
        return self.sizeHint()

    @override
    def paintEvent(self, event) -> None:
        if not self._chart.items:
            return
        layout = _DSBarChartLayout.build(self._chart, self.width())
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        for index, item in enumerate(self._chart.items):
            row = self.row_rect(index)
            self._paint_label(painter, layout, row, item)
            self._paint_value(painter, layout, row, item)
            self._paint_bar(painter, layout, row, item)

    @staticmethod
    def _paint_label(
        painter: QPainter,
        layout: _DSBarChartLayout,
        row: QRect,
        item: DSBarChartItem,
    ) -> None:
        painter.setPen(layout.text_color)
        painter.setFont(layout.label_font)
        painter.drawText(
            QRect(0, row.top(), layout.label_width, row.height()),
            int(_ALIGN_LEFT),
            layout.label_metrics.elidedText(
                item.label, Qt.TextElideMode.ElideRight, layout.label_width
            ),
        )

    @staticmethod
    def _paint_value(
        painter: QPainter,
        layout: _DSBarChartLayout,
        row: QRect,
        item: DSBarChartItem,
    ) -> None:
        painter.setFont(layout.value_font)
        painter.drawText(
            QRect(layout.value_left, row.top(), layout.value_width, row.height()),
            int(_ALIGN_RIGHT),
            item.display_text,
        )

    @staticmethod
    def _paint_bar(
        painter: QPainter,
        layout: _DSBarChartLayout,
        row: QRect,
        item: DSBarChartItem,
    ) -> None:
        top = row.top() + (row.height() - layout.bar_height) / 2
        ds_paint_bar(
            painter,
            QRectF(layout.track_left, top, layout.track_width, layout.bar_height),
            layout.track_color,
            layout.radius,
        )
        ds_paint_bar(
            painter,
            QRectF(layout.track_left, top, layout.fill_width(item), layout.bar_height),
            layout.fill_color(item),
            layout.radius,
        )


class DSBarChart(DSPaletteable, DSIdentifiable, QWidget):
    """Gráfico de barras horizontais: rótulo à esquerda, barra proporcional ao valor e valor à direita.

    Sem `maximum`, a barra é proporcional ao maior valor da lista. Com `maximum`, cada barra mostra
    `valor / maximum` (limitado a 0–1), útil para exibir a fração de um total, como 2 de 7.
    A coluna do valor tem a largura fixa do `style` ou, se o texto de algum item for mais largo,
    a largura do maior `display_text`: nenhum valor é cortado e a barra encolhe em troca.

    O rótulo que não cabe na coluna é truncado com "…". Sem `color`, a barra usa `palette.fill`.
    `label_style` e `value_style` trocam a fonte do rótulo e do valor; sem eles, vale a do `style`.
    Com `highlight_max`, as barras abaixo do maior valor da lista (não do `maximum`) ficam com
    transparência. Uma lista vazia
    não ocupa espaço. `height_mode` e `fixed_height` podem ser alterados depois de criado: em FIT
    o gráfico cresce até mostrar todas as linhas (a página rola); em FIXED a altura trava em
    `fixed_height` e as linhas rolam dentro do gráfico. `row_rect` devolve o retângulo de cada
    linha, para localizá-la em testes.

    Quando usar:
        - Para comparar quantidades entre itens.
        - Com `maximum`, para mostrar a parte de um total.

    Quando evitar:
        - Para evolução no tempo, que pede um gráfico de linha.
        - Para valores exatos com vários campos: use `DSTable`.

    Acessibilidade:
        - O leitor de tela não lê o desenho: ofereça os mesmos números em texto ou tabela.

    ```python
    chart = DSBarChart(
        [DSBarChartItem("Motoboy", 3), DSBarChartItem("SEDEX PLP", 1)],
        style=DSBarChartStyle.ROUNDED,
        highlight_max=True,
        height_mode=DSSizeMode.FIXED,
    )
    ```
    """

    _IDENTIFIER_PARTS = (DSIdentifierPart.SCROLL,)

    def __init__(
        self,
        items: Iterable[DSBarChartItem] = (),
        *,
        color: QColor | None = None,
        style: DSBarChartStyle = DSBarChartStyle.ROUNDED,
        highlight_max: bool = False,
        maximum: float | None = None,
        label_style: DSLabelStyle | None = None,
        value_style: DSLabelStyle | None = None,
        height_mode: DSSizeMode = DSSizeMode.FIT,
        fixed_height: int = _DEFAULT_FIXED_HEIGHT,
        palette: DSPalette | None = None,
        parent=None,
        identifier: str | None = None,
    ) -> None:
        _check_mode(height_mode)
        super().__init__(parent)
        self._setup_palette(palette)
        self._items = tuple(items)
        self._explicit_color = color
        self._style = style
        self._highlight_max = highlight_max
        self._maximum = maximum
        self._label_style = label_style
        self._value_style = value_style
        self._height_mode = height_mode
        self._fixed_height = fixed_height
        self.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)

        self._canvas = _DSBarChartCanvas(self)
        self._scroll = QScrollArea()
        self._scroll.setWidgetResizable(True)
        self._scroll.setFrameShape(QFrame.Shape.NoFrame)
        self._scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self._scroll.viewport().setAutoFillBackground(False)
        ds_scrollbar_setup(self._scroll)
        self._scroll.setWidget(self._canvas)
        self._canvas.setAutoFillBackground(False)
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.addWidget(self._scroll)
        self._apply_height()
        self._apply_palette()
        self._init_identifier(identifier)

    # ── API pública ──────────────────────────────────────────────────────────

    @property
    def items(self) -> tuple[DSBarChartItem, ...]:
        """Itens exibidos, na ordem das linhas."""
        return self._items

    def set_items(self, items: Iterable[DSBarChartItem]) -> None:
        """Substitui os itens, no mesmo widget, e recalcula a altura e a coluna do valor."""
        self._items = tuple(items)
        self._refresh_geometry()

    @property
    def color(self) -> QColor:
        """Cor das barras: a explícita ou, na falta dela, `palette.fill`."""
        return self._explicit_color or self.palette.fill

    @color.setter
    def color(self, color: QColor | None) -> None:
        self._explicit_color = color
        self._canvas.update()

    @property
    def style(self) -> DSBarChartStyle:
        """Estilo das barras."""
        return self._style

    @style.setter
    def style(self, style: DSBarChartStyle) -> None:
        self._style = style
        self._refresh_geometry()

    @property
    def highlight_max(self) -> bool:
        """Se as barras abaixo do maior valor aparecem com transparência."""
        return self._highlight_max

    @highlight_max.setter
    def highlight_max(self, highlight: bool) -> None:
        self._highlight_max = highlight
        self._canvas.update()

    @property
    def maximum(self) -> float | None:
        """Valor que corresponde à barra cheia; `None` usa o maior valor da lista."""
        return self._maximum

    @maximum.setter
    def maximum(self, maximum: float | None) -> None:
        self._maximum = maximum
        self._canvas.update()

    @property
    def label_style(self) -> DSLabelStyle:
        """Fonte do rótulo: a explícita ou a do `style`."""
        return self._label_style or self._style.value.label_style

    @label_style.setter
    def label_style(self, style: DSLabelStyle | None) -> None:
        self._label_style = style
        self._refresh_geometry()

    @property
    def value_style(self) -> DSLabelStyle:
        """Fonte do valor: a explícita ou a do `style`."""
        return self._value_style or self._style.value.value_style

    @value_style.setter
    def value_style(self, style: DSLabelStyle | None) -> None:
        self._value_style = style
        self._refresh_geometry()

    def value_column_width(self) -> int:
        """Largura da coluna do valor: a do `style` ou a do maior `display_text`, o que for maior."""
        metrics = QFontMetrics(self.value_style.text_style.to_qfont())
        widest = max(
            (metrics.horizontalAdvance(item.display_text) for item in self._items),
            default=0,
        )
        return max(self._style.value.value_width, widest)

    @property
    def height_mode(self) -> DSSizeMode:
        """Regra de altura: `FIT` mostra todas as linhas, `FIXED` trava em `fixed_height`. `FILL` levanta `ValueError`."""
        return self._height_mode

    @height_mode.setter
    def height_mode(self, mode: DSSizeMode) -> None:
        _check_mode(mode)
        self._height_mode = mode
        self._apply_height()

    @property
    def fixed_height(self) -> int:
        """Altura do gráfico, em pixels, no modo `FIXED`."""
        return self._fixed_height

    @fixed_height.setter
    def fixed_height(self, height: int) -> None:
        self._fixed_height = height
        self._apply_height()

    def row_rect(self, index: int) -> QRect:
        """Retângulo da linha `index` (posição, a partir de 0), nas coordenadas do widget.

        Em `FIXED` as linhas rolam: o retângulo acompanha a rolagem atual e pode ficar parcial
        ou fora da área visível. Índice fora da lista levanta `ValueError`.
        """
        if not 0 <= index < len(self._items):
            raise ValueError(f"Unknown row: {index!r}")
        rect = self._canvas.row_rect(index)
        origin = self._canvas.mapTo(self, QPoint(0, 0))
        return rect.translated(origin)

    @override
    def sizeHint(self) -> QSize:
        geometry = self._style.value
        width = (
            geometry.label_width
            + self.value_column_width()
            + 2 * geometry.column_gap
            + _MIN_TRACK_WIDTH
        )
        if self._height_mode is DSSizeMode.FIT:
            return QSize(width, self._canvas.total_height())
        return QSize(width, self._fixed_height)

    @override
    def minimumSizeHint(self) -> QSize:
        return self.sizeHint()

    # ── Identificador ────────────────────────────────────────────────────────

    @override
    def _apply_identifier(self, identifier: str | None) -> None:
        super()._apply_identifier(identifier)
        ds_apply_part_name(self._scroll, identifier, DSIdentifierPart.SCROLL)

    # ── Interno ──────────────────────────────────────────────────────────────

    def _apply_palette(self) -> None:
        self._scroll.setStyleSheet(ds_scrollbar_style(self.palette))
        self._canvas.update()

    def _apply_height(self) -> None:
        policy = (
            Qt.ScrollBarPolicy.ScrollBarAlwaysOff
            if self._height_mode is DSSizeMode.FIT
            else Qt.ScrollBarPolicy.ScrollBarAsNeeded
        )
        self._scroll.setVerticalScrollBarPolicy(policy)
        self._refresh_geometry()

    def _refresh_geometry(self) -> None:
        self._canvas.updateGeometry()
        self.updateGeometry()
        self.update()
        self._canvas.update()
