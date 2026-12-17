"""Células do `DSTable`: como o valor de uma coluna vira texto, se mede e se desenha."""

import math
from dataclasses import dataclass
from functools import cached_property
from typing import override

from PyQt6.QtCore import QRect, QSize, Qt
from PyQt6.QtGui import QFont, QFontMetrics, QFontMetricsF, QPainter

from mc_designsystem.tokens import DSLabelStyle, DSPalette

from ..badges import DSBadgeSize
from ..badges._internal.badge_paint import (
    ds_badge_palette,
    ds_badge_size,
    ds_paint_badge,
)
from .types import DSTableBadge

_WRAP = int(Qt.TextFlag.TextWordWrap)
_UNBOUNDED = 100_000


@dataclass(frozen=True, slots=True)
class DSCellOption:
    """O que a célula precisa saber da tabela ao se desenhar."""

    palette: DSPalette
    align: Qt.AlignmentFlag
    hovered: bool = False

    def place(self, box: QRect, size: QSize) -> QRect:
        """Retângulo de `size` dentro de `box`: na horizontal segue `align`, na vertical fica no centro."""
        if self.align & Qt.AlignmentFlag.AlignRight:
            left = box.right() + 1 - size.width()
        elif self.align & Qt.AlignmentFlag.AlignHCenter:
            left = box.left() + (box.width() - size.width()) // 2
        else:
            left = box.left()
        top = box.top() + (box.height() - size.height()) // 2
        return QRect(left, top, size.width(), size.height())


class DSCell:
    """Tipo de célula de uma coluna do `DSTable`. Uma instância serve a coluna inteira.

    A célula não é um widget: a tabela chama `paint` só para as linhas visíveis, com o valor da linha.
    Por isso ela não guarda nada de uma linha. Para criar uma, herde e coloque em `DSTableColumn.cell`.
    Um valor `None` deixa a célula vazia, sem passar por ela.

    `height` é a altura do conteúdo, sem o padding; `None` é a altura de uma linha de texto.

    ```python
    class ProgressCell(DSCell):
        def text(self, value: int) -> str:
            return f"{value}%"

        def size(self, value: int) -> QSize:
            return QSize(120, 4)

        def paint(self, painter, box, value, option) -> None:
            track = option.place(box, QSize(box.width(), 4))
            painter.fillRect(track, option.palette.border_subtle)
            track.setWidth(track.width() * value // 100)
            painter.fillRect(track, option.palette.fill)


    DSTableColumn("Pago", width=160, cell=ProgressCell())
    ```
    """

    height: int | None = None

    def text(self, value) -> str:
        """Texto da célula, usado em `DSTable.to_text` e pelo leitor de tela."""
        return "" if value is None else str(value)

    def size(self, value) -> QSize:
        """Tamanho do conteúdo, sem o padding; a largura vale nas colunas automáticas."""
        raise NotImplementedError

    def paint(self, painter: QPainter, box: QRect, value, option: DSCellOption) -> None:
        """Desenha `value` em `box`, que já vem sem o padding. O fundo da linha já foi pintado."""
        raise NotImplementedError


class DSTextCell(DSCell):
    """Texto num estilo do DS: corta com "…" ou, com `wrap`, quebra em várias linhas."""

    def __init__(
        self, style: DSLabelStyle = DSLabelStyle.body, *, wrap: bool = False
    ) -> None:
        self.style = style
        self.wrap = wrap

    @cached_property
    def _font(self) -> QFont:
        return self.style.text_style.token.to_qfont()

    @cached_property
    def _metrics(self) -> QFontMetrics:
        return QFontMetrics(self._font)

    @override
    def size(self, value) -> QSize:
        # Arredonda para cima: o elide do Qt compara com o avanço fracionário, e truncar cortaria o último px.
        advance = QFontMetricsF(self._font).horizontalAdvance(self.text(value))
        return QSize(math.ceil(advance), self._metrics.height())

    def wrapped_height(self, value, width: int) -> int:
        """Altura do texto quebrado em `width`."""
        limit = QRect(0, 0, max(width, 1), _UNBOUNDED)
        return self._metrics.boundingRect(limit, _WRAP, self.text(value)).height()

    @override
    def paint(self, painter: QPainter, box: QRect, value, option: DSCellOption) -> None:
        text = self.text(value)
        align = int(option.align | Qt.AlignmentFlag.AlignVCenter)
        painter.setFont(self._font)
        painter.setPen(option.palette.color(self.style.text_style.role))
        if self.wrap:
            painter.drawText(box, align | _WRAP, text)
            return
        elided = self._metrics.elidedText(
            text, Qt.TextElideMode.ElideRight, box.width()
        )
        painter.drawText(box, align, elided)


class DSBadgeCell(DSCell):
    """Badge: o valor é um `DSTableBadge`; qualquer outro deixa a célula vazia."""

    @override
    def text(self, value) -> str:
        return value.text if isinstance(value, DSTableBadge) else ""

    @override
    def size(self, value) -> QSize:
        if not isinstance(value, DSTableBadge):
            return QSize(0, 0)
        return ds_badge_size(
            value.text, value.dot, DSBadgeSize.MD, self._is_neutral(value)
        )

    @override
    def paint(self, painter: QPainter, box: QRect, value, option: DSCellOption) -> None:
        if not isinstance(value, DSTableBadge):
            return
        neutral = self._is_neutral(value)
        palette = ds_badge_palette(value.status, value.accent)
        ds_paint_badge(
            painter,
            option.place(box, self.size(value).boundedTo(box.size())),
            value.text,
            palette.surface if neutral else palette.tint,
            palette.on_tint,
            palette.border_subtle if neutral else None,
            value.dot,
            DSBadgeSize.MD,
            value.corner.radius,
        )

    @staticmethod
    def _is_neutral(value: DSTableBadge) -> bool:
        return value.status is None and value.accent is None
