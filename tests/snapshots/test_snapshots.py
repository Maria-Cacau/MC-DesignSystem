"""Scenarios of the visual snapshots (tests/stories, rendered by tests/support/snapshot.py):

- Every story renders exactly like its baseline (Windows only, marker `snapshot`)
- A diverging story leaves its expected, obtained and diff images in the temp folder
"""

import io

import pytest
from PIL import Image, ImageChops

from tests.stories.registry import REGISTRY
from tests.support.snapshot import baseline_path


def _write_diff_images(png: bytes, story_id: str, tmp_path) -> None:
    expected = baseline_path(story_id)
    if not expected.is_file():
        return
    name = story_id.replace("/", "_")
    obtained = Image.open(io.BytesIO(png)).convert("RGB")
    reference = Image.open(expected).convert("RGB")
    reference.save(tmp_path / f"{name}.expected.png")
    obtained.save(tmp_path / f"{name}.obtained.png")
    if obtained.size == reference.size:
        ImageChops.difference(obtained, reference).save(tmp_path / f"{name}.diff.png")


class TestSnapshots:
    @pytest.mark.snapshot
    @pytest.mark.parametrize("story", REGISTRY, ids=lambda story: story.id)
    def test_story_matches_baseline(
        self, story, snapshot_host, image_regression, tmp_path
    ):
        # Given
        widget = snapshot_host.mount(story)

        # When
        if story.interact is not None:
            story.interact(widget)
        png = snapshot_host.grab_png()

        # Then
        try:
            image_regression.check(
                png, diff_threshold=0, fullpath=baseline_path(story.id)
            )
        except AssertionError:
            _write_diff_images(png, story.id, tmp_path)
            raise
