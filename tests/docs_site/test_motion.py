"""Scenarios of docs_site/motion.py:

- Every moving story changes along its recording
- Every recording repeats without a jump
- An action happens at its time
- The recording keeps the pace of the component
- A slow machine does not change the recording
- A story that does not move is an error
- The file plays the frames in order, for the time of the story, forever
"""

import io
import itertools
import time
from dataclasses import replace

import pytest
from PIL import Image, ImageChops, ImageSequence
from PyQt6.QtWidgets import QApplication

from docs_site.motion import FRAME_MS, frames, record
from tests.stories.registry import MOTION
from tests.support.snapshot import SnapshotHost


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

    def test_the_recording_keeps_the_pace_of_the_component(self, qtbot):
        # Given
        story = _story("ds_progress_bar/segment-loading")
        host = SnapshotHost()
        qtbot.addWidget(host)
        bar = host.mount(story)
        bar.slide.pause()
        bar.slide.setCurrentTime(400)
        # When / Then
        assert frames(story)[400 // FRAME_MS] == host.grab_png()

    def test_a_slow_machine_does_not_change_the_recording(self, qapp, monkeypatch):
        # Given
        story = _story("ds_button/primary-loading")
        expected = frames(story)
        process = QApplication.processEvents

        def slow():
            time.sleep(0.1)
            process()

        # When
        with monkeypatch.context() as patch:
            patch.setattr(QApplication, "processEvents", slow)
            recording = frames(replace(story, duration_ms=160))
        # Then
        assert recording == expected[:4]

    def test_a_story_that_does_not_move_is_an_error(self, qapp, tmp_path):
        # Given
        still = replace(_story("ds_tabs/sliding-selected"), actions=())
        # When / Then
        with pytest.raises(ValueError, match="ds_tabs/sliding-selected does not move"):
            record(still, tmp_path / "still.webp")

    def test_the_file_plays_the_frames_in_order_for_the_time_of_the_story(
        self, qapp, tmp_path
    ):
        # Given
        story = _story("ds_progress_bar/shimmer-default")
        # When
        record(story, tmp_path / "shimmer.webp")
        # Then
        shown, total = [], 0
        with Image.open(tmp_path / "shimmer.webp") as recording:
            assert recording.info["loop"] == 0
            for image in ImageSequence.Iterator(recording):
                image.load()
                shown.append(image.convert("RGB").tobytes())
                total += image.info["duration"]
        expected = [
            Image.open(io.BytesIO(frame)).convert("RGB").tobytes()
            for frame in frames(story)
        ]
        assert shown == expected
        assert total == story.duration_ms
