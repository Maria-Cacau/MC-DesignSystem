from collections.abc import Hashable, Sequence

from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QColor
from PyQt6.QtWidgets import QButtonGroup, QFrame, QVBoxLayout, QWidget

from maria_cacau.design_system.v6.tokens import (COLORS, LAYOUT, LabelStyle,
                                                 with_alpha)

from ..label import DSLabel
from .nav_item import _NavItemButton
from .types import DSNavGroup, DSNavItem

_OBJECT_NAME = "DSSidebar"

_WIDTH         = 220
_DIVIDER_ALPHA = 0.08


class DSSidebar(QFrame):
    """Barra lateral de navegação: header opcional, grupos e itens de seleção exclusiva.

    Os itens empilham no topo; o espaço restante fica vazio. `item_selected`
    emite a chave do item (qualquer hashável) só em clique do usuário, nunca em `set_current`.
    """

    item_selected = pyqtSignal(object)

    def __init__(
        self,
        header: QWidget | None = None,
        groups: Sequence[DSNavGroup] = (),
        group_spacing: int = LAYOUT.space12,
        parent=None,
    ) -> None:
        super().__init__(parent)
        self.setObjectName(_OBJECT_NAME)
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        self.setFixedWidth(_WIDTH)
        self.setStyleSheet(
            f"#{_OBJECT_NAME} {{ background-color: {COLORS.bg_brand.name()}; border: none; }}"
        )

        self._buttons: dict[Hashable, _NavItemButton] = {}
        self._group_labels: list[DSLabel] = []
        self._group_spacing = group_spacing
        self._header: QWidget | None = None
        self._divider: QFrame | None = None
        self._group = QButtonGroup(self)
        self._group.setExclusive(True)

        self._layout = QVBoxLayout(self)
        self._layout.setContentsMargins(LAYOUT.space8, LAYOUT.space8, LAYOUT.space8, LAYOUT.space8)
        self._layout.setSpacing(LAYOUT.space4)
        self._layout.setAlignment(Qt.AlignmentFlag.AlignTop)

        self.set_header(header)
        for group in groups:
            self.add_group(group.title, group.items)

    # ── API pública ──────────────────────────────────────────────────────────

    @property
    def current_key(self) -> Hashable | None:
        checked = self._group.checkedButton()
        for key, button in self._buttons.items():
            if button is checked:
                return key
        return None

    @property
    def group_spacing(self) -> int:
        return self._group_spacing

    def set_group_spacing(self, spacing: int) -> None:
        """Espaço entre o fim de um bloco e o rótulo do grupo seguinte."""
        self._group_spacing = spacing
        for label in self._group_labels:
            self._apply_group_margins(label)

    def add_group(self, title: str | None, items: Sequence[DSNavItem]) -> None:
        if title is not None:
            label = DSLabel(title, LabelStyle.nav_group)
            self._apply_group_margins(label)
            self._group_labels.append(label)
            self._layout.addWidget(label)
        for item in items:
            self._add_item(item)

    def set_current(self, key: Hashable) -> None:
        """Ignora chaves desconhecidas e itens desabilitados."""
        button = self._buttons.get(key)
        if button is not None and button.isEnabled():
            button.setChecked(True)

    def set_item_enabled(self, key: Hashable, enabled: bool) -> None:
        self._buttons[key].setEnabled(enabled)

    def set_item_tag(self, key: Hashable, text: str | None, color: QColor | None = None) -> None:
        """`text=None` remove a tag; `color` é o fundo da pílula."""
        self._buttons[key].set_tag(text, color)

    # ── Interno ──────────────────────────────────────────────────────────────

    def _add_item(self, item: DSNavItem) -> None:
        if item.key in self._buttons:
            raise ValueError(f"Chave duplicada na sidebar: {item.key!r}")
        button = _NavItemButton(item.text, item.icon, item.tag, item.tag_color)
        button.setEnabled(item.enabled)
        self._buttons[item.key] = button
        self._group.addButton(button)
        button.clicked.connect(lambda _checked=False, k=item.key: self.item_selected.emit(k))
        self._layout.addWidget(button)

    def _apply_group_margins(self, label: DSLabel) -> None:
        top = max(0, self._group_spacing - self._layout.spacing())
        label.setContentsMargins(LAYOUT.space8, top, LAYOUT.space8, LAYOUT.space4)

    def set_header(self, header: QWidget | None) -> None:
        """Slot no topo, com divisor abaixo. `None` remove o header e o divisor."""
        for widget in (self._header, self._divider):
            if widget is not None:
                self._layout.removeWidget(widget)
                widget.deleteLater()
        self._header = header
        self._divider = None
        if header is None:
            return
        self._divider = _make_divider()
        self._layout.insertWidget(0, header)
        self._layout.insertWidget(1, self._divider)


def _make_divider() -> QFrame:
    divider = QFrame()
    divider.setObjectName("DSSidebarDivider")
    divider.setFixedHeight(1)
    c = with_alpha(COLORS.fg_inverse, _DIVIDER_ALPHA)
    divider.setStyleSheet(
        f"#DSSidebarDivider {{ background-color: rgba({c.red()}, {c.green()}, {c.blue()}, {c.alpha()}); border: none; }}"
    )
    return divider
