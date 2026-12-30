"""Card que recolhe o conteúdo pelo cabeçalho."""

from typing import override

from PyQt6.QtCore import QPointF, QRectF, QSize, Qt, pyqtSignal
from PyQt6.QtGui import (
    QColor,
    QFocusEvent,
    QFontMetrics,
    QKeyEvent,
    QMouseEvent,
    QPainter,
    QPaintEvent,
    QPen,
    QResizeEvent,
)
from PyQt6.QtWidgets import QAbstractButton, QSizePolicy, QVBoxLayout, QWidget

from mc_designsystem.helpers import DSIdentifierPart, ds_apply_part_name
from mc_designsystem.tokens import (
    LAYOUT,
    DSIcon,
    DSLabelStyle,
    DSPalette,
    DSStatusType,
)

from .._widget_slot import _DSWidgetSlot
from ..containers import DSContainer
from ..icons._icon_paint import paint_icon
from ..images.image import DSImage
from ..images.imageable import DSImageable

_HEADER_HEIGHT = 40
_ICON_SIZE = 16
_PADDING_H = LAYOUT.space20
_BODY_PADDING_TOP = LAYOUT.space4
_BODY_PADDING_BOTTOM = LAYOUT.space20
_CHEVRON_GAP = LAYOUT.space4
_TITLE_GAP = LAYOUT.space8
_RING_WIDTH = 2
_REQUIRED_MARK = " *"
_TITLE_STYLE = DSLabelStyle.overline.text_style
_KEYBOARD_FOCUS = (
    Qt.FocusReason.TabFocusReason,
    Qt.FocusReason.BacktabFocusReason,
    Qt.FocusReason.ShortcutFocusReason,
)
# A janela perder e recuperar o foco não muda como a pessoa chegou ao cabeçalho.
_FOCUS_RESTORED = (
    Qt.FocusReason.ActiveWindowFocusReason,
    Qt.FocusReason.PopupFocusReason,
)


