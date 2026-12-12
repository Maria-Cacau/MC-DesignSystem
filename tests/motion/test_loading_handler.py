import pytest
from PyQt6.QtCore import QObject

from mc_designsystem.handlers.loading_handler import DSLoadingHandler


class Spinner(DSLoadingHandler, QObject):
    def __init__(self):
        super().__init__()
        self.frames = []
        self._setup_loading()

    def _on_loading_tick(self, frame):
        self.frames.append(frame)


class MissingHook(DSLoadingHandler, QObject):
    def __init__(self):
        super().__init__()
        self._setup_loading()


def test_frames_cycle_back_to_the_first_one():
    spinner = Spinner()
    for _ in range(11):
        spinner._loading_tick()
    frames = DSLoadingHandler._SPINNER_FRAMES
    assert spinner.frames[:10] == list(frames)
    assert spinner.frames[10] == frames[0]


def test_tick_without_hook_raises_not_implemented():
    with pytest.raises(NotImplementedError):
        MissingHook()._loading_tick()


def test_start_resets_frame_and_runs_timer():
    spinner = Spinner()
    spinner._loading_frame = 5
    spinner._start_loading()
    assert spinner._loading_frame == 0
    assert spinner._loading_timer.isActive()


def test_stop_halts_timer():
    spinner = Spinner()
    spinner._start_loading()
    spinner._stop_loading()
    assert not spinner._loading_timer.isActive()
