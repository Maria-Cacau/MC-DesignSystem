"""Scenarios of the visual snapshots (tests/stories, rendered by tests/support/snapshot.py):

- Every story renders exactly like its baseline (Windows only, marker `snapshot`)
"""

import pytest

from tests.stories.registry import REGISTRY
from tests.support.snapshot import baseline_path


class TestSnapshots:
    @pytest.mark.snapshot
    @pytest.mark.parametrize("story", REGISTRY, ids=lambda story: story.id)
    def test_story_matches_baseline(
        self, story, snapshot_host, image_regression, snapshot_report
    ):
        # Given
        widget = snapshot_host.mount(story)
        path = baseline_path(story.id)
        existed = path.is_file()
        previous = path.read_bytes() if existed else b""

        # When
        if story.interact is not None:
            story.interact(widget)
        png = snapshot_host.grab_png()

        # Then
        try:
            image_regression.check(png, diff_threshold=0, fullpath=path)
        except (AssertionError, pytest.fail.Exception):
            if existed:
                snapshot_report.changed(story.id, png, previous)
            else:
                snapshot_report.new(story.id)
            raise
        # With --regen-all a missing baseline is written and the check passes.
        if existed:
            snapshot_report.same(story.id)
        else:
            snapshot_report.new(story.id)
