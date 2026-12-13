"""Scenarios of DSAvatar and initials_from_name (components/avatars/avatar.py):

TestInitialsFromName:
- Initials from name

TestAvatar:
- Avatar has fixed size
- Initials
- Image is kept and does not erase initials
- Set name keeps explicit initials
- Set initials none falls back to name
- Set initials and image
- Palette default set and reset

TestAvatarIdentifier:
- Identifier names the root
- Set identifier none clears the name
"""

import pytest
from PyQt6.QtCore import QSize
from PyQt6.QtWidgets import QWidget

from mc_designsystem.components import DSAvatar
from mc_designsystem.components.avatars.avatar import initials_from_name
from mc_designsystem.tokens import DSPalette
from tests.support.values import DARK


@pytest.fixture
def make_avatar(qtbot):
    def build(*args, **kwargs):
        avatar = DSAvatar(*args, **kwargs)
        qtbot.addWidget(avatar)
        return avatar

    return build


class TestInitialsFromName:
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
    def test_initials_from_name(self, name, expected):
        # When / Then
        assert initials_from_name(name) == expected


class TestAvatar:
    def test_avatar_has_fixed_size(self, make_avatar):
        # When
        avatar = make_avatar(initials="MC")
        # Then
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
    def test_initials(self, make_avatar, kwargs, expected):
        # When / Then
        assert make_avatar(**kwargs).initials == expected

    def test_image_is_kept_and_does_not_erase_initials(self, make_avatar, image):
        # When
        avatar = make_avatar(name="Maria Cacau", image=image)
        # Then
        assert avatar.image is image
        assert avatar.initials == "MC"

    def test_set_name_keeps_explicit_initials(self, make_avatar):
        # Given
        avatar = make_avatar(initials="MC")
        # When
        avatar.set_name("João Silva")
        # Then
        assert avatar.initials == "MC"

    def test_set_initials_none_falls_back_to_name(self, make_avatar):
        # Given
        avatar = make_avatar(initials="MC")
        avatar.set_name("João Silva")
        # When
        avatar.set_initials(None)
        # Then
        assert avatar.initials == "JS"
        assert avatar.name == "João Silva"

    def test_set_initials_and_image(self, make_avatar, image):
        # Given
        avatar = make_avatar(initials="MC")
        # When
        avatar.set_initials("ab")
        # Then
        assert avatar.initials == "AB"
        # When
        avatar.set_image(image)
        # Then
        assert avatar.image is image
        # When
        avatar.set_image(None)
        # Then
        assert avatar.image is None

    def test_palette_default_set_and_reset(self, make_avatar):
        # When
        avatar = make_avatar(initials="MC")
        # Then
        assert avatar.palette == DSPalette()
        # When
        avatar.set_palette(DARK)
        # Then
        assert avatar.palette == DARK
        # When
        avatar.set_palette(None)
        # Then
        assert avatar.palette == DSPalette()


class TestAvatarIdentifier:
    def test_identifier_names_the_root(self, add):
        # Given
        host = add(QWidget())
        # When
        widget = DSAvatar(name="Maria Cacau", identifier="status", parent=host)
        # Then
        assert widget.identifier == "status"
        assert host.findChild(DSAvatar, "status") is widget

    def test_set_identifier_none_clears_the_name(self, add):
        # Given
        widget = add(DSAvatar(name="Maria Cacau", identifier="status"))
        # When
        widget.set_identifier(None)
        # Then
        assert widget.identifier is None
        assert widget.objectName() == ""
