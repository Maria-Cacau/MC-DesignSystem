"""Scenarios of DSStatusType (tokens/_status.py):

- Enum members
- Color is status foreground token
- Background is status background token
- Palette is a ds palette
- Palette tint pair
- Palette fill pair
- Palette keeps neutral roles
"""

import pytest

from mc_designsystem.tokens import COLORS, DSPalette, DSStatusType

STATUS_TOKENS = {
    DSStatusType.SUCCESS: (COLORS.status_success_fg, COLORS.status_success_bg),
    DSStatusType.WARNING: (COLORS.status_warning_fg, COLORS.status_warning_bg),
    DSStatusType.ERROR: (COLORS.status_error_fg, COLORS.status_error_bg),
    DSStatusType.INFO: (COLORS.status_info_fg, COLORS.status_info_bg),
}


statuses = pytest.mark.parametrize("status", list(DSStatusType), ids=lambda s: s.value)


class TestStatusType:
    def test_enum_members(self):
        # When / Then
        assert list(DSStatusType) == [
            DSStatusType.SUCCESS,
            DSStatusType.WARNING,
            DSStatusType.ERROR,
            DSStatusType.INFO,
        ]

    @statuses
    def test_color_is_status_foreground_token(self, status):
        # When / Then
        assert status.color == STATUS_TOKENS[status][0]

    @statuses
    def test_background_is_status_background_token(self, status):
        # When / Then
        assert status.background == STATUS_TOKENS[status][1]

    @statuses
    def test_palette_is_a_ds_palette(self, status):
        # When / Then
        assert isinstance(status.palette, DSPalette)

    @statuses
    def test_palette_tint_pair(self, status):
        # When / Then
        assert status.palette.tint == status.background
        assert status.palette.on_tint == status.color

    @statuses
    def test_palette_fill_pair(self, status):
        # When / Then
        assert status.palette.fill == status.palette.fill_hover == status.color

    @statuses
    def test_palette_keeps_neutral_roles(self, status):
        # When / Then
        assert status.palette.surface == DSPalette().surface
        assert status.palette.text == DSPalette().text
