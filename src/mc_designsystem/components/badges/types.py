"""Tamanhos do `DSBadge`."""

from enum import Enum

from PyQt6.QtGui import QFont

from mc_designsystem.tokens import LAYOUT, TYPOGRAPHY, DSFontFamily, DSTypographyToken


class DSBadgeSize(Enum):
    """Tamanho do `DSBadge`: `MD` é o padrão e `SM` a versão compacta, com fonte, margens e dot menores."""

    MD = "md"
    SM = "sm"

    @property
    def font(self) -> DSTypographyToken:
        """Tipografia do texto."""
        match self:
            case DSBadgeSize.SM:
                return TYPOGRAPHY.nav_group
            case _:
                return DSTypographyToken(DSFontFamily.SANS, 11, QFont.Weight.Medium)

    @property
    def padding_h(self) -> int:
        """Margem horizontal interna."""
        return LAYOUT.space4 if self is DSBadgeSize.SM else LAYOUT.space8

    @property
    def padding_v(self) -> int:
        """Margem vertical interna."""
        return 0 if self is DSBadgeSize.SM else 2

    @property
    def dot_size(self) -> int:
        """Diâmetro do dot."""
        return 4 if self is DSBadgeSize.SM else 6
