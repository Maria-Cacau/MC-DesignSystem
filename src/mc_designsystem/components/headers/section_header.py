from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QHBoxLayout, QWidget

from maria_cacau.design_system.v6.tokens import COLORS, LAYOUT, DSLabelStyle

from ..label import DSLabel

_OBJECT_NAME    = "DSSectionHeader"
_PADDING_BOTTOM = LAYOUT.space8
_ACTIONS_GAP    = LAYOUT.space8


class DSSectionHeader(QWidget):
    """Cabeçalho de seção: título em overline à esquerda e ações à direita, com linha na base.

    `title` pode ser alterado depois de criado. As ações entram por `add_action`,
    em qualquer quantidade, da esquerda para a direita. A margem externa abaixo
    do cabeçalho é espaçamento do layout de quem consome.
    """

    def __init__(self, title: str, parent=None) -> None:
        super().__init__(parent)
        self.setObjectName(_OBJECT_NAME)
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        # Seletor por objectName: um seletor de tipo cascateia a borda para os
        # filhos (QLabel herda de QFrame).
        self.setStyleSheet(
            f"#{_OBJECT_NAME} {{ border-bottom: 1px solid {COLORS.border_subtle.name()}; }}"
        )

        self._title       = title
        self._title_label = DSLabel(title, DSLabelStyle.overline)
        self._actions     = QHBoxLayout()
        self._actions.setContentsMargins(0, 0, 0, 0)
        self._actions.setSpacing(_ACTIONS_GAP)

        layout = QHBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, _PADDING_BOTTOM)
        layout.addWidget(self._title_label, 1)
        layout.addLayout(self._actions)
        layout.setAlignment(self._actions, Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)

    # ── API pública ──────────────────────────────────────────────────────────

    @property
    def title(self) -> str:
        # O texto do label é a versão maiúscula e truncada, não o original.
        return self._title

    @title.setter
    def title(self, title: str) -> None:
        self._title = title
        self._title_label.setText(title)

    def add_action(self, widget: QWidget) -> None:
        """Acrescenta um widget (tipicamente um `DSButton`) à direita das ações existentes."""
        self._actions.addWidget(widget, 0, Qt.AlignmentFlag.AlignVCenter)
