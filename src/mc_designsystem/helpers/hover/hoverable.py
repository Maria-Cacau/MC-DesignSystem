"""Mixin que acompanha o hover e a pressão do mouse sobre um widget."""

from PyQt6.QtCore import QEvent, Qt
from PyQt6.QtGui import QHideEvent, QMouseEvent


class DSHoverable:
    """Mixin de widgets que reagem ao mouse em cima ou pressionado.

    Acompanha `is_hovered` e `is_pressed` a partir dos eventos de entrada, saída, clique e soltura, sempre
    chamando o `super()` para manter o comportamento do Qt. Ao esconder o widget ou desabilitá-lo,
    zera os dois estados, pois o Qt não envia a saída do mouse nem a soltura nesses casos. A cada
    mudança de hover chama `_on_hover_changed` e a cada mudança de pressão chama `_on_press_changed`;
    por padrão os dois só redesenham o widget, e o host sobrescreve o gancho para reagir de outro jeito.
    O host lista o mixin antes da classe Qt nas bases.
    """

    _hovered = False
    _pressed = False

    @property
    def is_hovered(self) -> bool:
        """Se o mouse está sobre o widget."""
        return self._hovered

    @property
    def is_pressed(self) -> bool:
        """Se o botão esquerdo do mouse está pressionado sobre o widget."""
        return self._pressed

    def enterEvent(self, event: QEvent) -> None:
        """Marca o hover e repassa o evento ao Qt."""
        self._set_interaction(hovered=True)
        super().enterEvent(event)

    def leaveEvent(self, event: QEvent) -> None:
        """Desmarca o hover e repassa o evento ao Qt."""
        self._set_interaction(hovered=False)
        super().leaveEvent(event)

    def mousePressEvent(self, event: QMouseEvent) -> None:
        """Marca a pressão com o botão esquerdo e repassa o evento ao Qt."""
        if event.button() == Qt.MouseButton.LeftButton:
            self._set_interaction(pressed=True)
        super().mousePressEvent(event)

    def mouseReleaseEvent(self, event: QMouseEvent) -> None:
        """Desmarca a pressão com o botão esquerdo e repassa o evento ao Qt."""
        if event.button() == Qt.MouseButton.LeftButton:
            self._set_interaction(pressed=False)
        super().mouseReleaseEvent(event)

    def hideEvent(self, event: QHideEvent) -> None:
        """Zera hover e pressão e repassa o evento ao Qt."""
        self._set_interaction(hovered=False, pressed=False)
        super().hideEvent(event)

    def changeEvent(self, event: QEvent) -> None:
        """Zera hover e pressão quando o widget é desabilitado e repassa o evento ao Qt."""
        if event.type() == QEvent.Type.EnabledChange and not self.isEnabled():
            self._set_interaction(hovered=False, pressed=False)
        super().changeEvent(event)

    def _on_hover_changed(self) -> None:
        self.update()

    def _on_press_changed(self) -> None:
        self.update()

    def _set_interaction(
        self, hovered: bool | None = None, pressed: bool | None = None
    ) -> None:
        hovered = self._hovered if hovered is None else hovered
        pressed = self._pressed if pressed is None else pressed
        if (hovered, pressed) == (self._hovered, self._pressed):
            return
        hover_changed = hovered != self._hovered
        press_changed = pressed != self._pressed
        self._hovered, self._pressed = hovered, pressed
        if hover_changed:
            self._on_hover_changed()
        if press_changed:
            self._on_press_changed()
