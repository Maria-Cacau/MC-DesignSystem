"""Scenarios of DSLoadingHandler (handlers/loading_handler.py):

- Frames cycle back to the first one
- Tick without hook raises not implemented
- Start resets frame and runs timer
- Stop halts timer
"""

import pytest

from mc_designsystem.handlers.loading_handler import DSLoadingHandler
from tests.mocks import LoadingHandlerMock, LoadingHandlerSpy


class TestLoadingHandler:
    def test_frames_cycle_back_to_the_first_one(self):
        # Given
        spinner = LoadingHandlerSpy()
        # When
        for _ in range(11):
            spinner._loading_tick()
        # Given
        frames = DSLoadingHandler._SPINNER_FRAMES
        # When / Then
        assert spinner.frames[:10] == list(frames)
        assert spinner.frames[10] == frames[0]

    def test_tick_without_hook_raises_not_implemented(self):
        # When / Then
        with pytest.raises(NotImplementedError):
            LoadingHandlerMock()._loading_tick()

    def test_start_resets_frame_and_runs_timer(self):
        # Given
        spinner = LoadingHandlerSpy()
        # When
        spinner._loading_frame = 5
        spinner._start_loading()
        # Then
        assert spinner._loading_frame == 0
        assert spinner._loading_timer.isActive()

    def test_stop_halts_timer(self):
        # Given
        spinner = LoadingHandlerSpy()
        # When
        spinner._start_loading()
        spinner._stop_loading()
        # Then
        assert not spinner._loading_timer.isActive()
