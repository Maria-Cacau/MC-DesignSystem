"""Espaço que recebe um widget livre de quem consome."""

from PyQt6.QtWidgets import QHBoxLayout, QWidget


class _DSWidgetSlot(QWidget):
    """Espaço para um widget livre, escondido enquanto está vazio.

    Assume a posse do widget: ao trocar ou remover, o anterior é destruído.
    """

    def __init__(self) -> None:
        super().__init__()
        self._widget: QWidget | None = None
        self._layout = QHBoxLayout(self)
        self._layout.setContentsMargins(0, 0, 0, 0)
        self.setVisible(False)

    @property
    def widget(self) -> QWidget | None:
        """Widget em exibição, ou `None`."""
        return self._widget

    def set_widget(self, widget: QWidget | None) -> None:
        """Troca o widget e destrói o anterior; `None` remove."""
        if widget is self._widget:
            return
        if self._widget is not None:
            self._layout.removeWidget(self._widget)
            self._widget.setParent(None)
            self._widget.deleteLater()
        self._widget = widget
        if widget is not None:
            self._layout.addWidget(widget)
        self.setVisible(widget is not None)
