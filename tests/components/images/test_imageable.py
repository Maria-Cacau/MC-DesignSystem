"""Scenarios of DSImageable (components/images/imageable.py) on every image component:

- Image defaults to none
- Set image stores it and runs the hook once
- Set image none clears it and runs the hook
"""

import pytest

from mc_designsystem.components import (
    DSAvatar,
    DSAvatarProfile,
    DSButton,
    DSEmptyState,
    DSNotice,
)
from mc_designsystem.components.navigation.nav_item import _DSNavItemButton
from tests.mocks import MethodSpy

IMAGE_COMPONENTS = {
    "button": lambda: DSButton("x"),
    "avatar": lambda: DSAvatar(initials="MC"),
    "avatar-profile": lambda: DSAvatarProfile("Title"),
    "notice": lambda: DSNotice("x"),
    "empty-state": lambda: DSEmptyState("t"),
    "nav-item": lambda: _DSNavItemButton("x"),
}


@pytest.fixture(params=list(IMAGE_COMPONENTS))
def image_widget(request, qtbot):
    widget = IMAGE_COMPONENTS[request.param]()
    qtbot.addWidget(widget)
    return widget


class TestImageable:
    def test_image_defaults_to_none(self, image_widget):
        # When / Then
        assert image_widget.image is None

    def test_set_image_stores_it_and_runs_the_hook_once(self, image_widget, image):
        # Given
        calls = MethodSpy(image_widget, "_apply_image").calls
        # When
        image_widget.set_image(image)
        # Then
        assert image_widget.image is image
        assert calls == [1]

    def test_set_image_none_clears_it_and_runs_the_hook(self, image_widget, image):
        # Given
        image_widget.set_image(image)
        calls = MethodSpy(image_widget, "_apply_image").calls
        # When
        image_widget.set_image(None)
        # Then
        assert image_widget.image is None
        assert calls == [1]
