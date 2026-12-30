"""Linha do `DSNotice`."""

from typing import override

from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QHBoxLayout


class _DSNoticeLayout(QHBoxLayout):
    """Linha do aviso, que só disputa espaço na horizontal."""

    @override
    def expandingDirections(self) -> Qt.Orientation:
        # As molas internas fariam o aviso dividir a altura da tela com uma tabela ao lado.
        return Qt.Orientation.Horizontal
