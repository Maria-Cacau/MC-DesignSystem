"""Estado vazio centralizado."""

from collections.abc import Sequence
from typing import override

from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont
from PyQt6.QtWidgets import QBoxLayout, QHBoxLayout, QLabel, QVBoxLayout, QWidget

from mc_designsystem.helpers import (
    DSIdentifierPart,
    DSStyleRole,
    ds_apply_part_name,
    ds_part_name,
    ds_set_style_role,
    ds_style_selector,
)
from mc_designsystem.tokens import (
    LAYOUT,
    TYPOGRAPHY,
    DSIcon,
    DSIconSize,
    DSPalette,
    qss_color,
)

from ..buttons import DSButton
from ..containers import DSContainer, DSContainerStyle
from ..images._image_label import DSImageLabel
from ..images.image import DSImage
from ..images.imageable import DSImageable

_PADDING_V = 2 * LAYOUT.space20
_PADDING_H = LAYOUT.space20
_ICON_GAP = LAYOUT.space12
_MESSAGE_GAP = LAYOUT.space4
_ACTIONS_GAP = LAYOUT.space16
_ACTIONS_SPACING = LAYOUT.space8

_TITLE_FONT = TYPOGRAPHY.subtitle

_CENTER = Qt.AlignmentFlag.AlignHCenter


