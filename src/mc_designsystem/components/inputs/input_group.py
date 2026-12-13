"""Grupo de campos de entrada com botões de ação."""

from collections.abc import Sequence
from typing import override

from PyQt6.QtCore import QEvent, Qt
from PyQt6.QtWidgets import (
    QWIDGETSIZE_MAX,
    QHBoxLayout,
    QLineEdit,
    QPlainTextEdit,
    QSizePolicy,
    QVBoxLayout,
    QWidget,
)

from mc_designsystem.tokens import LAYOUT, DSPalette

from ..buttons import DSButton, DSButtonWidth
from ..containers import DSContainer
from ..types import DSSizeMode
from .base import DSInputBase
from .text_input import DSTextInput

_PADDING_H = 18
_PADDING_V = LAYOUT.space14
_SPACING = LAYOUT.space14

_SUBMIT_KEYS = (Qt.Key.Key_Return, Qt.Key.Key_Enter)


class DSInputGroup(DSContainer):
    """Contêiner que dispõe campos e botões numa linha, como um formulário de filtro.

    Os `inputs` vêm primeiro, seguidos das `actions`; os `trailing` ficam no fim da linha, depois do
    espaço que sobra. Os botões se alinham à moldura dos campos. Enter num campo aciona o
    `submit_action`; a área de texto fica de fora, porque nela Enter quebra linha.

    Quando usar:
        - Para um filtro ou formulário curto numa linha, com os campos e o botão que os usa.

    Quando evitar:
        - Para formulário longo: empilhe os campos.

    Acessibilidade:
        - Enter num campo aciona o `submit_action`, menos na área de texto.
        - Tab segue a ordem da tela: campos, ações e `trailing`.

    Args:
        inputs: Campos, da esquerda para a direita.

    ```python
    search = DSButton("Consultar")
    filters = DSInputGroup([DSDateInput("De"), DSDateInput("Até")], [search])
    filters.set_submit_action(search)
    ```
    """

    def __init__(
        self,
        inputs: Sequence[DSInputBase],
        actions: Sequence[DSButton],
        trailing: Sequence[DSButton] = (),
        palette: DSPalette | None = None,
        parent=None,
        *,
        identifier: str | None = None,
    ) -> None:
        super().__init__(palette=palette, identifier=identifier, parent=parent)
        self._inputs = list(inputs)
        self._actions = tuple(actions)
        self._trailing = tuple(trailing)
        self._button_width = DSButtonWidth.AUTO
        self._submit_action: DSButton | None = None
        self._width_mode = DSSizeMode.FILL
        self._aligned: list[QWidget] = []

        layout = QHBoxLayout(self)
        layout.setContentsMargins(_PADDING_H, _PADDING_V, _PADDING_H, _PADDING_V)
        layout.setSpacing(_SPACING)
        for field in self._inputs:
            field.setSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Fixed)
            layout.addWidget(field, 0, Qt.AlignmentFlag.AlignTop)
        for button in actions:
            layout.addWidget(self._aligned_slot(button), 0, Qt.AlignmentFlag.AlignTop)
        layout.addStretch(0)
        self._stretch_index = layout.count() - 1
        for button in trailing:
            layout.addWidget(self._aligned_slot(button), 0, Qt.AlignmentFlag.AlignTop)

        for field in self._inputs:
            self._install_submit(field)
        self._apply_button_width()
        self._apply_width_mode()

    # ── API pública ──────────────────────────────────────────────────────────

    @property
    def actions(self) -> tuple[DSButton, ...]:
        """Botões que acompanham os campos."""
        return self._actions

    @property
    def trailing(self) -> tuple[DSButton, ...]:
        """Botões posicionados no fim da linha."""
        return self._trailing

    @property
    def button_width(self) -> DSButtonWidth:
        """Regra de largura aplicada a todos os botões do grupo; `AUTO` por padrão."""
        return self._button_width

    def set_button_width(self, width: DSButtonWidth) -> None:
        """Aplica a regra de largura a todos os botões."""
        self._button_width = width
        self._apply_button_width()

    @property
    def submit_action(self) -> DSButton | None:
        """Botão acionado pelo Enter nos campos, ou `None`."""
        return self._submit_action

    def set_submit_action(self, button: DSButton | None) -> None:
        """Define o botão acionado pelo Enter nos campos."""
        self._submit_action = button

    @property
    def width_mode(self) -> DSSizeMode:
        """Regra de largura do grupo; `FILL` por padrão."""
        return self._width_mode

    def set_width_mode(self, mode: DSSizeMode) -> None:
        """Troca a regra de largura; `FIXED` congela a largura atual."""
        self._width_mode = mode
        self._apply_width_mode()

    # ── Alinhamento ──────────────────────────────────────────────────────────

    def _aligned_slot(self, button: DSButton) -> QWidget:
        slot = QWidget()
        column = QVBoxLayout(slot)
        column.setContentsMargins(0, 0, 0, 0)
        column.addWidget(button)
        column.addStretch(1)
        self._aligned.append(slot)
        return slot

    def _sync_alignment(self) -> None:
        top = max((field.field_top for field in self._inputs), default=0)
        for slot in self._aligned:
            slot.layout().setContentsMargins(0, top, 0, 0)

    @override
    def showEvent(self, event) -> None:
        self._sync_alignment()
        super().showEvent(event)

    @override
    def sizeHint(self):
        self._sync_alignment()
        return super().sizeHint()

    def _apply_button_width(self) -> None:
        for button in (*self._actions, *self._trailing):
            button.width_mode = self._button_width
        self.layout().invalidate()

    # ── Largura ──────────────────────────────────────────────────────────────

    def _apply_width_mode(self) -> None:
        fills = self._width_mode is not DSSizeMode.FIT
        self.layout().setStretch(self._stretch_index, 1 if fills else 0)
        self.setMinimumWidth(0)
        self.setMaximumWidth(QWIDGETSIZE_MAX)
        match self._width_mode:
            case DSSizeMode.FILL:
                self.setSizePolicy(
                    QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed
                )
            case DSSizeMode.FIT:
                self.setSizePolicy(QSizePolicy.Policy.Maximum, QSizePolicy.Policy.Fixed)
            case DSSizeMode.FIXED:
                self.setSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)
                self.setFixedWidth(self.width())
        self.layout().invalidate()
        self.updateGeometry()

    # ── Enter ────────────────────────────────────────────────────────────────

    def _install_submit(self, field: DSInputBase) -> None:
        if isinstance(field, DSTextInput):
            field.submitted.connect(self._submit)
            return
        editor = field.focusProxy()
        if isinstance(editor, QPlainTextEdit):
            return
        editor.installEventFilter(self)
        for child in editor.findChildren(QLineEdit):
            child.installEventFilter(self)

    def _submit(self, *_) -> None:
        if self._submit_action is not None:
            self._submit_action.click()

    @override
    def eventFilter(self, watched, event) -> bool:
        if event.type() == QEvent.Type.KeyPress and event.key() in _SUBMIT_KEYS:
            self._submit()
            return True
        return super().eventFilter(watched, event)
