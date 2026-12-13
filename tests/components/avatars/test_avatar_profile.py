"""Scenarios of DSAvatarProfile (components/avatars/avatar_profile.py):

- Profile title and subtitle
- Profile derives initials from title
- Profile without subtitle hides the line
- Set subtitle shows and none hides
- Set title updates avatar initials
- Profile set initials reaches avatar
- Profile set image reaches avatar
- Profile image in constructor
- Profile set palette propagates
- Profile text styles
- Profile layout has gap and no margin
- Profile palette change with custom accent reaches avatar
- Identifier names avatar title and subtitle
- Set identifier none clears the parts
- Hidden subtitle is still named
"""

from dataclasses import replace

import pytest
from PyQt6.QtGui import QColor

from mc_designsystem.components import DSAvatar, DSAvatarProfile, DSLabel
from mc_designsystem.tokens import DSLabelStyle
from tests.support.values import DARK


@pytest.fixture
def make_profile(qtbot):
    def build(*args, **kwargs):
        profile = DSAvatarProfile(*args, **kwargs)
        qtbot.addWidget(profile)
        profile.show()
        return profile

    return build


class TestAvatarProfile:
    def test_profile_title_and_subtitle(self, make_profile):
        # When
        profile = make_profile("Maria Cacau", "Gestão de pedidos")
        # Then
        assert profile.title == "Maria Cacau"
        assert profile.subtitle == "Gestão de pedidos"
        assert profile.avatar.initials == "MC"

    def test_profile_derives_initials_from_title(self, make_profile):
        # When / Then
        assert make_profile("Maria Cacau").avatar.initials == "MC"

    def test_profile_without_subtitle_hides_the_line(self, make_profile):
        # When
        profile = make_profile("Maria Cacau")
        # Then
        assert not profile._subtitle_label.isVisibleTo(profile)

    def test_set_subtitle_shows_and_none_hides(self, make_profile):
        # Given
        profile = make_profile("Maria Cacau")
        # When
        profile.set_subtitle("Admin")
        # Then
        assert profile._subtitle_label.isVisibleTo(profile)
        assert profile.subtitle == "Admin"
        # When
        profile.set_subtitle(None)
        # Then
        assert not profile._subtitle_label.isVisibleTo(profile)
        assert profile.subtitle is None

    def test_set_title_updates_avatar_initials(self, make_profile):
        # Given
        profile = make_profile("Maria Cacau")
        # When
        profile.set_title("João Silva")
        # Then
        assert profile.title == "João Silva"
        assert profile.avatar.initials == "JS"

    def test_profile_set_initials_reaches_avatar(self, make_profile):
        # Given
        profile = make_profile("Maria Cacau")
        # When
        profile.set_initials("ZZ")
        # Then
        assert profile.avatar.initials == "ZZ"

    def test_profile_set_image_reaches_avatar(self, make_profile, image):
        # Given
        profile = make_profile("Maria Cacau")
        # When
        profile.set_image(image)
        # Then
        assert profile.image is image
        assert profile.avatar.image is image

    def test_profile_image_in_constructor(self, make_profile, image):
        # When / Then
        assert make_profile("A", image=image).avatar.image is image

    def test_profile_set_palette_propagates(self, make_profile):
        # Given
        profile = make_profile("Maria Cacau", "Admin")
        # When
        profile.set_palette(DARK)
        # Then
        assert profile.avatar.palette == DARK
        assert profile._title_label.palette == DARK
        assert profile._subtitle_label.palette == DARK

    def test_profile_text_styles(self, make_profile):
        # When
        profile = make_profile("Maria Cacau", "Gestão de pedidos")
        # Then
        assert profile._title_label._style == DSLabelStyle.body_strong
        assert profile._subtitle_label._style == DSLabelStyle.overline_sm_subtle
        assert profile._subtitle_label.text().isupper()

    def test_profile_layout_has_gap_and_no_margin(self, make_profile):
        # When
        profile = make_profile("Maria Cacau")
        # Then
        assert profile._layout.spacing() == 10
        assert profile._layout.contentsMargins().left() == 0

    def test_profile_palette_change_with_custom_accent_reaches_avatar(
        self, make_profile
    ):
        # Given
        profile = make_profile("Maria Cacau")
        custom = replace(DARK, accent=QColor("#112233"))
        # When
        profile.set_palette(custom)
        # Then
        assert profile.avatar.palette.accent == QColor("#112233")


class TestAvatarProfileIdentifier:
    def test_identifier_names_avatar_title_and_subtitle(self, add):
        # Given
        profile = add(DSAvatarProfile("Maria", "Admin", identifier="user"))
        # When / Then
        assert profile.objectName() == "user"
        assert profile.findChild(DSAvatar, "user.avatar") is profile.avatar
        assert profile.findChild(DSLabel, "user.title") is not None
        assert profile.findChild(DSLabel, "user.subtitle") is not None

    def test_set_identifier_none_clears_the_parts(self, add):
        # Given
        profile = add(DSAvatarProfile("Maria", "Admin", identifier="user"))
        # When
        profile.set_identifier(None)
        # Then
        assert profile.findChild(DSLabel, "user.title") is None
        assert profile.avatar.objectName() == ""

    def test_hidden_subtitle_is_still_named(self, add):
        # When
        profile = add(DSAvatarProfile("Maria", identifier="user"))
        # Then
        assert profile.findChild(DSLabel, "user.subtitle") is not None