class DSEmptyState(DSImageable, DSContainer):
    """Estado vazio centralizado: ícone, título e mensagem opcionais, e uma linha de ações.

    Por padrão não tem borda nem fundo, como nas telas reais; `bordered=True`
    desenha a casca (fundo e borda) do container, sem sombra. Sem `image`, mostra o ícone padrão de
    monitor.

    `actions` são os botões centralizados abaixo da mensagem, lado a lado ou empilhados conforme
    `actions_orientation`; o estado vazio assume a posse deles e, sem nenhum, a área fica oculta. `set_actions` troca todos e destrói os anteriores.

    Quando usar:
        - Para uma lista ou tela sem conteúdo, dizendo o que falta e como começar.

    Quando evitar:
        - Para um erro: use `DSNotice`.
        - Enquanto os dados carregam: use `DSLoading`, `DSProgressBar` ou o `LOADING` do botão.

    Acessibilidade:
        - O título precisa fazer sentido sem o ícone.
        - Os botões de `actions` entram na ordem do Tab.

    ```python
    empty = DSEmptyState("Nenhum pedido", "Os pedidos aparecem aqui.", actions=[DSButton("Novo pedido")])
    ```
    """

    _IDENTIFIER_PARTS = (
        DSIdentifierPart.ICON,
        DSIdentifierPart.TITLE,
        DSIdentifierPart.MESSAGE,
        DSIdentifierPart.ACTIONS,
    )

    def __init__(
        self,
        title: str,
        message: str | None = None,
        image: DSImage | None = None,
        bordered: bool = False,
        palette: DSPalette | None = None,
        parent=None,
        *,
        actions: Sequence[DSButton] | None = None,
        actions_orientation: Qt.Orientation = Qt.Orientation.Horizontal,
        identifier: str | None = None,
    ) -> None:
        super().__init__(
            _style_for(bordered),
            shadow=False,
            bordered=bordered,
            palette=palette,
            parent=parent,
        )
        self._init_imageable(image)
        self._icon_label = DSImageLabel(
            image or DSImage.from_icon(DSIcon.MONITOR),
            DSIconSize.LG,
            self.palette.text_subtle,
        )

        self._title_label = self._build_label(
            title, _TITLE_FONT.to_qfont(), DSStyleRole.EMPTY_STATE_TITLE
        )
        self._message_label = self._build_label(
            message or "",
            TYPOGRAPHY.caption.to_qfont(),
            DSStyleRole.EMPTY_STATE_MESSAGE,
        )
        self._apply_label_colors()
        self._message_label.setVisible(message is not None)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(_PADDING_H, _PADDING_V, _PADDING_H, _PADDING_V)
        layout.setSpacing(0)
        layout.addWidget(self._icon_label, 0, _CENTER)
        layout.addSpacing(_ICON_GAP)
        layout.addWidget(self._title_label)
        layout.addSpacing(_MESSAGE_GAP)
        layout.addWidget(self._message_label)

        self._actions_slot = QWidget()
        ds_set_style_role(self._actions_slot, DSStyleRole.EMPTY_STATE_ACTIONS)
        self._actions_slot.setStyleSheet(
            f"{ds_style_selector(DSStyleRole.EMPTY_STATE_ACTIONS)} {{ background: transparent; border: none; }}"
        )
        self._actions_layout = QHBoxLayout(self._actions_slot)
        self._actions_layout.setContentsMargins(0, _ACTIONS_GAP, 0, 0)
        self._actions_layout.setSpacing(_ACTIONS_SPACING)
        self._actions_slot.setVisible(False)
        layout.addWidget(self._actions_slot, 0, _CENTER)
        self._actions: tuple[DSButton, ...] = ()
        self.set_actions(actions)
        self.set_actions_orientation(actions_orientation)

        self._apply_image()
        self._init_identifier(identifier)

    # ── API pública ──────────────────────────────────────────────────────────

    def set_title(self, title: str) -> None:
        """Atualiza o título."""
        self._title_label.setText(title)

    def set_message(self, message: str | None) -> None:
        """`None` oculta a linha da mensagem."""
        self._message_label.setText(message or "")
        self._message_label.setVisible(message is not None)

    @property
    def actions(self) -> tuple[DSButton, ...]:
        """Botões da linha de ações, na ordem de exibição."""
        return self._actions

    def set_actions(self, actions: Sequence[DSButton] | None) -> None:
        """Troca os botões da linha de ações; `None` ou vazio oculta a linha. Assume a posse e destrói os anteriores."""
        new = tuple(actions or ())
        for button in self._actions:
            if button not in new:
                self._actions_layout.removeWidget(button)
                button.setParent(None)
                button.deleteLater()
        for button in new:
            self._actions_layout.removeWidget(button)
            self._actions_layout.addWidget(button)
        self._actions = new
        self._actions_slot.setVisible(bool(new))

    @property
    def actions_orientation(self) -> Qt.Orientation:
        """Direção dos botões de ação: lado a lado (`Horizontal`) ou empilhados (`Vertical`)."""
        return self._actions_orientation

    def set_actions_orientation(self, orientation: Qt.Orientation) -> None:
        """Dispõe os botões de ação lado a lado ou empilhados, sempre centralizados."""
        self._actions_orientation = orientation
        self._actions_layout.setDirection(
            QBoxLayout.Direction.LeftToRight
            if orientation == Qt.Orientation.Horizontal
            else QBoxLayout.Direction.TopToBottom
        )

    @override
    def set_bordered(self, bordered: bool) -> None:
        self._style = _style_for(bordered)
        super().set_bordered(bordered)

    # ── Interno ──────────────────────────────────────────────────────────────

    def _apply_identifier(self, identifier: str | None) -> None:
        super()._apply_identifier(identifier)
        self._icon_label.set_identifier(ds_part_name(identifier, DSIdentifierPart.ICON))
        ds_apply_part_name(self._title_label, identifier, DSIdentifierPart.TITLE)
        ds_apply_part_name(self._message_label, identifier, DSIdentifierPart.MESSAGE)
        ds_apply_part_name(self._actions_slot, identifier, DSIdentifierPart.ACTIONS)

    def _apply_image(self) -> None:
        image = self.image
        if image is not None:
            self._icon_label.set_image(image)
        self._icon_label.setVisible(image is not None)
        self._sync_icon_gap()

    def _apply_palette(self) -> None:
        super()._apply_palette()
        self._icon_label.set_color(self.palette.text_subtle)
        self._apply_label_colors()

    def _apply_label_colors(self) -> None:
        for label, role, color in (
            (self._title_label, DSStyleRole.EMPTY_STATE_TITLE, self.palette.text_muted),
            (
                self._message_label,
                DSStyleRole.EMPTY_STATE_MESSAGE,
                self.palette.text_subtle,
            ),
        ):
            # Escopo por papel de estilo: o seletor de tipo cascatearia para os filhos.
            label.setStyleSheet(
                f"{ds_style_selector(role)} {{ color: {qss_color(color)}; }}"
            )

    def _build_label(self, text: str, font: QFont, role: DSStyleRole) -> QLabel:
        label = QLabel(text)
        ds_set_style_role(label, role)
        label.setFont(font)
        label.setWordWrap(True)
        label.setAlignment(Qt.AlignmentFlag.AlignHCenter | Qt.AlignmentFlag.AlignTop)
        return label

    def _sync_icon_gap(self) -> None:
        # O espaço fixo entre ícone e título só existe com ícone visível.
        layout = self.layout()
        item = layout.itemAt(1)
        item.spacerItem().changeSize(0, _ICON_GAP if self.image is not None else 0)
        layout.invalidate()


def _style_for(bordered: bool) -> DSContainerStyle:
    return DSContainerStyle.PLAIN if bordered else DSContainerStyle.TRANSPARENT
