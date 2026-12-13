"""Scenarios of docs_site/motion.py:

- Every moving story changes along its recording
- Every recording repeats without a jump
- An action happens at its time
- The file plays forever with one image per frame
"""

import io
import itertools

import pytest
from PIL import Image, ImageChops

from docs_site.motion import FRAME_MS, frames, record
from tests.stories.registry import MOTION


def _story(story_id):
    return next(story for story in MOTION if story.id == story_id)


def _changed(before, after):
    """Share of the pixels that differ between two frames."""
    images = (Image.open(io.BytesIO(frame)).convert("RGB") for frame in (before, after))
    difference = ImageChops.difference(*images).convert("L").point(lambda v: v > 0)
    return sum(difference.get_flattened_data()) / (difference.width * difference.height)


class TestMotion:
    @pytest.mark.parametrize("story", MOTION, ids=lambda story: story.id)
    def test_every_moving_story_changes_along_its_recording(self, qapp, story):
        # When / Then
        assert len(set(frames(story))) > 5

    @pytest.mark.parametrize("story", MOTION, ids=lambda story: story.id)
    def test_every_recording_repeats_without_a_jump(self, qapp, story):
        # Given
        recording = frames(story)
        steps = [
            _changed(before, after) for before, after in itertools.pairwise(recording)
        ]
        # When / Then
        assert _changed(recording[-1], recording[0]) <= max(steps)

    def test_an_action_happens_at_its_time(self, qapp):
        # Given
        story = _story("ds_tabs/sliding-selected")
        first_action = story.actions[0][0] // FRAME_MS
        # When
        recording = frames(story)
        # Then
        assert len(set(recording[:first_action])) == 1
        assert recording[first_action + 1] != recording[0]

    def test_the_file_plays_forever_with_one_image_per_frame(self, qapp, tmp_path):
        # Given
        story = _story("ds_progress_bar/shimmer-default")
        # When
        record(story, tmp_path / "shimmer.webp")
        # Then
        with Image.open(tmp_path / "shimmer.webp") as recording:
            assert recording.info["loop"] == 0
            assert recording.n_frames == len(frames(story))
