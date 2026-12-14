"""Lista de pares rótulo/valor, sem borda, para uso dentro de um card."""

from collections.abc import Iterable
from typing import override

from PyQt6.QtCore import QRect, QRectF, QSize, Qt
from PyQt6.QtGui import QFont, QFontMetrics, QPainter
from PyQt6.QtWidgets import QSizePolicy, QWidget

from mc_designsystem.components.icons._icon_paint import paint_icon
from mc_designsystem.helpers import DSIdentifiable
from mc_designsystem.tokens import (
    LAYOUT,
    DSIcon,
    DSIconSize,
    DSLabelStyle,
    DSPalette,
    DSPaletteRole,
    DSStatusType,
)

from ..palette import DSPaletteable
from .types import DSDetailRow

_ROW_HEIGHT = 20
_DEFAULT_ROW_SPACING = LAYOUT.space8
_TITLE_GAP = LAYOUT.space8
_ICON_GAP = LAYOUT.space8
_ICON_SIZE = DSIconSize.SM
_DEFAULT_LABEL_WIDTH = 160
_STATUS_ICONS = {
    DSStatusType.SUCCESS: DSIcon.CHECK,
    DSStatusType.ERROR: DSIcon.CLOSE,
}
_ALIGN_LEFT = int(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter)


