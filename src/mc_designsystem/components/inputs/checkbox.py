"""Lista de caixas de seleção do design system."""

from collections.abc import Hashable, Iterable, Sequence

from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtWidgets import QBoxLayout, QWidget

from mc_designsystem.components.types import DSOption
from mc_designsystem.helpers import (
    DSIdentifiable,
    DSIdentifierPart,
    ds_apply_part_name,
    ds_unique_segments,
)
from mc_designsystem.helpers.selection import DSSelectable
from mc_designsystem.tokens import LAYOUT, DSPalette

from ..palette import DSPaletteable
from ._checkbox_item import _DSCheckboxItem

_VERTICAL_SPACING = LAYOUT.space8
_HORIZONTAL_SPACING = LAYOUT.space16


class DSCheckbox(DSPaletteable, DSSelectable, DSIdentifiable, QWidget):
    """Lista de caixas de seleção a partir de `options`, na vertical por padrão.

    A seleção vem de `DSSelectable`: única ou múltipla, com ou sem estado vazio, e `selection_changed`
    emite a tupla de opções marcadas. Clicar no texto marca a caixa, a menos que
    `set_label_clickable(False)`.

    Quando usar:
        - Para marcar nenhuma, uma ou várias opções que valem ao salvar.

    Quando evitar:
        - Para uma escolha única entre muitas: use `DSSelectInput`.
        - Para um filtro que age na hora, com poucas opções: use `DSSegmented`.

    Acessibilidade:
        - Espaço marca a caixa com foco, e Tab vai para a próxima.
        - O leitor de tela fala o texto da opção e se ela está marcada.

    ```python
    carriers = DSCheckbox([DSOption("courier", "Motoboy"), DSOption("mail", "SEDEX")])
    carriers.selection_changed.connect(apply_filter)
    ```
    """

    _IDENTIFIER_PARTS = (DSIdentifierPart.ITEM,)

    selection_changed = pyqtSignal(tuple)

    def __init__(
        self,
        options: Sequence[DSOption],
        palette: DSPalette | None = None,
        parent=None,
        *,
        identifier: str | None = None,
    ) -> None:
        super().__init__(parent)
        self._setup_palette(palette)
        self._init_selectable((), True, True)
        self._label_clickable = True
        self._boxes: dict[Hashable, _DSCheckboxItem] = {}
        self._layout = QBoxLayout(QBoxLayout.Direction.TopToBottom, self)
        self._layout.setContentsMargins(0, 0, 0, 0)
        self._layout.setSpacing(_VERTICAL_SPACING)
        self.set_options(options)
        self._init_identifier(identifier)

    # ── API pública ──────────────────────────────────────────────────────────

    def set_checked(self, options: Iterable[DSOption | Hashable]) -> None:
        """Marca as opções indicadas, por opção ou chave."""
        self.set_selected(options)

    def _apply_identifier(self, identifier: str | None) -> None:
        super()._apply_identifier(identifier)
        if identifier is not None:
            ds_unique_segments(list(self._boxes))
        for key, box in self._boxes.items():
            ds_apply_part_name(box, identifier, DSIdentifierPart.ITEM, key)

    def _apply_palette(self) -> None:
        for box in self._boxes.values():
            box.set_palette(self.palette)

    def set_label_clickable(self, clickable: bool) -> None:
        """Define se clicar no texto também marca a caixa."""
        self._label_clickable = clickable
        for box in self._boxes.values():
            box.set_label_clickable(clickable)

    def set_orientation(self, orientation: Qt.Orientation) -> None:
        """Dispõe as caixas na vertical ou na horizontal, com o espaçamento de cada uma."""
        horizontal = orientation == Qt.Orientation.Horizontal
        self._layout.setDirection(
            QBoxLayout.Direction.LeftToRight
            if horizontal
            else QBoxLayout.Direction.TopToBottom
        )
        self._layout.setSpacing(
            _HORIZONTAL_SPACING if horizontal else _VERTICAL_SPACING
        )

    # ── Hooks da seleção ─────────────────────────────────────────────────────

    def _on_options_changed(self) -> None:
        if len(self._boxes) != len(self.options) or any(
            key != option.key
            for key, option in zip(self._boxes, self.options, strict=False)
        ):
            self._rebuild()
        for option in self.options:
            self._boxes[option.key].setEnabled(option.enabled)
        self._apply_identifier(self._identifier)

    def _on_selection_changed(self) -> None:
        self._sync()

    # ── Interno ──────────────────────────────────────────────────────────────

    def _rebuild(self) -> None:
        while self._layout.count():
            item = self._layout.takeAt(0)
            if item.widget() is not None:
                ds_apply_part_name(item.widget(), None)
                item.widget().deleteLater()
        self._boxes = {}
        for option in self.options:
            box = _DSCheckboxItem(option.text, palette=self.palette)
            box.set_label_clickable(self._label_clickable)
            box.clicked.connect(
                lambda _checked=False, k=option.key: self._on_clicked(k)
            )
            self._boxes[option.key] = box
            self._layout.addWidget(box)
        self._layout.addStretch(1)
        self._sync()

    def _on_clicked(self, key: Hashable) -> None:
        self.toggle(key)
        self._sync()

    def _sync(self) -> None:
        chosen = {option.key for option in self.selected_options}
        for key, box in self._boxes.items():
            box.blockSignals(True)
            box.setChecked(key in chosen)
            box.blockSignals(False)
            box.update()
