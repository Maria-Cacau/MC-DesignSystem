"""Scenarios of the hover stories (every OS, no baseline):

- Hover changes the image of every hover story
"""

import pytest

from tests.stories.registry import REGISTRY
from tests.support.story import DSStoryState

HOVER = [story for story in REGISTRY if story.state is DSStoryState.HOVER]


class TestSnapshotHover:
    @pytest.mark.parametrize("story", HOVER, ids=lambda story: story.id)
    def test_hover_changes_the_image(self, story, snapshot_host):
        # Given
        widget = snapshot_host.mount(story)
        before = snapshot_host.grab_png()
        # When
        story.interact(widget)
        # Then
        assert snapshot_host.grab_png() != before
