"""Tabela do design system."""

import math
from collections.abc import Callable, Hashable
from dataclasses import replace
from typing import override

from PyQt6.QtCore import (
    QAbstractTableModel,
    QEvent,
    QModelIndex,
    QRect,
    QSize,
    Qt,
    QTimer,
    pyqtSignal,
)
from PyQt6.QtGui import QFont, QFontMetrics, QFontMetricsF, QPainter, QResizeEvent
from PyQt6.QtWidgets import (
    QFrame,
    QHBoxLayout,
    QHeaderView,
    QScrollArea,
    QSizePolicy,
    QStyledItemDelegate,
    QTableView,
    QVBoxLayout,
    QWidget,
)

from mc_designsystem.components.scroll.scroll_bar import (
    ds_scrollbar_setup,
    ds_scrollbar_style,
)
from mc_designsystem.helpers import (
    DSIdentifierPart,
    DSStyleRole,
    ds_apply_part_name,
    ds_part_name,
    ds_set_style_role,
    ds_style_selector,
    ds_unique_segments,
)
from mc_designsystem.tokens import (
    LAYOUT,
    DSLabelStyle,
    DSPalette,
    DSPaletteRole,
    DSStatusType,
    DSTextStyle,
    qss_color,
)

from ..badges import DSBadge
from ..containers import DSContainer, DSContainerStyle
from ..types import DSSizeMode
from .types import DSCellKind, DSTableBadge, DSTableCell, DSTableColumn, DSTableRow


def _check_mode(mode: DSSizeMode) -> None:
    if mode is DSSizeMode.FILL:
        raise ValueError("DSTable does not support DSSizeMode.FILL; use FIT or FIXED")


_CELL_PADDING_V = LAYOUT.space8 + 1  # 9px do moodboard, fora da escala de 4pt
_CELL_PADDING_H = LAYOUT.space12 + 1  # 13px do moodboard, fora da escala de 4pt
_CELL_PADDING_FIRST = LAYOUT.space16
_ROW_BORDER = 1
_FACTORY_MARGIN = 5
_HEADER_BORDER = 1
_FOOTER_BORDER = 2
_DEFAULT_FIXED_HEIGHT = 240

_HEADER_STYLE = DSLabelStyle.overline_sm.text_style


def _header_font() -> QFont:
    # Cabeçalho da tabela em Bold (700), sem alterar o token overline_sm compartilhado.
    font = _HEADER_STYLE.token.to_qfont()
    font.setWeight(QFont.Weight.Bold)
    return font


_BODY_STYLE = DSLabelStyle.body.text_style
_BAND_HEIGHT_STYLE = DSLabelStyle.body_strong.text_style

_ALIGN_V = Qt.AlignmentFlag.AlignVCenter
_WRAP = Qt.TextFlag.TextWordWrap
_ALIGN_H_MASK = Qt.AlignmentFlag.AlignHorizontal_Mask


def _pad_left(column: int) -> int:
    return _CELL_PADDING_FIRST if column == 0 else _CELL_PADDING_H


def _line_height(font: QFont) -> int:
    return QFontMetrics(font).height()


def _row_height() -> int:
    return (
        _line_height(_BODY_STYLE.token.to_qfont()) + 2 * _CELL_PADDING_V + _ROW_BORDER
    )


def _header_height() -> int:
    return _line_height(_header_font()) + 2 * _CELL_PADDING_V + _HEADER_BORDER


def _cell_text(value) -> str:
    if isinstance(value, QWidget):
        return value.accessibleName()
    if isinstance(value, (DSTableBadge, DSTableCell)):
        return value.text or ""
    return "" if value is None else str(value)


def _as_badge(value) -> DSTableBadge | None:
    if isinstance(value, DSTableBadge):
        return value
    return None


def _column_style(column: DSTableColumn) -> DSLabelStyle:
    return column.style or column.kind.label_style


def _view_qss(palette: DSPalette) -> str:
    return (
        f"{ds_style_selector(DSStyleRole.TABLE_VIEW)} {{ background-color: {qss_color(palette.surface)}; border: none; }}"
        + ds_scrollbar_style(palette)
    )


def _text_color(palette: DSPalette, style: DSTextStyle):
    return palette.color(style.role)


def _band_style(column: DSTableColumn, value):
    # Estilo do consumidor (DSTableCell) ou, por padrão, o da própria coluna, como no corpo.
    style = (
        value.style
        if isinstance(value, DSTableCell) and value.style
        else _column_style(column)
    )
    return style.text_style


def _wrapped_height(font: QFont, text: str, width: int) -> int:
    # Mesmas flags do drawText do delegate: medir com outras quebraria o texto em linhas diferentes das pintadas.
    return (
        QFontMetrics(font)
        .boundingRect(QRect(0, 0, max(width, 1), 100000), int(_WRAP), text)
        .height()
    )


def _text_width(font: QFont, text: str) -> int:
    # Arredonda para cima: o elide do Qt compara com o avanço fracionário, e truncar cortaria o último px.
    return math.ceil(QFontMetricsF(font).horizontalAdvance(text))


