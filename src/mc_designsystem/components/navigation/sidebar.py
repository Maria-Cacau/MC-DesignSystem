"""Barra lateral de navegação do design system."""

from collections.abc import Hashable, Sequence
from typing import override

from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QColor, QPainter, QPaintEvent
from PyQt6.QtWidgets import QButtonGroup, QFrame, QVBoxLayout, QWidget

from mc_designsystem.helpers import (
    DSIdentifiable,
    DSIdentifierPart,
    ds_part_name,
    ds_unique_segments,
)
from mc_designsystem.tokens import (
    LAYOUT,
    DSLabelStyle,
    DSPalette,
    with_alpha,
)

from ..label import DSLabel
from ..palette import DSPaletteable
from .nav_item import _DSNavItemButton
from .types import DSNavGroup, DSNavItem

_WIDTH = 220
_DIVIDER_ALPHA = 0.08
_HEADER_PADDING = LAYOUT.space14


class _DSSidebarDivider(QWidget):
    """Linha de 1px entre o header e os itens."""

    def __init__(self, color: QColor) -> None:
        super().__init__()
        self._color = color
        self.setFixedHeight(1)

    def set_color(self, color: QColor) -> None:
        self._color = color
        self.update()

    @override
    def paintEvent(self, event: QPaintEvent) -> None:
        painter = QPainter(self)
        painter.fillRect(event.rect(), self._color)
        painter.end()


