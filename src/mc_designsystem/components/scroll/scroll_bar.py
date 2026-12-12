"""Barra de rolagem do DS e o QSS que a estiliza."""

from typing import override

from PyQt6.QtCore import QEvent, Qt
from PyQt6.QtWidgets import QAbstractScrollArea, QScrollBar

from mc_designsystem.helpers import DSIdentifiable
from mc_designsystem.tokens import DSPalette, qss_color

_BAR_THICKNESS = 10
_THUMB_REST = 6
_THUMB_ACTIVE = 8
_THUMB_MIN = 24
_RADIUS = 4
_HOVER_PROPERTY = "dsHover"


class DSScrollBar(DSIdentifiable, QScrollBar):
    """Barra de rolagem do DS: expõe o hover da trilha como propriedade `dsHover` para o QSS.

    O estilo vem de `ds_scrollbar_style`, aplicado no widget que contém a barra.
    """

    def __init__(
        self,
        orientation: Qt.Orientation,
        parent=None,
        *,
        identifier: str | None = None,
    ) -> None:
        super().__init__(orientation, parent)
        self.setProperty(_HOVER_PROPERTY, False)
        self._init_identifier(identifier)

    @override
    def enterEvent(self, event) -> None:
        super().enterEvent(event)
        self._set_hover(True)

    @override
    def leaveEvent(self, event: QEvent) -> None:
        super().leaveEvent(event)
        self._set_hover(False)

    def _set_hover(self, hover: bool) -> None:
        self.setProperty(_HOVER_PROPERTY, hover)
        style = self.style()
        style.unpolish(self)
        style.polish(self)
        self.update()


def ds_scrollbar_setup(area: QAbstractScrollArea) -> None:
    """Troca as barras vertical e horizontal da `area` por `DSScrollBar`; repetir a chamada não faz nada."""
    if not isinstance(area.verticalScrollBar(), DSScrollBar):
        area.setVerticalScrollBar(DSScrollBar(Qt.Orientation.Vertical))
    if not isinstance(area.horizontalScrollBar(), DSScrollBar):
        area.setHorizontalScrollBar(DSScrollBar(Qt.Orientation.Horizontal))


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


def ds_scrollbar_style(palette: DSPalette) -> str:
    """QSS das barras vertical e horizontal sem setas, nas cores da `palette`.

    A haste tem 6px (8px no hover e no arrasto) numa barra de 10px. Aplicar no widget que contém a
    área de rolagem, depois de `ds_scrollbar_setup`.
    """
    inset, inset_hot = (
        (_BAR_THICKNESS - _THUMB_REST) // 2,
        (_BAR_THICKNESS - _THUMB_ACTIVE) // 2,
    )
    return _orientation_style(
        palette, "vertical", "width", "min-height", f"0 {inset}px", f"0 {inset_hot}px"
    ) + _orientation_style(
        palette, "horizontal", "height", "min-width", f"{inset}px 0", f"{inset_hot}px 0"
    )