class DSDetailList(DSPaletteable, DSIdentifiable, QWidget):
    """Lista de pares rótulo/valor sem borda, com título opcional em caixa alta acima das linhas.

    Cada `DSDetailRow` ocupa uma linha de pelo menos 20 px (cresce com a fonte), separada da
    próxima por `row_spacing` px; o rótulo fica numa coluna de `label_width` px e o valor começa
    depois dela. Se alguma linha tem `status`, todas reservam o espaço do ícone, para
    que os rótulos fiquem alinhados; nas linhas com status o rótulo usa a cor do texto, nas demais
    a cor atenuada. A altura cresce com as linhas e o título; uma lista vazia e sem título não
    ocupa espaço. `row_rect` devolve o retângulo de cada linha, para localizá-la em testes.

    Quando usar:
        - Para os dados de um registro só, em pares de rótulo e valor.

    Quando evitar:
        - Para vários registros: use `DSTable`.

    Acessibilidade:
        - O ícone de status só reforça: diga no valor o que houve, como "não informado".
        - As linhas são desenhadas, e o leitor de tela não as lê: dê `setAccessibleName` com o resumo.

    ```python
    details = DSDetailList(
        [
            DSDetailRow("Telefone", "11 90000-0000", DSStatusType.SUCCESS, DSLabelStyle.mono),
            DSDetailRow("CEP", "não informado", DSStatusType.ERROR, DSLabelStyle.body_muted),
        ],
        title="Dados enviados à Meta",
    )
    ```
    """

    def __init__(
        self,
        rows: Iterable[DSDetailRow] = (),
        *,
        title: str | None = None,
        label_width: int = _DEFAULT_LABEL_WIDTH,
        row_spacing: int = _DEFAULT_ROW_SPACING,
        palette: DSPalette | None = None,
        parent=None,
        identifier: str | None = None,
    ) -> None:
        super().__init__(parent)
        self._setup_palette(palette)
        self._rows = tuple(rows)
        self._title = title
        self._label_width = label_width
        self._row_spacing = row_spacing
        self.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        self._init_identifier(identifier)

    # ── API pública ──────────────────────────────────────────────────────────

    @property
    def rows(self) -> tuple[DSDetailRow, ...]:
        """Linhas exibidas, na ordem de cima para baixo."""
        return self._rows

    def set_rows(self, rows: Iterable[DSDetailRow]) -> None:
        """Substitui as linhas e recalcula a altura."""
        self._rows = tuple(rows)
        self._refresh_geometry()

    @property
    def title(self) -> str | None:
        """Título acima das linhas; `None` o oculta."""
        return self._title

    @title.setter
    def title(self, title: str | None) -> None:
        self._title = title
        self._refresh_geometry()

    @property
    def label_width(self) -> int:
        """Largura, em pixels, da coluna de rótulos (do início do ícone até o valor)."""
        return self._label_width

    @label_width.setter
    def label_width(self, width: int) -> None:
        self._label_width = width
        self._refresh_geometry()

    @property
    def row_spacing(self) -> int:
        """Espaço, em pixels, entre uma linha e a próxima."""
        return self._row_spacing

    @row_spacing.setter
    def row_spacing(self, spacing: int) -> None:
        self._row_spacing = spacing
        self._refresh_geometry()

    def row_rect(self, index: int) -> QRect:
        """Retângulo da linha `index` (posição, a partir de 0), nas coordenadas do widget.

        Índice fora da lista levanta `ValueError`.
        """
        if not 0 <= index < len(self._rows):
            raise ValueError(f"Unknown row: {index!r}")
        top = self._rows_top() + index * (self._row_height() + self._row_spacing)
        return QRect(0, top, self.width(), self._row_height())

    @override
    def sizeHint(self) -> QSize:
        width = self._label_width + _ICON_GAP + self._value_hint_width()
        return QSize(width, self._total_height())

    @override
    def minimumSizeHint(self) -> QSize:
        return QSize(self._label_width, self._total_height())

    @override
    def paintEvent(self, event) -> None:
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        self._paint_title(painter)
        has_status = self._has_status()
        for index, row in enumerate(self._rows):
            self._paint_row(painter, self.row_rect(index), row, has_status)

    # ── Interno ──────────────────────────────────────────────────────────────

    def _apply_palette(self) -> None:
        self.update()

    def _refresh_geometry(self) -> None:
        self.updateGeometry()
        self.update()

    def _has_status(self) -> bool:
        return any(row.status is not None for row in self._rows)

    def _title_font(self) -> QFont:
        return DSLabelStyle.overline.text_style.to_qfont()

    def _title_height(self) -> int:
        if self._title is None:
            return 0
        return QFontMetrics(self._title_font()).height() + _TITLE_GAP

    def _row_height(self) -> int:
        styles = {DSLabelStyle.body, *(row.value_style for row in self._rows)}
        return max(
            _ROW_HEIGHT,
            *(QFontMetrics(style.text_style.to_qfont()).height() for style in styles),
        )

    def _rows_top(self) -> int:
        return self._title_height()

    def _total_height(self) -> int:
        count = len(self._rows)
        rows_height = count * self._row_height() + max(count - 1, 0) * self._row_spacing
        return self._title_height() + rows_height

    def _value_hint_width(self) -> int:
        widths = [
            QFontMetrics(self._value_font(row)).horizontalAdvance(self._value_text(row))
            for row in self._rows
        ]
        return max(widths, default=0)

    @staticmethod
    def _value_font(row: DSDetailRow) -> QFont:
        return row.value_style.text_style.to_qfont()

    @staticmethod
    def _value_text(row: DSDetailRow) -> str:
        return row.value.upper() if row.value_style.text_style.uppercase else row.value

    def _paint_title(self, painter: QPainter) -> None:
        if self._title is None:
            return
        style = DSLabelStyle.overline.text_style
        painter.setFont(self._title_font())
        painter.setPen(self.palette.color(style.role))
        painter.drawText(
            QRect(0, 0, self.width(), self._title_height() - _TITLE_GAP),
            _ALIGN_LEFT,
            self._title.upper(),
        )

    def _paint_row(
        self, painter: QPainter, rect: QRect, row: DSDetailRow, has_status: bool
    ) -> None:
        label_left = rect.left()
        if has_status:
            label_left += int(_ICON_SIZE) + _ICON_GAP
        if row.status in _STATUS_ICONS:
            paint_icon(
                painter,
                QRectF(rect.left(), rect.top(), _ICON_SIZE, rect.height()),
                _STATUS_ICONS[row.status],
                _ICON_SIZE,
                row.status.color,
            )
        self._paint_label(painter, rect, row, label_left)
        self._paint_value(painter, rect, row)

    def _paint_label(
        self, painter: QPainter, rect: QRect, row: DSDetailRow, left: int
    ) -> None:
        font = DSLabelStyle.body.text_style.to_qfont()
        role = (
            DSPaletteRole.TEXT if row.status is not None else DSPaletteRole.TEXT_MUTED
        )
        painter.setFont(font)
        painter.setPen(self.palette.color(role))
        width = max(rect.left() + self._label_width - left, 0)
        painter.drawText(
            QRect(left, rect.top(), width, rect.height()),
            _ALIGN_LEFT,
            QFontMetrics(font).elidedText(
                row.label, Qt.TextElideMode.ElideRight, width
            ),
        )

    def _paint_value(self, painter: QPainter, rect: QRect, row: DSDetailRow) -> None:
        font = self._value_font(row)
        role = row.value_style.text_style.role
        left = rect.left() + self._label_width
        width = max(rect.right() + 1 - left, 0)
        painter.setFont(font)
        painter.setPen(self.palette.color(role))
        painter.drawText(
            QRect(left, rect.top(), width, rect.height()),
            _ALIGN_LEFT,
            QFontMetrics(font).elidedText(
                self._value_text(row), Qt.TextElideMode.ElideRight, width
            ),
        )
