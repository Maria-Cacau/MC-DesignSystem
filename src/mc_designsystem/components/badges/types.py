from enum import Enum

from PyQt6.QtGui import QFont

from maria_cacau.design_system.v6.tokens import (LAYOUT, TYPOGRAPHY,
                                                 DSFontFamily,
                                                 DSTypographyToken)


class DSBadgeSize(Enum):
    MD = "md"
    SM = "sm"

    @property
    def font(self) -> DSTypographyToken:
        match self:
            case DSBadgeSize.SM:
                return TYPOGRAPHY.nav_group
            case _:
                return DSTypographyToken(DSFontFamily.SANS, 11, QFont.Weight.Medium)

    @property
    def padding_h(self) -> int:
        return LAYOUT.space4 if self is DSBadgeSize.SM else LAYOUT.space8

    @property
    def padding_v(self) -> int:
        return 0 if self is DSBadgeSize.SM else 2

    @property
    def dot_size(self) -> int:
        return 4 if self is DSBadgeSize.SM else 6