class _DSTableModel(QAbstractTableModel):
    def __init__(self, columns: list[DSTableColumn], palette: DSPalette) -> None:
        super().__init__()
        self._columns = columns
        self.palette = palette
        self._rows: list[list] = []
        self._highlights: list[DSStatusType | None] = []

    @property
    def rows(self) -> list[list]:
        return self._rows

    def set_rows(self, rows: list) -> None:
        self.beginResetModel()
        self._rows = [
            list(row.values if isinstance(row, DSTableRow) else row) for row in rows
        ]
        self._highlights = [
            row.highlight if isinstance(row, DSTableRow) else None for row in rows
        ]
        self.endResetModel()

    def set_row_highlight(self, row: int, status: DSStatusType | None) -> None:
        self._highlights[row] = status
        self.dataChanged.emit(
            self.index(row, 0),
            self.index(row, self.columnCount() - 1),
            [Qt.ItemDataRole.BackgroundRole],
        )

    def highlight_at(self, row: int, column: int) -> DSStatusType | None:
        # Linha vence a coluna na interseção.
        return self._highlights[row] or self._columns[column].highlight

    def rowCount(self, parent=QModelIndex()) -> int:  # noqa: B008
        return 0 if parent.isValid() else len(self._rows)

    def columnCount(self, parent=QModelIndex()) -> int:  # noqa: B008
        return 0 if parent.isValid() else len(self._columns)

    def headerData(
        self,
        section: int,
        orientation,  # noqa: ARG002  # assinatura do Qt
        role: int = Qt.ItemDataRole.DisplayRole,
    ):
        column = self._columns[section]
        if role == Qt.ItemDataRole.DisplayRole:
            return column.title.upper() if _HEADER_STYLE.uppercase else column.title
        if role == Qt.ItemDataRole.TextAlignmentRole:
            return int(column.align | _ALIGN_V)
        return None

    def data(self, index: QModelIndex, role: int = Qt.ItemDataRole.DisplayRole):
        column = self._columns[index.column()]
        value = (
            self._rows[index.row()][index.column()]
            if index.column() < len(self._rows[index.row()])
            else None
        )
        match role:
            case Qt.ItemDataRole.DisplayRole:
                # Badge e widget são widgets de célula: o texto não pode ser pintado também pelo delegate.
                return (
                    ""
                    if column.kind in (DSCellKind.BADGE, DSCellKind.WIDGET)
                    else _cell_text(value)
                )
            case Qt.ItemDataRole.TextAlignmentRole:
                return int(column.align | _ALIGN_V)
            case Qt.ItemDataRole.FontRole:
                return _column_style(column).text_style.token.to_qfont()
            case Qt.ItemDataRole.ForegroundRole:
                return _text_color(self.palette, _column_style(column).text_style)
            case Qt.ItemDataRole.BackgroundRole:
                status = self.highlight_at(index.row(), index.column())
                return None if status is None else status.background
        return None


class _DSRowDelegate(QStyledItemDelegate):
    """Pinta fundo de destaque, de hover ou da zebra (linhas pares, a partir da segunda) por linha, separador inferior e texto com o padding do moodboard."""

    def __init__(
        self, columns: list[DSTableColumn], palette: DSPalette, parent=None
    ) -> None:
        super().__init__(parent)
        self.hover_row = -1
        self.palette = palette
        self._columns = columns

    def sizeHint(self, option, index) -> QSize:  # noqa: ARG002  # assinatura do Qt
        return QSize(0, _row_height())

    def updateEditorGeometry(self, editor, option, index) -> None:  # noqa: ARG002, N802  # assinatura do Qt
        # O padrão encolhe o editor pela margem de texto do estilo (6px no Windows); o padding da
        # célula já está no layout do container, e o piso da coluna conta com a largura inteira.
        editor.setGeometry(option.rect)

    def paint(self, painter: QPainter, option, index: QModelIndex) -> None:
        rect = option.rect
        model = index.model()
        painter.save()
        highlight = index.data(Qt.ItemDataRole.BackgroundRole)
        if highlight is not None:
            painter.fillRect(rect, highlight)
        elif index.row() == self.hover_row:
            painter.fillRect(rect, self.palette.surface_hover)
        elif index.row() % 2:
            painter.fillRect(rect, self.palette.canvas)
        if index.row() < model.rowCount() - 1:
            painter.fillRect(
                QRect(rect.left(), rect.bottom(), rect.width(), _ROW_BORDER),
                self.palette.border_subtle,
            )

        text = index.data(Qt.ItemDataRole.DisplayRole)
        if text:
            font = index.data(Qt.ItemDataRole.FontRole)
            text_rect = rect.adjusted(
                _pad_left(index.column()), 0, -_CELL_PADDING_H, -_ROW_BORDER
            )
            painter.setFont(font)
            painter.setPen(index.data(Qt.ItemDataRole.ForegroundRole))
            align = index.data(Qt.ItemDataRole.TextAlignmentRole)
            if self._columns[index.column()].wrap:
                painter.drawText(text_rect, align | int(_WRAP), text)
            else:
                elided = QFontMetrics(font).elidedText(
                    text, Qt.TextElideMode.ElideRight, text_rect.width()
                )
                painter.drawText(text_rect, align, elided)
        painter.restore()


