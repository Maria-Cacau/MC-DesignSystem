"""Tipos de status e suas cores."""

from enum import Enum

from PyQt6.QtGui import QColor

from ._colors import COLORS
from ._palette import DSPalette


class DSStatusType(Enum):
    """Tipo semântico de status (sucesso, aviso, erro, informação), que define as cores de badge e notice."""

    SUCCESS = "success"
    WARNING = "warning"
    ERROR = "error"
    INFO = "info"

    @property
    def color(self) -> QColor:
        """Cor do texto e do ícone do status."""
        match self:
            case DSStatusType.SUCCESS:
                return COLORS.status_success_fg
            case DSStatusType.WARNING:
                return COLORS.status_warning_fg
            case DSStatusType.ERROR:
                return COLORS.status_error_fg
            case DSStatusType.INFO:
                return COLORS.status_info_fg

    @property
    def background(self) -> QColor:
        """Cor de fundo do status."""
        match self:
            case DSStatusType.SUCCESS:
                return COLORS.status_success_bg
            case DSStatusType.WARNING:
                return COLORS.status_warning_bg
            case DSStatusType.ERROR:
                return COLORS.status_error_bg
            case DSStatusType.INFO:
                return COLORS.status_info_bg

    @property
    def palette(self) -> DSPalette:
        """Paleta do status: `tint`/`on_tint` pintam badge e notice; `fill` serve a um botão de status."""
        return DSPalette(
            tint=QColor(self.background),
            on_tint=QColor(self.color),
            fill=QColor(self.color),
            fill_hover=QColor(self.color),
        )
