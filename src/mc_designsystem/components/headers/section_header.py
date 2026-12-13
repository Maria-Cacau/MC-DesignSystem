"""Cabeçalho de seção com ações."""

from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QHBoxLayout, QWidget

from mc_designsystem.helpers import (
    DSIdentifiable,
    DSIdentifierPart,
    DSStyleRole,
    ds_part_name,
    ds_set_style_role,
    ds_style_selector,
)
from mc_designsystem.tokens import LAYOUT, DSLabelStyle, DSPalette, qss_color

from ..label import DSLabel
from ..palette import DSPaletteable

_PADDING_BOTTOM = LAYOUT.space8
_ACTIONS_GAP = LAYOUT.space8


class DSSectionHeader(DSPaletteable, DSIdentifiable, QWidget):
    """Cabeçalho de seção: título em overline à esquerda e ações à direita, com linha na base.

    `title` pode ser alterado depois de criado. As ações entram por `add_action`,
    em qualquer quantidade, da esquerda para a direita. A margem externa abaixo
    do cabeçalho é espaçamento do layout de quem consome.

    Quando usar:
        - Para nomear uma parte da tela e juntar as ações dela.

    Quando evitar:
        - Para o título da tela: use `DSLabel` com o estilo `title`.

    Acessibilidade:
        - As ações entram na ordem do Tab, da esquerda para a direita.

    ```python
    header = DSSectionHeader("Pedidos")
    header.add_action(DSButton("Novo"))
    ```
    """

    _IDENTIFIER_PARTS = (DSIdentifierPart.TITLE,)

    def __init__(
        self,
        title: str,
        palette: DSPalette | None = None,
        parent=None,
        *,
        identifier: str | None = None,
    ) -> None:
        super().__init__(parent)
        self._setup_palette(palette)
        ds_set_style_role(self, DSStyleRole.SECTION_HEADER)
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        self._apply_border()

        self._title = title
        self._title_label = DSLabel(title, DSLabelStyle.overline, palette=self.palette)
        self._actions = QHBoxLayout()
        self._actions.setContentsMargins(0, 0, 0, 0)
        self._actions.setSpacing(_ACTIONS_GAP)

        layout = QHBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, _PADDING_BOTTOM)
        layout.addWidget(self._title_label, 1)
        layout.addLayout(self._actions)
        layout.setAlignment(
            self._actions, Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter
        )
        self._init_identifier(identifier)

    # ── API pública ──────────────────────────────────────────────────────────

    @property
    def title(self) -> str:
        """Título como informado; o label o exibe em maiúsculas."""
        # O texto do label é a versão maiúscula e truncada, não o original.
        return self._title

    @title.setter
    def title(self, title: str) -> None:
        self._title = title
        self._title_label.setText(title)

    def _apply_identifier(self, identifier: str | None) -> None:
        super()._apply_identifier(identifier)
        self._title_label.set_identifier(
            ds_part_name(identifier, DSIdentifierPart.TITLE)
        )

    def _apply_palette(self) -> None:
        self._apply_border()
        self._title_label.set_palette(self.palette)

    def _apply_border(self) -> None:
        # Seletor por papel de estilo: um seletor de tipo cascateia a borda para os
        # filhos (QLabel herda de QFrame).
        self.setStyleSheet(
            f"{ds_style_selector(DSStyleRole.SECTION_HEADER)} {{ border-bottom: 1px solid {qss_color(self.palette.border_subtle)}; }}"
        )

    def add_action(self, widget: QWidget) -> None:
        """Acrescenta um widget (tipicamente um `DSButton`) à direita das ações existentes."""
        self._actions.addWidget(widget, 0, Qt.AlignmentFlag.AlignVCenter)
