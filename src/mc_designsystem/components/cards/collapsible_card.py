"""Card que recolhe o conteúdo pelo cabeçalho."""

from typing import override

from PyQt6.QtCore import QSize, pyqtSignal
from PyQt6.QtGui import QColor, QResizeEvent
from PyQt6.QtWidgets import QSizePolicy, QVBoxLayout, QWidget

from mc_designsystem.helpers import DSIdentifierPart, ds_apply_part_name
from mc_designsystem.tokens import (
    LAYOUT,
    DSPalette,
    DSStatusType,
)

from .._widget_slot import _DSWidgetSlot
from ..containers import DSContainer
from ..images.image import DSImage
from ..images.imageable import DSImageable
from ._internal.collapsible_header import PADDING_H, _DSCollapsibleHeader

_BODY_PADDING_TOP = LAYOUT.space4
_BODY_PADDING_BOTTOM = LAYOUT.space20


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
            PADDING_H, _BODY_PADDING_TOP, PADDING_H, _BODY_PADDING_BOTTOM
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