class _DSHeader(QHeaderView):
    def __init__(self, palette: DSPalette, parent=None) -> None:
        super().__init__(Qt.Orientation.Horizontal, parent)
        self.palette = palette
        self.setSectionsClickable(False)
        self.setHighlightSections(False)
        self.setStretchLastSection(False)
        self.setSectionResizeMode(QHeaderView.ResizeMode.Fixed)
        self.setFixedHeight(_header_height())
        # A área à direita da última seção (quando um max_width deixa sobra) não passa por paintSection.
        ds_set_style_role(self, DSStyleRole.TABLE_HEADER)
        self.apply_palette(palette)

    def apply_palette(self, palette: DSPalette) -> None:
        self.palette = palette
        self.setStyleSheet(
            f"{ds_style_selector(DSStyleRole.TABLE_HEADER)} {{ background-color: {qss_color(palette.surface_subtle)}; border: none; }}"
        )
        self.viewport().update()

    def paintSection(self, painter: QPainter, rect: QRect, logical_index: int) -> None:
        painter.save()
        painter.fillRect(rect, self.palette.surface_subtle)
        painter.fillRect(
            QRect(
                rect.left(),
                rect.bottom() - _HEADER_BORDER + 1,
                rect.width(),
                _HEADER_BORDER,
            ),
            self.palette.border,
        )
        model = self.model()
        title = model.headerData(
            logical_index, Qt.Orientation.Horizontal, Qt.ItemDataRole.DisplayRole
        )
        align = model.headerData(
            logical_index, Qt.Orientation.Horizontal, Qt.ItemDataRole.TextAlignmentRole
        )
        text_rect = rect.adjusted(
            _pad_left(logical_index), 0, -_CELL_PADDING_H, -_HEADER_BORDER
        )
        font = _header_font()
        painter.setFont(font)
        painter.setPen(_text_color(self.palette, _HEADER_STYLE))
        painter.drawText(
            text_rect,
            align,
            QFontMetrics(font).elidedText(
                title, Qt.TextElideMode.ElideRight, text_rect.width()
            ),
        )
        painter.restore()


