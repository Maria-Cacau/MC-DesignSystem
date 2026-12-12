import re

import pytest
from PyQt6.QtGui import QColor

from mc_designsystem.components import DSBadge, DSBadgeSize
from mc_designsystem.tokens import (
    TYPOGRAPHY,
    DSPalette,
    DSStatusType,
    qss_color,
)

BLUE = QColor("#2474CF")


@pytest.fixture
def make(qtbot):
    def build(*args, **kwargs):
        badge = DSBadge(*args, **kwargs)
        qtbot.addWidget(badge)
        return badge

    return build


def test_defaults(make):
    badge = make("Novo")
    assert badge.text == "Novo"
    assert badge.status is None
    assert badge.accent is None
    assert badge.dot is True
    assert badge.size is DSBadgeSize.MD
    assert badge.palette == DSPalette()


def test_palette_from_status(make):
    assert make("x", status=DSStatusType.ERROR).palette == DSStatusType.ERROR.palette


def test_palette_from_accent(make):
    assert make("x", accent=BLUE).palette == DSPalette.from_accent(BLUE)


def test_status_wins_over_accent(make):
    badge = make("x", status=DSStatusType.ERROR, accent=BLUE)
    assert badge.palette == DSStatusType.ERROR.palette


def test_palette_wins_over_status(make):
    custom = DSPalette(fill=BLUE)
    badge = make("x", status=DSStatusType.ERROR, palette=custom)
    assert badge.palette is custom


def test_set_status_recomputes_palette(make):
    badge = make("x", status=DSStatusType.ERROR)
    badge.set_status(DSStatusType.WARNING)
    assert badge.palette == DSStatusType.WARNING.palette
    badge.set_status(None)
    assert badge.palette == DSPalette()


def test_clearing_status_falls_back_to_accent(make):
    badge = make("x", status=DSStatusType.ERROR, accent=BLUE)
    badge.set_status(None)
    assert badge.palette == DSPalette.from_accent(BLUE)


def test_set_accent_recomputes_palette(make):
    badge = make("x")
    badge.set_accent(BLUE)
    assert badge.palette == DSPalette.from_accent(BLUE)


def test_custom_palette_is_not_overwritten_by_set_status(make):
    custom = DSPalette(fill=BLUE)
    badge = make("x", palette=custom)
    badge.set_status(DSStatusType.ERROR)
    assert badge.palette is custom
    assert badge.status is DSStatusType.ERROR


def test_set_palette_none_returns_to_derived_palette(make):
    badge = make("x", status=DSStatusType.ERROR, palette=DSPalette(fill=BLUE))
    badge.set_palette(None)
    assert badge.palette == DSStatusType.ERROR.palette


def test_dot_flag(make):
    badge = make("x", dot=False)
    assert badge.dot is False
    badge.set_dot(True)
    assert badge.dot is True


def test_dot_and_text_use_on_tint(make):
    badge = make("x", status=DSStatusType.ERROR)
    palette = badge.palette
    assert badge._dot.color == palette.on_tint
    assert qss_color(palette.on_tint) in badge._label.styleSheet()


def test_background_uses_tint(make):
    badge = make("x", status=DSStatusType.ERROR)
    assert qss_color(badge.palette.tint) in badge.styleSheet()


def test_set_text(make):
    badge = make("x")
    badge.set_text("Pago")
    assert badge.text == "Pago"


@pytest.mark.parametrize(
    ("size", "font", "padding_h", "padding_v", "dot"),
    [
        (DSBadgeSize.MD, (11, 500), 8, 2, 6),
        (DSBadgeSize.SM, (TYPOGRAPHY.nav_group.size_pt, 700), 4, 0, 4),
    ],
    ids=["md", "sm"],
)
def test_size_tokens(size, font, padding_h, padding_v, dot):
    assert (size.font.size_pt, int(size.font.weight)) == font
    assert size.padding_h == padding_h
    assert size.padding_v == padding_v
    assert size.dot_size == dot


@pytest.mark.parametrize("size", list(DSBadgeSize), ids=lambda s: s.name)
def test_size_is_applied_to_layout_and_dot(make, size):
    badge = make("x", size=size)
    margins = badge.layout().contentsMargins()
    assert (margins.left(), margins.right()) == (size.padding_h, size.padding_h)
    assert (margins.top(), margins.bottom()) == (size.padding_v, size.padding_v)
    assert badge._dot.diameter == size.dot_size


def test_pill_radius_is_half_of_the_height(make):
    badge = make("Novo")
    badge.show()
    badge.resize(badge.sizeHint())
    radius = int(re.search(r"border-radius: (\d+)px", badge.styleSheet()).group(1))
    assert radius == min(badge.height(), badge.sizeHint().height()) // 2


def test_small_badge_is_shorter_than_medium(make):
    assert make("x", size=DSBadgeSize.SM).sizeHint().height() < (
        make("x", size=DSBadgeSize.MD).sizeHint().height()
    )


def test_width_grows_with_text(make):
    assert make("a").sizeHint().width() < make("a much longer text").sizeHint().width()
