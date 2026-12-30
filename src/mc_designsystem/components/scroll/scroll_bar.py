"""Barra de rolagem do DS."""

from typing import override

from PyQt6.QtCore import QSize, Qt
from PyQt6.QtGui import QShowEvent
from PyQt6.QtWidgets import QAbstractScrollArea, QScrollBar

from mc_designsystem.helpers import DSHoverable, DSIdentifiable
from mc_designsystem.tokens import DSPalette, qss_color

from ..palette import DSPaletteable

_BAR_THICKNESS = 10
_THUMB_REST = 6
_THUMB_ACTIVE = 8
_THUMB_MIN = 24
_RADIUS = 4
_HOVER_PROPERTY = "dsHover"
# O canto entre as duas barras não é um widget: só a folha de estilo da área o alcança.
_CORNER_STYLE = "QAbstractScrollArea::corner { background: transparent; border: none; }"


class DSScrollBar(DSPaletteable, DSIdentifiable, DSHoverable, QScrollBar):
    """Barra de rolagem do DS, para qualquer widget do Qt que já rola, como uma lista ou um texto.

    `ds_scrollbar_setup` troca as barras vertical e horizontal do widget. A folha de estilo fica só na
    barra, então não pesa no conteúdo que rola. A barra escurece quando o mouse entra nela, em cima da
    alça e ao arrastar.

    Quando usar:
        - Para um widget do Qt que já rola: `QListWidget`, `QTreeView`, `QTextEdit`.

    Quando evitar:
        - Para uma tela ou um conteúdo qualquer que precisa rolar: use `DSScrollArea`, que já vem com
          a barra.
        - Em `DSTable`, `DSBarChart`, `DSAreaInput` e `DSSelectInput`: eles já usam a barra.

    Acessibilidade:
        - Não recebe foco: as setas, Page Up e Page Down funcionam com o foco no widget que rola.

    ```python
    orders = QListWidget()
    ds_scrollbar_setup(orders)
    ```
    """

    def __init__(
        self,
        orientation: Qt.Orientation,
        palette: DSPalette | None = None,
        parent=None,
        *,
        identifier: str | None = None,
    ) -> None:
        super().__init__(orientation, parent)
        self._setup_palette(palette)
        self.setProperty(_HOVER_PROPERTY, False)
        self._is_styled = False
        self._init_identifier(identifier)

    @override
    def sizeHint(self) -> QSize:
        # A área mede a barra escondida para montar o layout, antes de a folha de estilo existir.
        hint = super().sizeHint()
        if self.orientation() is Qt.Orientation.Vertical:
            hint.setWidth(_BAR_THICKNESS)
        else:
            hint.setHeight(_BAR_THICKNESS)
        return hint

    @override
    def showEvent(self, event: QShowEvent) -> None:
        # Só a barra que aparece paga a folha de estilo: a maioria das áreas nunca mostra a sua.
        if not self._is_styled:
            self._is_styled = True
            self._apply_palette()
        super().showEvent(event)

    def _apply_palette(self) -> None:
        if not self._is_styled:
            return
        self.setStyleSheet(_bar_style(self.palette, self.orientation()))

    @override
    def _on_hover_changed(self) -> None:
        if self.property(_HOVER_PROPERTY) == self.is_hovered:
            return
        self.setProperty(_HOVER_PROPERTY, self.is_hovered)
        style = self.style()
        style.unpolish(self)
        style.polish(self)
        self.update()


def ds_scrollbar_setup(
    area: QAbstractScrollArea, palette: DSPalette | None = None
) -> None:
    """Põe uma `DSScrollBar` na vertical e na horizontal da `area`, nas cores da `palette`.

    Chamar de novo só troca as cores. Defina antes a folha de estilo e a política de rolagem da `area`:
    a que rola nos dois sentidos ganha uma regra para o canto entre as barras.
    """
    vertical, horizontal = area.verticalScrollBar(), area.horizontalScrollBar()
    if isinstance(vertical, DSScrollBar):
        vertical.set_palette(palette)
    else:
        area.setVerticalScrollBar(DSScrollBar(Qt.Orientation.Vertical, palette))
    if isinstance(horizontal, DSScrollBar):
        horizontal.set_palette(palette)
    else:
        area.setHorizontalScrollBar(DSScrollBar(Qt.Orientation.Horizontal, palette))
    scrolls_both_ways = (
        area.horizontalScrollBarPolicy() is not Qt.ScrollBarPolicy.ScrollBarAlwaysOff
    )
    if scrolls_both_ways and _CORNER_STYLE not in area.styleSheet():
        area.setStyleSheet(area.styleSheet() + _CORNER_STYLE)


def _orientation_style(
    palette: DSPalette,
    name: str,
    thickness: str,
    length: str,
    inset: str,
    inset_hot: str,
) -> str:
    rest, hot = _THUMB_REST // 2, _THUMB_ACTIVE // 2
    bar = f"QScrollBar:{name}"
    handle = f"QScrollBar::handle:{name}"
    grown = f'QScrollBar[{_HOVER_PROPERTY}="true"]::handle:{name}'
    return (
        f"{bar} {{ background: transparent; {thickness}: {_BAR_THICKNESS}px; margin: 0; border-radius: {_RADIUS}px; }}"
        f'{bar}[{_HOVER_PROPERTY}="true"] {{ background: {qss_color(palette.surface_subtle)}; }}'
        f"{handle} {{ background: {qss_color(palette.border)}; border-radius: {rest}px; "
        f"margin: {inset}; {length}: {_THUMB_MIN}px; }}"
        f"{grown} {{ background: {qss_color(palette.text_subtle)}; border-radius: {hot}px; margin: {inset_hot}; }}"
        f"{handle}:hover {{ background: {qss_color(palette.text_muted)}; border-radius: {hot}px; margin: {inset_hot}; }}"
        f"{handle}:pressed {{ background: {qss_color(palette.fill)}; border-radius: {hot}px; margin: {inset_hot}; }}"
        f"QScrollBar::add-line:{name}, QScrollBar::sub-line:{name} {{ {thickness}: 0; }}"
        f"QScrollBar::add-page:{name}, QScrollBar::sub-page:{name} {{ background: transparent; }}"
    )


def _bar_style(palette: DSPalette, orientation: Qt.Orientation) -> str:
    """Folha de estilo de uma barra sem setas: a haste tem 6px, ou 8px no hover e no arrasto."""
    inset = (_BAR_THICKNESS - _THUMB_REST) // 2
    inset_hot = (_BAR_THICKNESS - _THUMB_ACTIVE) // 2
    if orientation is Qt.Orientation.Vertical:
        return _orientation_style(
            palette,
            "vertical",
            "width",
            "min-height",
            f"0 {inset}px",
            f"0 {inset_hot}px",
        )
    return _orientation_style(
        palette, "horizontal", "height", "min-width", f"{inset}px 0", f"{inset_hot}px 0"
    )