class _DSTableView(QTableView):
    resized = pyqtSignal()
    left = pyqtSignal()
    scrolled = pyqtSignal()

    @override
    def scrollContentsBy(self, dx: int, dy: int) -> None:
        super().scrollContentsBy(dx, dy)
        self.scrolled.emit()

    def resizeEvent(self, event: QResizeEvent) -> None:
        super().resizeEvent(event)
        self.resized.emit()

    def leaveEvent(self, event) -> None:
        super().leaveEvent(event)
        self.left.emit()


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
            _line_height(_BAND_HEIGHT_STYLE.token.to_qfont())
            + 2 * _CELL_PADDING_V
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
            text = _cell_text(self._cells[i])
            if text:
                span = width
                # Texto alinhado à esquerda invade as células vazias seguintes (equivale ao colspan do moodboard).
                if (
                    not (self._columns[i].align & _ALIGN_H_MASK)
                    & Qt.AlignmentFlag.AlignRight
                ):
                    j = i + 1
                    while (
                        j < len(self._widths)
                        and j < len(self._cells)
                        and not _cell_text(self._cells[j])
                    ):
                        span += self._widths[j]
                        j += 1
                style = _band_style(self._columns[i], self._cells[i])
                font, color = style.token.to_qfont(), _text_color(self.palette, style)
                if style.uppercase:
                    text = text.upper()
                rect = QRect(
                    left + _pad_left(i),
                    self._border_top,
                    span - _pad_left(i) - _CELL_PADDING_H,
                    body_height,
                )
                painter.setFont(font)
                painter.setPen(color)
                painter.drawText(
                    rect,
                    int(self._columns[i].align | _ALIGN_V),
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


class DSTable(DSContainer):
    """Tabela genérica: cabeçalho de colunas, linhas, rodapé opcional e faixas livres acima e abaixo.

    `set_rows` recebe um valor por coluna (`str`, `DSTableBadge` em colunas BADGE, ou um `QWidget`
    ou `None` em colunas WIDGET);
    cada linha é uma tupla ou um `DSTableRow` (com `highlight`), misturáveis.
    Destaque: `set_row_highlight`/`set_column_highlight` pintam o fundo com o status; na
    interseção a linha vence, e o hover só vale para linhas sem destaque.
    Zebra: as linhas pares (a partir da segunda) usam `palette.canvas`; o hover vence a zebra.
    Larguras: `width` fixa; sem `width`, o espaço livre é dividido entre as colunas
    proporcionalmente ao texto do título; `stretch=True` leva o espaço restante.
    Nenhuma coluna fica menor que o próprio título; as automáticas também acompanham o
    maior conteúdo quando cabe. `min_width`/`max_width` limitam qualquer modo e a sobra
    de um `max_width` vai para a última coluna automática.
    Colunas com `wrap=True` quebram o texto e a linha cresce até caber (recalculada a
    cada mudança de largura); as demais elidem. Coluna `wrap` não impõe piso de conteúdo.
    `show_header`, `custom_header`, `header_row`, `footer_row`, `custom_footer`,
    `height_mode` e `fixed_height` podem ser alterados depois de criada.
    Em FIT a tabela cresce até mostrar todas as linhas (a página rola); em FIXED a
    altura trava em `fixed_height` e as linhas rolam dentro da tabela.
    Colunas BADGE usam um `DSBadge` real por célula: com milhares de linhas isso
    pesa, e a troca por pintura via delegate não muda a API.
    Colunas WIDGET colocam o widget recebido em cada célula, alinhado por `align` e com o padding
    da célula: a tabela assume a posse dele e o descarta quando `set_rows` roda de novo. A coluna
    automática acompanha a largura do `sizeHint` do widget, e a linha cresce até o mais alto da
    linha, sem ficar menor que a altura padrão. `to_text` usa o `accessibleName` do widget.
    Com `set_widget_factory`, o widget de uma linha só existe enquanto ela está visível (a região
    visível da tabela, limitada pelo `QScrollArea` mais próximo), o que mantém tabelas grandes leves.

    Quando usar:
        - Para comparar registros com os mesmos campos.

    Quando evitar:
        - Para os dados de um registro só: use `DSDetailList`.
        - Para um número em destaque: use `DSStatCard`.

    Acessibilidade:
        - A tabela não recebe foco; só os widgets das células entram na ordem do Tab.
        - Dê `accessibleName` ao widget de uma célula: é o texto que `to_text` usa.

    Args:
        columns: Colunas, da esquerda para a direita.

    ```python
    table = DSTable([
        DSTableColumn("Pedido", DSCellKind.MONO),
        DSTableColumn("Cliente", stretch=True),
        DSTableColumn("Status", DSCellKind.BADGE),
    ])
    table.set_rows([("#1042", "Maria", DSTableBadge("Pago", DSStatusType.SUCCESS))])
    ```
    """

    _IDENTIFIER_PARTS = (
        DSIdentifierPart.TABLE,
        DSIdentifierPart.HEADER,
        DSIdentifierPart.HEADER_ROW,
        DSIdentifierPart.FOOTER_ROW,
        DSIdentifierPart.CUSTOM_HEADER,
        DSIdentifierPart.CUSTOM_FOOTER,
        DSIdentifierPart.CELL,
    )

    def __init__(
        self,
        columns: list[DSTableColumn],
        palette: DSPalette | None = None,
        parent=None,
        *,
        identifier: str | None = None,
    ) -> None:
        super().__init__(
            DSContainerStyle.PLAIN, shadow=True, palette=palette, parent=parent
        )
        explicit = [column.key for column in columns if column.key is not None]
        if len(set(explicit)) != len(explicit):
            raise ValueError(f"Duplicate column keys: {explicit!r}")
        self._columns = [replace(column) for column in columns]
        self._badge_cells: dict[tuple[int, int], DSBadge] = {}
        self._widget_cells: dict[tuple[int, int], QWidget] = {}
        self._widget_factories: dict[int, Callable[[int], QWidget]] = {}
        self._factory_hints: dict[int, QSize] = {}
        self._factory_syncing = False
        self._watched_area: QScrollArea | None = None
        self._scroll_timer = QTimer(self, singleShot=True, interval=0)
        self._scroll_timer.timeout.connect(self._sync_factory_cells)
        self._show_header = True
        self._height_mode = DSSizeMode.FIT
        self._fixed_height = _DEFAULT_FIXED_HEIGHT
        self._content_widths = [0] * len(columns)

        self._model = _DSTableModel(self._columns, self.palette)
        self._delegate = _DSRowDelegate(self._columns, self.palette)
        self._view = self._build_view()

        self._header_slot = _DSSlot(
            DSStyleRole.TABLE_HEADER_SLOT, "border-bottom", self.palette
        )
        self._header_band = _DSBand(
            self._columns, self.palette, 0, _HEADER_BORDER, DSPaletteRole.BORDER_SUBTLE
        )
        self._footer_band = _DSBand(
            self._columns, self.palette, _FOOTER_BORDER, 0, DSPaletteRole.BORDER
        )
        self._footer_slot = _DSSlot(
            DSStyleRole.TABLE_FOOTER_SLOT, "border-top", self.palette
        )

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)
        for part in (
            self._header_slot,
            self._header_band,
            self._view,
            self._footer_band,
            self._footer_slot,
        ):
            layout.addWidget(part)

        self._view.resized.connect(self._apply_widths)
        # Criar widgets de célula dentro do próprio scroll reposiciona a barra; por isso a sincronia é adiada.
        self._view.scrolled.connect(self._scroll_timer.start)
        self._view.horizontalHeader().sectionResized.connect(self._sync_bands)
        self._apply_height()
        self._init_identifier(identifier)

    def _build_view(self) -> _DSTableView:
        view = _DSTableView()
        ds_set_style_role(view, DSStyleRole.TABLE_VIEW)
        view.setStyleSheet(_view_qss(self.palette))
        ds_scrollbar_setup(view)
        view.setModel(self._model)
        view.setHorizontalHeader(_DSHeader(self.palette, view))
        view.setItemDelegate(self._delegate)
        view.verticalHeader().hide()
        view.verticalHeader().setDefaultSectionSize(_row_height())
        view.verticalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Fixed)
        view.setShowGrid(False)
        view.setSelectionMode(QTableView.SelectionMode.NoSelection)
        view.setEditTriggers(QTableView.EditTrigger.NoEditTriggers)
        view.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        view.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        view.setVerticalScrollMode(QTableView.ScrollMode.ScrollPerPixel)
        view.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        view.setMouseTracking(True)
        view.entered.connect(self._on_hover)
        view.left.connect(lambda: self._on_hover(QModelIndex()))
        return view

    # ── API pública ──────────────────────────────────────────────────────────

    def set_rows(self, rows: list) -> None:
        """Substitui as linhas. Cada linha traz um valor por coluna."""
        self._model.set_rows(rows)
        self._delegate.hover_row = -1
        self._badge_cells = {}
        self._widget_cells = {}
        self._measure_factory_hints()
        for r, row in enumerate(self._model.rows):
            for c, column in enumerate(self._columns):
                if column.kind is DSCellKind.WIDGET:
                    if c in self._widget_factories:
                        continue
                    widget = row[c] if c < len(row) else None
                    if widget is not None:
                        cell = self._widget_cell(widget, c, column)
                        self._widget_cells[(r, c)] = widget
                        self._view.setIndexWidget(self._model.index(r, c), cell)
                    continue
                badge = (
                    _as_badge(row[c])
                    if column.kind is DSCellKind.BADGE and c < len(row)
                    else None
                )
                if badge is not None:
                    cell = self._badge_cell(badge, c, column)
                    self._badge_cells[(r, c)] = cell.findChild(DSBadge)
                    self._view.setIndexWidget(self._model.index(r, c), cell)
        self._name_badge_cells(self._identifier)
        self._name_widget_cells(self._identifier)
        self._refresh_content_widths()
        self._apply_height()

    def set_widget_factory(
        self, column: Hashable, factory: Callable[[int], QWidget] | None
    ) -> None:
        """Cria o widget das células de uma coluna WIDGET sob demanda: `factory(linha)` roda só quando a linha fica visível e o widget é descartado ao sair da região visível (com uma folga de linhas). A largura e a altura da coluna seguem o widget da primeira linha. `None` remove a fábrica; os widgets dessa coluna só voltam num novo `set_rows`."""
        position = self._column_position(column)
        if self._columns[position].kind is not DSCellKind.WIDGET:
            raise ValueError(f"Column {column!r} is not a WIDGET column")
        self._drop_widget_column(position)
        if factory is None:
            self._widget_factories.pop(position, None)
        else:
            self._widget_factories[position] = factory
        self._measure_factory_hints()
        self._refresh_content_widths()
        self._apply_widths()

    def cell_index(self, row: int, column: Hashable) -> QModelIndex:
        """Índice da célula na `row` (posição, a partir de 0) e na coluna de `column` (a `key` da coluna; sem `key`, a posição).

        Coluna desconhecida ou linha fora da tabela levanta `ValueError`.
        """
        if not 0 <= row < self._model.rowCount():
            raise ValueError(f"Unknown row: {row!r}")
        return self._model.index(row, self._column_position(column))

    def cell_rect(self, row: int, column: Hashable) -> QRect:
        """Retângulo da célula nas coordenadas do viewport da view, para clicar nela em testes.

        A view é `findChild(QTableView)`; o clique vai em `view.viewport()`. Coluna desconhecida ou
        linha fora da tabela levanta `ValueError`.
        """
        return self._view.visualRect(self.cell_index(row, column))

    def header_rect(self, column: Hashable) -> QRect:
        """Retângulo do cabeçalho da coluna de `column` (a `key` da coluna; sem `key`, a posição), nas coordenadas do viewport do cabeçalho.

        O cabeçalho é `view.horizontalHeader()`; o clique vai em `header.viewport()`. Com o cabeçalho
        oculto devolve um retângulo vazio; coluna desconhecida levanta `ValueError`.
        """
        position = self._column_position(column)
        if not self._show_header:
            return QRect()
        header = self._view.horizontalHeader()
        return QRect(
            header.sectionViewportPosition(position),
            0,
            header.sectionSize(position),
            header.height(),
        )

    def set_row_highlight(self, index: int, status: DSStatusType | None) -> None:
        """Destaca (ou, com None, limpa) o fundo de uma linha."""
        self._model.set_row_highlight(index, status)

    def set_column_highlight(self, index: int, status: DSStatusType | None) -> None:
        """Destaca (ou, com None, limpa) o fundo do corpo de uma coluna."""
        self._columns[index].highlight = status
        self._view.viewport().update()

    def set_column_width(self, index: int, width: int) -> None:
        """Fixa a largura da coluna e redistribui as demais."""
        self._columns[index].width = width
        self._apply_widths()

    @property
    def show_header(self) -> bool:
        """Se o cabeçalho de colunas é exibido."""
        return self._show_header

    @show_header.setter
    def show_header(self, show: bool) -> None:
        self._show_header = show
        self._view.horizontalHeader().setVisible(show)
        self._apply_height()

    @property
    def custom_header(self) -> QWidget | None:
        """Widget livre no topo da tabela, acima da faixa `header_row`, ou `None`.

        Ao trocar ou remover, o widget anterior é solto da tabela mas não é destruído: quem o criou continua dono dele.
        """
        return self._header_slot.widget

    @custom_header.setter
    def custom_header(self, widget: QWidget | None) -> None:
        self._header_slot.set_widget(widget)

    @property
    def header_row(self) -> tuple | None:
        """Faixa de células acima do cabeçalho de colunas, ou `None`."""
        return self._header_band.cells

    @header_row.setter
    def header_row(self, cells: tuple | None) -> None:
        self._header_band.set_cells(cells)
        self._refresh_content_widths()
        self._apply_widths()

    @property
    def footer_row(self) -> tuple | None:
        """Faixa de células de rodapé abaixo das linhas, ou `None`."""
        return self._footer_band.cells

    @footer_row.setter
    def footer_row(self, cells: tuple | None) -> None:
        self._footer_band.set_cells(cells)
        self._refresh_content_widths()
        self._apply_widths()

    @property
    def custom_footer(self) -> QWidget | None:
        """Widget livre abaixo do rodapé, ou `None`.

        Ao trocar ou remover, o widget anterior é solto da tabela mas não é destruído: quem o criou continua dono dele.
        """
        return self._footer_slot.widget

    @custom_footer.setter
    def custom_footer(self, widget: QWidget | None) -> None:
        self._footer_slot.set_widget(widget)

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
        """Altura da tabela, em pixels, no modo `FIXED`."""
        return self._fixed_height

    @fixed_height.setter
    def fixed_height(self, height: int) -> None:
        self._fixed_height = height
        self._apply_height()

    def column_widths(self) -> list[int]:
        """Largura atual de cada coluna, em pixels."""
        header = self._view.horizontalHeader()
        return [header.sectionSize(i) for i in range(len(self._columns))]

    def to_text(self) -> str:
        """Exporta como TSV: títulos, linhas e rodapé. Badge vira o texto do badge; widget, o `accessibleName`."""
        lines = ["\t".join(column.title for column in self._columns)]
        lines += [
            "\t".join(_cell_text(value) for value in row) for row in self._model.rows
        ]
        if self.footer_row is not None:
            lines.append("\t".join(_cell_text(value) for value in self.footer_row))
        return "\n".join(lines)

    # ── Identificador ────────────────────────────────────────────────────────

    def _column_key(self, position: int) -> Hashable:
        key = self._columns[position].key
        return position if key is None else key

    def _column_position(self, column: Hashable) -> int:
        for position in range(len(self._columns)):
            if self._column_key(position) == column:
                return position
        raise ValueError(f"Unknown column: {column!r}")

    def _apply_identifier(self, identifier: str | None) -> None:
        super()._apply_identifier(identifier)
        if identifier is not None:
            ds_unique_segments([self._column_key(i) for i in range(len(self._columns))])
        for part, widget in (
            (DSIdentifierPart.TABLE, self._view),
            (DSIdentifierPart.HEADER, self._view.horizontalHeader()),
            (DSIdentifierPart.HEADER_ROW, self._header_band),
            (DSIdentifierPart.FOOTER_ROW, self._footer_band),
            (DSIdentifierPart.CUSTOM_HEADER, self._header_slot),
            (DSIdentifierPart.CUSTOM_FOOTER, self._footer_slot),
        ):
            ds_apply_part_name(widget, identifier, part)
        self._name_badge_cells(identifier)
        self._name_widget_cells(identifier)

    def _name_badge_cells(self, identifier: str | None) -> None:
        for (row, position), badge in self._badge_cells.items():
            badge.set_identifier(
                ds_part_name(
                    identifier,
                    DSIdentifierPart.CELL,
                    row,
                    self._column_key(position),
                )
            )

    def _name_widget_cells(self, identifier: str | None) -> None:
        for (row, position), widget in self._widget_cells.items():
            self._name_widget_cell(identifier, row, position, widget)

    def _name_widget_cell(
        self, identifier: str | None, row: int, position: int, widget: QWidget
    ) -> None:
        ds_apply_part_name(
            widget.parentWidget(),
            identifier,
            DSIdentifierPart.CELL,
            row,
            self._column_key(position),
        )

    # ── Fábrica de widgets ───────────────────────────────────────────────────

    @override
    def showEvent(self, event) -> None:
        super().showEvent(event)
        self._sync_factory_cells()

    @override
    def moveEvent(self, event) -> None:
        super().moveEvent(event)
        self._sync_factory_cells()

    @override
    def eventFilter(self, watched, event) -> bool:
        if event.type() in (QEvent.Type.Resize, QEvent.Type.Move):
            self._sync_factory_cells()
        return super().eventFilter(watched, event)

    def _measure_factory_hints(self) -> None:
        """Medida de cada coluna com fábrica: o widget da primeira linha, criado só para medir."""
        self._factory_hints = {}
        if not self._model.rowCount():
            return
        for position, factory in self._widget_factories.items():
            sample = factory(0)
            self._factory_hints[position] = sample.sizeHint()
            sample.deleteLater()

    def _drop_widget_column(self, position: int) -> None:
        for r in range(self._model.rowCount()):
            if (r, position) in self._widget_cells:
                self._discard_widget_cell(r, position)

    def _discard_widget_cell(self, row: int, position: int) -> None:
        del self._widget_cells[(row, position)]
        index = self._model.index(row, position)
        self._view.setIndexWidget(index, None)

    def _watch_scroll_area(self) -> None:
        area = None
        parent = self.parentWidget()
        while parent is not None and area is None:
            area = parent if isinstance(parent, QScrollArea) else None
            parent = parent.parentWidget()
        if area is self._watched_area:
            return
        if self._watched_area is not None:
            self._watched_area.viewport().removeEventFilter(self)
            if self._watched_area.widget() is not None:
                self._watched_area.widget().removeEventFilter(self)
        self._watched_area = area
        if area is not None:
            area.viewport().installEventFilter(self)
            if area.widget() is not None:
                area.widget().installEventFilter(self)

    def _visible_rows(self) -> range:
        """Linhas dentro da viewport da tabela e do `QScrollArea` mais próximo."""
        viewport = self._view.viewport()
        rect = viewport.rect()
        if self._watched_area is not None:
            area = self._watched_area.viewport()
            rect = rect.intersected(
                QRect(viewport.mapFrom(area, area.rect().topLeft()), area.size())
            )
        count = self._model.rowCount()
        if not self.isVisible() or rect.isEmpty() or not count:
            return range(0)
        first = max(self._view.rowAt(rect.top()), 0)
        last = self._view.rowAt(rect.bottom())
        return range(first, count if last < 0 else last + 1)

    def _sync_factory_cells(self) -> None:
        """Cria o widget das linhas visíveis e descarta os que saíram da região visível mais a folga."""
        if not self._widget_factories or self._factory_syncing:
            return
        self._factory_syncing = True
        try:
            self._watch_scroll_area()
            visible = self._visible_rows()
            keep = range(
                max(visible.start - _FACTORY_MARGIN, 0), visible.stop + _FACTORY_MARGIN
            )
            for position, factory in self._widget_factories.items():
                for r, c in [key for key in self._widget_cells if key[1] == position]:
                    if r not in keep:
                        self._discard_widget_cell(r, c)
                for r in visible:
                    if (r, position) not in self._widget_cells:
                        self._create_factory_cell(r, position, factory)
        finally:
            self._factory_syncing = False

    def _create_factory_cell(
        self, row: int, position: int, factory: Callable[[int], QWidget]
    ) -> None:
        widget = factory(row)
        cell = self._widget_cell(widget, position, self._columns[position])
        self._widget_cells[(row, position)] = widget
        self._view.setIndexWidget(self._model.index(row, position), cell)
        self._name_widget_cell(self._identifier, row, position, widget)

    # ── Interno ──────────────────────────────────────────────────────────────

    def _apply_palette(self) -> None:
        super()._apply_palette()
        palette = self.palette
        self._model.palette = palette
        self._delegate.palette = palette
        self._view.setStyleSheet(_view_qss(palette))
        self._view.horizontalHeader().apply_palette(palette)
        for band in (self._header_band, self._footer_band):
            band.palette = palette
            band.update()
        for slot in (self._header_slot, self._footer_slot):
            slot.apply_palette(palette)
        self._view.viewport().update()

    def _badge_cell(
        self, badge: DSTableBadge, column_index: int, column: DSTableColumn
    ) -> QWidget:
        cell = QWidget()
        layout = QHBoxLayout(cell)
        layout.setContentsMargins(
            _pad_left(column_index), 0, _CELL_PADDING_H, _ROW_BORDER
        )
        layout.addWidget(
            DSBadge(badge.text, badge.status, badge.accent, badge.dot),
            0,
            column.align | _ALIGN_V,
        )
        # O hover da linha depende do mouse chegar à view; o widget da célula o interceptaria.
        cell.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents, True)
        return cell

    def _widget_cell(
        self, widget: QWidget, column_index: int, column: DSTableColumn
    ) -> QWidget:
        cell = QWidget()
        layout = QHBoxLayout(cell)
        layout.setContentsMargins(
            _pad_left(column_index),
            _CELL_PADDING_V,
            _CELL_PADDING_H,
            _CELL_PADDING_V + _ROW_BORDER,
        )
        layout.addWidget(widget, 0, column.align | _ALIGN_V)
        return cell

    def _on_hover(self, index: QModelIndex) -> None:
        row = index.row() if index.isValid() else -1
        if row != self._delegate.hover_row:
            self._delegate.hover_row = row
            self._view.viewport().update()

    def _apply_height(self) -> None:
        policy = (
            Qt.ScrollBarPolicy.ScrollBarAlwaysOff
            if self._height_mode is DSSizeMode.FIT
            else Qt.ScrollBarPolicy.ScrollBarAsNeeded
        )
        self._view.setVerticalScrollBarPolicy(policy)
        self._apply_widths()

    def _fit_view_height(self) -> None:
        if self._height_mode is DSSizeMode.FIT:
            header = _header_height() if self._show_header else 0
            vertical = self._view.verticalHeader()
            self._view.setFixedHeight(
                header
                + sum(vertical.sectionSize(r) for r in range(self._model.rowCount()))
            )
        else:
            self._view.setFixedHeight(self._fixed_height)

    def _apply_row_heights(self) -> None:
        """Altura de cada linha: a base, ou a do maior texto quebrado entre as colunas `wrap`."""
        widget_columns = [
            i for i, c in enumerate(self._columns) if c.kind is DSCellKind.WIDGET
        ]
        wrapped = [
            (i, _column_style(c).text_style.token.to_qfont())
            for i, c in enumerate(self._columns)
            if c.wrap
        ]
        vertical = self._view.verticalHeader()
        widths = self.column_widths()
        base = _row_height()
        extra = 2 * _CELL_PADDING_V + _ROW_BORDER
        for r, row in enumerate(self._model.rows):
            height = base
            for i in widget_columns:
                hint = self._widget_hint(r, i)
                if hint is not None:
                    height = max(height, hint.height() + extra)
            for i, font in wrapped:
                text = _cell_text(row[i]) if i < len(row) else ""
                if text:
                    text_width = widths[i] - _pad_left(i) - _CELL_PADDING_H
                    height = max(
                        height, _wrapped_height(font, text, text_width) + extra
                    )
            if vertical.sectionSize(r) != height:
                vertical.resizeSection(r, height)

    def _widget_hint(self, row: int, position: int) -> QSize | None:
        if position in self._widget_factories:
            return self._factory_hints.get(position)
        widget = self._widget_cells.get((row, position))
        return None if widget is None else widget.sizeHint()

    def _apply_widths(self) -> None:
        available = self._view.viewport().width()
        header = self._view.horizontalHeader()
        for i, width in enumerate(self._compute_widths(available)):
            header.resizeSection(i, width)
        self._apply_row_heights()
        self._fit_view_height()
        self._sync_bands()
        self._sync_factory_cells()

    def _sync_bands(self) -> None:
        widths = self.column_widths()
        self._header_band.set_widths(widths)
        self._footer_band.set_widths(widths)

    @staticmethod
    def _clamp(column: DSTableColumn, width: int) -> int:
        if column.min_width is not None:
            width = max(width, column.min_width)
        if column.max_width is not None:
            width = min(width, column.max_width)
        return width

    def _refresh_content_widths(self) -> None:
        """Maior texto de cada coluna (linhas, rodapé e faixa), sem padding: piso para colunas automáticas."""
        badge_widths: dict[tuple[str, bool], int] = {}
        widths = [0] * len(self._columns)
        for i, column in enumerate(self._columns):
            if column.wrap:
                # Quebra de linha dispensa o piso do conteúdo: só o título limita o encolhimento.
                continue
            font = _column_style(column).text_style.token.to_qfont()
            for r, row in enumerate(self._model.rows):
                value = row[i] if i < len(row) else None
                if column.kind is DSCellKind.WIDGET:
                    hint = self._widget_hint(r, i)
                    if hint is not None:
                        widths[i] = max(widths[i], hint.width())
                    continue
                badge = _as_badge(value) if column.kind is DSCellKind.BADGE else None
                if badge is not None:
                    if (badge.text, badge.dot) not in badge_widths:
                        badge_widths[(badge.text, badge.dot)] = (
                            DSBadge(badge.text, dot=badge.dot).sizeHint().width()
                        )
                    widths[i] = max(widths[i], badge_widths[(badge.text, badge.dot)])
                else:
                    widths[i] = max(widths[i], _text_width(font, _cell_text(value)))
        self._widen_for_bands(widths)
        self._content_widths = widths

    def _widen_for_bands(self, widths: list[int]) -> None:
        """Estende `widths` com o texto das faixas de cabeçalho e rodapé."""
        for band in (self._header_band, self._footer_band):
            for i, text in enumerate(_cell_text(v) for v in (band.cells or ())):
                nxt = band.cells[i + 1] if i + 1 < len(band.cells) else "x"
                # Texto seguido de célula vazia se espalha por ela (colspan): não define a largura desta coluna.
                if text and _cell_text(nxt):
                    style = _band_style(self._columns[i], band.cells[i])
                    widths[i] = max(
                        widths[i],
                        _text_width(
                            style.token.to_qfont(),
                            text.upper() if style.uppercase else text,
                        ),
                    )

    def _share_auto(
        self, auto, floor, header_floor, text_widths, free, widths, spread: bool
    ) -> int:
        """Divide `free` entre as colunas automáticas. Devolve o total ocupado por elas.

        Parte do piso do título; o que o conteúdo pede além disso é atendido (ou reduzido
        proporcionalmente se não couber) e, com `spread`, a sobra vai proporcional ao texto do título.
        """
        if not auto:
            return 0
        need = {i: floor[i] - header_floor[i] for i in auto}
        room = max(free - sum(header_floor[i] for i in auto), 0)
        total = sum(need.values())
        scale = min(1.0, room / total) if total else 1.0
        extra = room - int(total * scale) if spread else 0
        weight = sum(text_widths[i] for i in auto) or 1
        for i in auto:
            bonus = int(need[i] * scale) + extra * text_widths[i] // weight
            widths[i] = self._clamp(self._columns[i], header_floor[i] + bonus)
        if spread and free > sum(header_floor[i] for i in auto):
            # A sobra do arredondamento vai para a última coluna, para a tabela fechar na borda.
            last = auto[-1]
            widths[last] = self._clamp(
                self._columns[last], widths[last] + free - sum(widths[i] for i in auto)
            )
        return sum(widths[i] for i in auto)

    def _compute_widths(self, available: int) -> list[int]:
        text_widths = [
            _text_width(_header_font(), c.title.upper()) for c in self._columns
        ]
        padding = [_pad_left(i) + _CELL_PADDING_H for i in range(len(self._columns))]
        # Piso: título inteiro (e, nas automáticas, o maior conteúdo) mais o padding, para nada ser cortado à toa.
        header_floor = [
            text + pad for text, pad in zip(text_widths, padding, strict=False)
        ]
        floor = [
            max(h, content + pad)
            for h, content, pad in zip(
                header_floor, self._content_widths, padding, strict=False
            )
        ]

        widths: list[int | None] = [None] * len(self._columns)
        for i, column in enumerate(self._columns):
            if column.width is not None:
                widths[i] = self._clamp(column, max(column.width, header_floor[i]))
        auto = [
            i
            for i, c in enumerate(self._columns)
            if widths[i] is None and not c.stretch
        ]
        stretch = [
            i for i, c in enumerate(self._columns) if widths[i] is None and c.stretch
        ]
        free = available - sum(w for w in widths if w is not None)

        if stretch:
            used = self._share_auto(
                auto,
                floor,
                header_floor,
                text_widths,
                free - sum(header_floor[i] for i in stretch),
                widths,
                spread=False,
            )
            share = max(free - used, 0) // len(stretch)
            # Stretch elide em vez de empurrar as demais: só o título define o piso.
            for i in stretch:
                widths[i] = self._clamp(self._columns[i], max(share, header_floor[i]))
        elif auto:
            self._share_auto(
                auto, floor, header_floor, text_widths, free, widths, spread=True
            )
        return [w or 0 for w in widths]
