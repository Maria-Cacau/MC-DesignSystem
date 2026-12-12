from dataclasses import replace

import pytest
from PyQt6.QtCore import QSize
from PyQt6.QtGui import QColor, QPixmap

from mc_designsystem.components import DSAvatar, DSAvatarProfile, DSImage
from mc_designsystem.components.avatars.avatar import initials_from_name
from mc_designsystem.tokens import DSLabelStyle, DSPalette

DARK = DSPalette.dark_brand()


@pytest.fixture
def image():
    pixmap = QPixmap(20, 20)
    pixmap.fill(QColor("red"))
    return DSImage.from_pixmap(pixmap)


@pytest.fixture
def make_avatar(qtbot):
    def build(*args, **kwargs):
        avatar = DSAvatar(*args, **kwargs)
        qtbot.addWidget(avatar)
        return avatar

    return build


@pytest.fixture
def make_profile(qtbot):
    def build(*args, **kwargs):
        profile = DSAvatarProfile(*args, **kwargs)
        qtbot.addWidget(profile)
        profile.show()
        return profile

    return build


@pytest.mark.parametrize(
    ("name", "expected"),
    [
        ("Maria", "M"),
        ("Maria Cacau", "MC"),
        ("Maria da Cacau", "MC"),
        ("  maria    cacau  ", "MC"),
        ("élida Ângela", "ÉÂ"),
        ("", ""),
        ("   ", ""),
    ],
    ids=[
        "one-word",
        "two-words",
        "three-words",
        "extra-spaces-lowercase",
        "accents",
        "empty",
        "blank",
    ],
)
def test_initials_from_name(name, expected):
    assert initials_from_name(name) == expected


def test_avatar_has_fixed_size(make_avatar):
    avatar = make_avatar(initials="MC")
    assert avatar.size() == QSize(38, 38)
    assert avatar.minimumSize() == avatar.maximumSize() == QSize(38, 38)


@pytest.mark.parametrize(
    ("kwargs", "expected"),
    [
        ({"initials": "mc"}, "MC"),
        ({"initials": "abc"}, "AB"),
        ({"name": "Maria Cacau"}, "MC"),
        ({"initials": "XY", "name": "Maria Cacau"}, "XY"),
        ({}, ""),
        ({"initials": "", "name": "Ana Lima"}, "AL"),
    ],
    ids=[
        "explicit-uppercased",
        "explicit-truncated",
        "from-name",
        "explicit-wins",
        "no-data",
        "empty-explicit-falls-back",
    ],
)
def test_initials(make_avatar, kwargs, expected):
    assert make_avatar(**kwargs).initials == expected


def test_image_is_kept_and_does_not_erase_initials(make_avatar, image):
    avatar = make_avatar(name="Maria Cacau", image=image)
    assert avatar.image is image
    assert avatar.initials == "MC"


def test_set_name_keeps_explicit_initials(make_avatar):
    avatar = make_avatar(initials="MC")
    avatar.set_name("João Silva")
    assert avatar.initials == "MC"


def test_set_initials_none_falls_back_to_name(make_avatar):
    avatar = make_avatar(initials="MC")
    avatar.set_name("João Silva")
    avatar.set_initials(None)
    assert avatar.initials == "JS"
    assert avatar.name == "João Silva"


def test_set_initials_and_image(make_avatar, image):
    avatar = make_avatar(initials="MC")
    avatar.set_initials("ab")
    assert avatar.initials == "AB"
    avatar.set_image(image)
    assert avatar.image is image
    avatar.set_image(None)
    assert avatar.image is None


def test_palette_default_set_and_reset(make_avatar):
    avatar = make_avatar(initials="MC")
    assert avatar.palette == DSPalette()
    avatar.set_palette(DARK)
    assert avatar.palette == DARK
    avatar.set_palette(None)
    assert avatar.palette == DSPalette()


def test_profile_title_and_subtitle(make_profile):
    profile = make_profile("Maria Cacau", "Gestão de pedidos")
    assert profile.title == "Maria Cacau"
    assert profile.subtitle == "Gestão de pedidos"
    assert profile.avatar.initials == "MC"


def test_profile_derives_initials_from_title(make_profile):
    assert make_profile("Maria Cacau").avatar.initials == "MC"


def test_profile_without_subtitle_hides_the_line(make_profile):
    profile = make_profile("Maria Cacau")
    assert not profile._subtitle_label.isVisibleTo(profile)


def test_set_subtitle_shows_and_none_hides(make_profile):
    profile = make_profile("Maria Cacau")
    profile.set_subtitle("Admin")
    assert profile._subtitle_label.isVisibleTo(profile)
    assert profile.subtitle == "Admin"
    profile.set_subtitle(None)
    assert not profile._subtitle_label.isVisibleTo(profile)
    assert profile.subtitle is None


def test_set_title_updates_avatar_initials(make_profile):
    profile = make_profile("Maria Cacau")
    profile.set_title("João Silva")
    assert profile.title == "João Silva"
    assert profile.avatar.initials == "JS"


def test_profile_set_initials_reaches_avatar(make_profile):
    profile = make_profile("Maria Cacau")
    profile.set_initials("ZZ")
    assert profile.avatar.initials == "ZZ"


def test_profile_set_image_reaches_avatar(make_profile, image):
    profile = make_profile("Maria Cacau")
    profile.set_image(image)
    assert profile.image is image
    assert profile.avatar.image is image


def test_profile_image_in_constructor(make_profile, image):
    assert make_profile("A", image=image).avatar.image is image


def test_profile_set_palette_propagates(make_profile):
    profile = make_profile("Maria Cacau", "Admin")
    profile.set_palette(DARK)
    assert profile.avatar.palette == DARK
    assert profile._title_label.palette == DARK
    assert profile._subtitle_label.palette == DARK


def test_profile_text_styles(make_profile):
    profile = make_profile("Maria Cacau", "Gestão de pedidos")
    assert profile._title_label._style == DSLabelStyle.body_strong
    assert profile._subtitle_label._style == DSLabelStyle.overline_sm_subtle
    assert profile._subtitle_label.text().isupper()


def test_profile_layout_has_gap_and_no_margin(make_profile):
    profile = make_profile("Maria Cacau")
    assert profile._layout.spacing() == 10
    assert profile._layout.contentsMargins().left() == 0


def test_profile_palette_change_with_custom_accent_reaches_avatar(make_profile):
    profile = make_profile("Maria Cacau")
    custom = replace(DARK, accent=QColor("#112233"))
    profile.set_palette(custom)
    assert profile.avatar.palette.accent == QColor("#112233")