class _DSCollapsibleHeader(QAbstractButton):
    """Cabeçalho clicável do card, desenhado a partir do estado dele."""

    def __init__(self, card: "DSCollapsibleCard") -> None:
        super().__init__()
        self._card = card
        self._keyboard_focus = False
        self._image: DSImage | None = None
        self._font = _TITLE_STYLE.to_qfont()
        self.setFixedHeight(_HEADER_HEIGHT)
        self.setFocusPolicy(Qt.FocusPolicy.StrongFocus)
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.setSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Fixed)

    def set_image(self, image: DSImage | None) -> None:
        # Reduzida uma vez só: `sized` devolve uma imagem nova, que recarregaria a cada pintura.
        self._image = (
            image.sized(_ICON_SIZE, _ICON_SIZE)
            if image is not None and not image.is_icon
            else image
        )

    def _title_left(self) -> int:
        left = _PADDING_H + _ICON_SIZE
        if self._image is not None:
            left += _CHEVRON_GAP + _ICON_SIZE
        return left + _TITLE_GAP

    def _mark_width(self, metrics: QFontMetrics) -> int:
        return metrics.horizontalAdvance(_REQUIRED_MARK) if self._card.required else 0

    @override
    def sizeHint(self) -> QSize:
        metrics = QFontMetrics(self._font, self)
        width = (
            self._title_left()
            + metrics.horizontalAdvance(self._card.title.upper())
            + self._mark_width(metrics)
            + _PADDING_H
        )
        return QSize(width, _HEADER_HEIGHT)

    @override
    def minimumSizeHint(self) -> QSize:
        return QSize(self._title_left() + _PADDING_H, _HEADER_HEIGHT)

    @override
    def paintEvent(self, event: QPaintEvent) -> None:
        card = self._card
        enabled = self.isEnabled()
        palette = card.palette
        color = palette.color(_TITLE_STYLE.role) if enabled else palette.text_disabled
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        painter.setRenderHint(QPainter.RenderHint.TextAntialiasing)
        top = (self.height() - _ICON_SIZE) // 2
        paint_icon(
            painter,
            QRectF(_PADDING_H, top, _ICON_SIZE, _ICON_SIZE),
            DSIcon.CHEVRON_DOWN if card.expanded else DSIcon.CHEVRON_RIGHT,
            _ICON_SIZE,
            color,
        )
        if self._image is not None:
            self._paint_image(painter, self._image, top, color)

        painter.setFont(self._font)
        metrics = QFontMetrics(self._font, self)
        left = self._title_left()
        available = max(self.width() - left - self._mark_width(metrics) - _PADDING_H, 0)
        title = card.title.upper()
        if metrics.horizontalAdvance(title) > available:
            title = metrics.elidedText(title, Qt.TextElideMode.ElideRight, available)
        alignment = Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter
        painter.setPen(color)
        painter.drawText(QRectF(left, 0, available, self.height()), alignment, title)
        if card.required:
            left += metrics.horizontalAdvance(title)
            painter.setPen(DSStatusType.ERROR.color if enabled else color)
            painter.drawText(
                QRectF(left, 0, self._mark_width(metrics), self.height()),
                alignment,
                _REQUIRED_MARK,
            )

        if self.hasFocus() and self._keyboard_focus:
            painter.setPen(QPen(palette.border_focus, _RING_WIDTH))
            painter.setBrush(Qt.BrushStyle.NoBrush)
            painter.drawRoundedRect(
                QRectF(self.rect()).adjusted(
                    _RING_WIDTH, _RING_WIDTH, -_RING_WIDTH, -_RING_WIDTH
                ),
                LAYOUT.radius6,
                LAYOUT.radius6,
            )

    def _paint_image(
        self, painter: QPainter, image: DSImage, top: int, color: QColor
    ) -> None:
        rect = QRectF(
            _PADDING_H + _ICON_SIZE + _CHEVRON_GAP, top, _ICON_SIZE, _ICON_SIZE
        )
        if image.is_icon:
            # A cor só vale para o ícone que não trouxe a dele.
            paint_icon(
                painter, rect, image.icon_glyph, _ICON_SIZE, image.icon_color or color
            )
            return
        pixmap = image.pixmap
        if pixmap is not None:
            half = pixmap.deviceIndependentSize() / 2
            painter.drawPixmap(
                rect.center() - QPointF(half.width(), half.height()), pixmap
            )

    @override
    def focusInEvent(self, event: QFocusEvent) -> None:
        if event.reason() not in _FOCUS_RESTORED:
            self._keyboard_focus = event.reason() in _KEYBOARD_FOCUS
        super().focusInEvent(event)

    @override
    def mousePressEvent(self, event: QMouseEvent) -> None:
        self._keyboard_focus = False
        self.update()
        super().mousePressEvent(event)

    @override
    def keyPressEvent(self, event: QKeyEvent) -> None:
        self._keyboard_focus = True
        self.update()
        if event.key() in (Qt.Key.Key_Return, Qt.Key.Key_Enter):
            # Segurar a tecla alternaria o card sem parar.
            if not event.isAutoRepeat():
                self.click()
        else:
            super().keyPressEvent(event)


