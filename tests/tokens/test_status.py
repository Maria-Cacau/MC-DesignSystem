import pytest

from mc_designsystem.tokens import COLORS, DSPalette, DSStatusType

STATUS_TOKENS = {
    DSStatusType.SUCCESS: (COLORS.status_success_fg, COLORS.status_success_bg),
    DSStatusType.WARNING: (COLORS.status_warning_fg, COLORS.status_warning_bg),
    DSStatusType.ERROR: (COLORS.status_error_fg, COLORS.status_error_bg),
    DSStatusType.INFO: (COLORS.status_info_fg, COLORS.status_info_bg),
}

statuses = pytest.mark.parametrize("status", list(DSStatusType), ids=lambda s: s.value)


def test_enum_members():
    assert list(DSStatusType) == [
        DSStatusType.SUCCESS,
        DSStatusType.WARNING,
        DSStatusType.ERROR,
        DSStatusType.INFO,
    ]


@statuses
def test_color_is_status_foreground_token(status):
    assert status.color == STATUS_TOKENS[status][0]


@statuses
def test_background_is_status_background_token(status):
    assert status.background == STATUS_TOKENS[status][1]


@statuses
def test_palette_is_a_ds_palette(status):
    assert isinstance(status.palette, DSPalette)


@statuses
def test_palette_tint_pair(status):
    assert status.palette.tint == status.background
    assert status.palette.on_tint == status.color


@statuses
def test_palette_fill_pair(status):
    assert status.palette.fill == status.palette.fill_hover == status.color


@statuses
def test_palette_keeps_neutral_roles(status):
    assert status.palette.surface == DSPalette().surface
    assert status.palette.text == DSPalette().text