class DSSidebar(DSPaletteable, DSIdentifiable, QFrame):
    """Barra lateral de navegação: header opcional, grupos e itens de seleção exclusiva.

    Os itens empilham no topo; o espaço restante fica vazio. `item_selected`
    emite a chave do item (qualquer hashável) só em clique do usuário, nunca em `set_current`.
    A paleta padrão é `DSPalette.dark_brand()`: superfície escura com texto claro. `group_spacing`
    é o espaço entre o fim de um bloco e o rótulo do grupo seguinte.

    Quando usar:
        - Para as áreas principais do app, sempre visíveis.

    Quando evitar:
        - Para visões da mesma tela: use `DSTabs`.

    Acessibilidade:
        - As setas trocam o item, e Espaço abre o que está com foco.
        - O leitor de tela fala o texto de cada item.

    Args:
        header: Widget no topo da barra, como um `DSAvatarProfile`.
        groups: Grupos de itens, de cima para baixo.

    ```python
    sidebar = DSSidebar(
        header=logo,
        groups=[DSNavGroup("Pedidos", [DSNavItem(Page.LIST, "Lista"), DSNavItem(Page.NEW, "Novo")])],
    )
    sidebar.item_selected.connect(show_page)
    sidebar.set_current(Page.LIST)
    ```
    """

    _IDENTIFIER_PARTS = (DSIdentifierPart.ITEM,)

    item_selected = pyqtSignal(object)

    def __init__(
        self,
        header: QWidget | None = None,
        groups: Sequence[DSNavGroup] = (),
        group_spacing: int = LAYOUT.space12,
        palette: DSPalette | None = None,
        parent=None,
        *,
        identifier: str | None = None,
    ) -> None:
        super().__init__(parent)
        self._setup_palette(palette)
        self.setFixedWidth(_WIDTH)

        self._buttons: dict[Hashable, _DSNavItemButton] = {}
        self._group_labels: list[DSLabel] = []
        self._group_spacing = group_spacing
        self._header: QWidget | None = None
        self._header_area: QWidget | None = None
        self._divider: _DSSidebarDivider | None = None
        self._group = QButtonGroup(self)
        self._group.setExclusive(True)

        self._root = QVBoxLayout(self)
        self._root.setContentsMargins(0, 0, 0, 0)
        self._root.setSpacing(0)

        self._body = QWidget()
        self._layout = QVBoxLayout(self._body)
        self._layout.setContentsMargins(
            LAYOUT.space8, LAYOUT.space8, LAYOUT.space8, LAYOUT.space8
        )
        self._layout.setSpacing(LAYOUT.space4)
        self._layout.setAlignment(Qt.AlignmentFlag.AlignTop)
        self._root.addWidget(self._body, 1)

        self.set_header(header)
        for group in groups:
            self.add_group(group.title, group.items)
        self._init_identifier(identifier)

    # ── API pública ──────────────────────────────────────────────────────────

    @property
    def current_key(self) -> Hashable | None:
        """Chave do item ativo, ou `None` quando nenhum está marcado."""
        checked = self._group.checkedButton()
        for key, button in self._buttons.items():
            if button is checked:
                return key
        return None

    @property
    def group_spacing(self) -> int:
        """Espaço entre o fim de um bloco e o rótulo do grupo seguinte."""
        return self._group_spacing

    def set_group_spacing(self, spacing: int) -> None:
        """Define o espaço entre o fim de um bloco e o rótulo do grupo seguinte."""
        self._group_spacing = spacing
        for label in self._group_labels:
            self._apply_group_margins(label)

    def add_group(self, title: str | None, items: Sequence[DSNavItem]) -> None:
        """Acrescenta ao fim um grupo de itens; `title=None` os agrupa sem rótulo.

        Chave já usada, ou que gere nome repetido com o identificador, levanta `ValueError` e nada é
        acrescentado.
        """
        self._check_new_keys([item.key for item in items])
        if title is not None:
            label = DSLabel(title, DSLabelStyle.nav_group, palette=self.palette)
            self._apply_group_margins(label)
            self._group_labels.append(label)
            self._layout.addWidget(label)
        for item in items:
            self._add_item(item)
        self._apply_identifier(self._identifier)

    def set_current(self, key: Hashable) -> None:
        """Marca o item de `key` como ativo, sem emitir `item_selected`; chave desconhecida ou item desabilitado é ignorado."""
        button = self._buttons.get(key)
        if button is not None and button.isEnabled():
            button.setChecked(True)

    def set_item_enabled(self, key: Hashable, enabled: bool) -> None:
        """Habilita ou desabilita o item de `key`."""
        self._buttons[key].setEnabled(enabled)

    def _apply_identifier(self, identifier: str | None) -> None:
        super()._apply_identifier(identifier)
        if identifier is not None:
            ds_unique_segments(list(self._buttons))
        for key, button in self._buttons.items():
            button.set_identifier(ds_part_name(identifier, DSIdentifierPart.ITEM, key))

    def _apply_palette(self) -> None:
        self.update()
        for button in self._buttons.values():
            button.set_palette(self.palette)
        for label in self._group_labels:
            label.set_palette(self.palette)
        if self._divider is not None:
            self._divider.set_color(_divider_color(self.palette))
        self._inherit_header_palette()

    def _default_palette(self) -> DSPalette:
        return DSPalette.dark_brand()

    def set_item_tag(
        self, key: Hashable, text: str | None, color: QColor | None = None
    ) -> None:
        """`text=None` remove a tag; `color` é o fundo da pílula."""
        self._buttons[key].set_tag(text, color)

    # ── Qt ───────────────────────────────────────────────────────────────────

    @override
    def paintEvent(self, event: QPaintEvent) -> None:
        painter = QPainter(self)
        painter.fillRect(event.rect(), self.palette.surface)
        painter.end()

    # ── Interno ──────────────────────────────────────────────────────────────

    def _check_new_keys(self, new_keys: list[Hashable]) -> None:
        keys = [*self._buttons, *new_keys]
        if len(set(keys)) != len(keys):
            raise ValueError(f"Chave duplicada na sidebar: {new_keys!r}")
        if self._identifier is not None:
            ds_unique_segments(keys)

    def _add_item(self, item: DSNavItem) -> None:
        button = _DSNavItemButton(
            item.text, item.image, item.tag, item.tag_color, self.palette
        )
        button.setEnabled(item.enabled)
        self._buttons[item.key] = button
        self._group.addButton(button)
        button.clicked.connect(
            lambda _checked=False, k=item.key: self.item_selected.emit(k)
        )
        self._layout.addWidget(button)

    def _apply_group_margins(self, label: DSLabel) -> None:
        top = max(0, self._group_spacing - self._layout.spacing())
        label.setContentsMargins(LAYOUT.space8, top, LAYOUT.space8, LAYOUT.space4)

    def set_header(self, header: QWidget | None) -> None:
        """Slot no topo com padding de 14px e divisor abaixo; recebe a paleta da sidebar. `None` remove o header e o divisor."""
        for widget in (self._header_area, self._divider):
            if widget is not None:
                self._root.removeWidget(widget)
                widget.deleteLater()
        self._header = header
        self._header_area = None
        self._divider = None
        if header is None:
            return
        self._header_area = QWidget()
        area_layout = QVBoxLayout(self._header_area)
        area_layout.setContentsMargins(
            _HEADER_PADDING, _HEADER_PADDING, _HEADER_PADDING, _HEADER_PADDING
        )
        area_layout.addWidget(header)
        self._divider = _DSSidebarDivider(_divider_color(self.palette))
        self._root.insertWidget(0, self._header_area)
        self._root.insertWidget(1, self._divider)
        self._inherit_header_palette()

    def _inherit_header_palette(self) -> None:
        if isinstance(self._header, DSPaletteable):
            self._header.set_palette(self.palette)


def _divider_color(palette: DSPalette) -> QColor:
    return with_alpha(palette.fill, _DIVIDER_ALPHA)