class DSCollapsibleCard(DSImageable, DSContainer):
    """Card com cabeçalho que mostra ou esconde o conteúdo.

    O cabeçalho inteiro alterna o card, por clique, Espaço ou Enter. Recolhido, o card ocupa só a
    altura do cabeçalho. `status` colore a borda; a imagem mantém a cor que recebeu em `DSImage`.
    `expanded_changed` é emitido quando o estado muda, pela pessoa ou pelo código.

    O card assume a posse do `content`: ao trocar ou remover, o anterior é destruído, então não o
    reutilize.

    Quando usar:
        - Para dividir um formulário longo em partes que a pessoa abre e fecha.

    Quando evitar:
        - Para um quadro que fica sempre aberto: use `DSContainer` com `DSSectionHeader`.
        - Para alternar entre visões do mesmo assunto: use `DSTabs`.

    Acessibilidade:
        - O cabeçalho entra na ordem do Tab e mostra o anel de foco só quando o foco vem do teclado.
        - O nome acessível é o título, e a descrição diz "Expandido" ou "Recolhido".
        - A cor da borda só reforça o status: o problema precisa estar escrito no conteúdo.

    Args:
        content: Widget livre exibido abaixo do cabeçalho.
        image: Imagem entre a seta e o título.
        required: Marca o título com um asterisco.

    ```python
    card = DSCollapsibleCard("Cliente", DSTextInput("Nome"), required=True)
    card.set_status(DSStatusType.ERROR)
    ```
    """

    expanded_changed = pyqtSignal(bool)

    _IDENTIFIER_PARTS = (DSIdentifierPart.HEADER,)

    def __init__(
        self,
        title: str,
        content: QWidget | None = None,
        image: DSImage | None = None,
        expanded: bool = True,
        status: DSStatusType | None = None,
        required: bool = False,
        palette: DSPalette | None = None,
        parent=None,
        *,
        identifier: str | None = None,
    ) -> None:
        # O construtor do container já aplica o estilo, que lê o status.
        self._status = status
        super().__init__(palette=palette, parent=parent)
        self._init_imageable(image)
        self._title = title
        self._expanded = expanded
        self._required = required
        self.setSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Maximum)

        self._header = _DSCollapsibleHeader(self)
        self._header.set_image(image)
        self._header.clicked.connect(self.toggle)
        self._slot = _DSWidgetSlot()
        self._body = QWidget()
        body_layout = QVBoxLayout(self._body)
        body_layout.setContentsMargins(
            _PADDING_H, _BODY_PADDING_TOP, _PADDING_H, _BODY_PADDING_BOTTOM
        )
        body_layout.addWidget(self._slot)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)
        layout.addWidget(self._header)
        layout.addWidget(self._body)

        self.set_content(content)
        self._describe()
        self._init_identifier(identifier)

    # ── API pública ──────────────────────────────────────────────────────────

    @property
    def title(self) -> str:
        """Título como informado; o cabeçalho o exibe em maiúsculas."""
        return self._title

    def set_title(self, title: str) -> None:
        """Atualiza o título."""
        self._title = title
        self._describe()

    @property
    def content(self) -> QWidget | None:
        """Widget abaixo do cabeçalho, ou `None`."""
        return self._slot.widget

    def set_content(self, content: QWidget | None) -> None:
        """Troca o conteúdo; `None` remove. O card assume a posse e destrói o anterior."""
        self._slot.set_widget(content)
        self._sync_body()

    @property
    def expanded(self) -> bool:
        """Se o conteúdo está à mostra."""
        return self._expanded

    def set_expanded(self, expanded: bool) -> None:
        """Mostra ou esconde o conteúdo."""
        if expanded == self._expanded:
            return
        self._expanded = expanded
        self._sync_body()
        self._describe()
        self.expanded_changed.emit(expanded)

    def toggle(self) -> None:
        """Alterna entre expandido e recolhido."""
        self.set_expanded(not self._expanded)

    @property
    def status(self) -> DSStatusType | None:
        """Status que colore a borda, ou `None`."""
        return self._status

    def set_status(self, status: DSStatusType | None) -> None:
        """Define a cor da borda pelo status; `None` volta à borda normal."""
        if status == self._status:
            return
        self._status = status
        self._apply_style()

    @property
    def required(self) -> bool:
        """Se o título leva o asterisco de obrigatório."""
        return self._required

    def set_required(self, required: bool) -> None:
        """Liga ou desliga o asterisco de obrigatório."""
        self._required = required
        self._describe()

    # ── Qt ───────────────────────────────────────────────────────────────────

    @override
    def sizeHint(self) -> QSize:
        # A política Maximum limita a altura ao sizeHint, então ele precisa contar o conteúdo que
        # quebra linha na largura atual.
        hint = super().sizeHint()
        if self.width() > 0 and self.hasHeightForWidth():
            hint.setHeight(self.heightForWidth(self.width()))
        return hint

    @override
    def resizeEvent(self, event: QResizeEvent) -> None:
        super().resizeEvent(event)
        if event.size().width() != event.oldSize().width():
            self.updateGeometry()

    # ── Interno ──────────────────────────────────────────────────────────────

    def _sync_body(self) -> None:
        # Sem conteúdo, o corpo deixaria só o respiro abaixo do cabeçalho.
        self._body.setVisible(self._expanded and self.content is not None)

    def _describe(self) -> None:
        self._header.setAccessibleName(self._title)
        self._header.setAccessibleDescription(
            "Expandido" if self._expanded else "Recolhido"
        )
        self._header.updateGeometry()
        self._header.update()

    @override
    def _update_mask(self) -> None:
        # A máscara serrilhada comeria os cantos da borda colorida pelo status, e nada aqui
        # precisa de recorte: o cabeçalho é transparente e o corpo tem margem.
        pass

    @override
    def _border_color(self) -> QColor:
        return self._status.color if self._status else super()._border_color()

    @override
    def _apply_image(self) -> None:
        self._header.set_image(self.image)
        self._describe()

    @override
    def _apply_palette(self) -> None:
        super()._apply_palette()
        self._header.update()

    @override
    def _apply_identifier(self, identifier: str | None) -> None:
        super()._apply_identifier(identifier)
        ds_apply_part_name(self._header, identifier, DSIdentifierPart.HEADER)
