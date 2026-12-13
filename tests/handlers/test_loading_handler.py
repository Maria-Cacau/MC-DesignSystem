"""Scenarios of DSLoadingHandler (handlers/loading_handler.py):

- Frames cycle back to the first one
- Tick without hook raises not implemented
- Loading starts hides content and runs timer
- Loading starts again does nothing
- Loading stops shows content and halts timer
- Loading freezes the size while it runs
- Loading restores the size rules when it stops
- Size setters during loading apply only when it stops
"""

import pytest
from PyQt6.QtCore import QSize
from PyQt6.QtWidgets import QWIDGETSIZE_MAX

from mc_designsystem.handlers.loading_handler import DSLoadingHandler
from tests.mocks import LoadingHandlerMock, LoadingHandlerSpy


class TestLoadingHandler:
    def test_frames_cycle_back_to_the_first_one(self):
        # Given
        spinner = LoadingHandlerSpy()
        frames = DSLoadingHandler._SPINNER_FRAMES
        # When
        for _ in range(11):
            spinner._loading_tick()
        # Then
        assert spinner.frames[:10] == list(frames)
        assert spinner.frames[10] == frames[0]

    def test_tick_without_hook_raises_not_implemented(self):
        # When / Then
        with pytest.raises(NotImplementedError):
            LoadingHandlerMock()._loading_tick()

    def test_loading_starts_hides_content_and_runs_timer(self):
        # Given
        spinner = LoadingHandlerSpy()
        spinner._loading_frame = 5
        # When
        spinner.set_loading(True)
        # Then
        assert spinner.is_loading
        assert not spinner.content_visible
        assert spinner._loading_frame == 0
        assert spinner._loading_timer.isActive()

    def test_loading_starts_again_does_nothing(self):
        # Given
        spinner = LoadingHandlerSpy()
        spinner.set_loading(True)
        # When
        spinner.set_loading(True)
        # Then
        assert spinner.hide_calls == 1

    def test_loading_stops_shows_content_and_halts_timer(self):
        # Given
        spinner = LoadingHandlerSpy()
        spinner.set_loading(True)
        # When
        spinner.set_loading(False)
        # Then
        assert not spinner.is_loading
        assert spinner.content_visible
        assert not spinner._loading_timer.isActive()

    def test_loading_stopped_without_start_does_nothing(self):
        # Given
        spinner = LoadingHandlerSpy()
        # When
        spinner.set_loading(False)
        # Then
        assert spinner.show_calls == 0

    def test_loading_freezes_the_size_while_it_runs(self):
        # Given
        spinner = LoadingHandlerSpy()
        spinner.resize(120, 40)
        spinner.show()
        # When
        spinner.set_loading(True)
        spinner._loading_tick()
        # Then
        assert spinner.minimumSize() == QSize(120, 40)
        assert spinner.maximumSize() == QSize(120, 40)
        assert spinner.size() == QSize(120, 40)

    def test_loading_restores_the_size_rules_when_it_stops(self):
        # Given
        spinner = LoadingHandlerSpy()
        spinner.setMinimumWidth(80)
        spinner.setFixedHeight(32)
        spinner.resize(120, 32)
        spinner.show()
        spinner.set_loading(True)
        # When
        spinner.set_loading(False)
        # Then
        assert spinner.minimumSize() == QSize(80, 32)
        assert spinner.maximumSize() == QSize(QWIDGETSIZE_MAX, 32)

    @pytest.mark.parametrize(
        "setter",
        [
            lambda w: w.setMinimumWidth(10),
            lambda w: w.setMaximumWidth(500),
            lambda w: w.setFixedWidth(300),
            lambda w: w.setMinimumHeight(5),
            lambda w: w.setMaximumHeight(500),
            lambda w: w.setFixedHeight(90),
            lambda w: w.setMinimumSize(10, 5),
            lambda w: w.setMaximumSize(QSize(500, 500)),
            lambda w: w.setFixedSize(300, 90),
        ],
    )
    def test_size_setters_during_loading_apply_only_when_it_stops(self, setter):
        # Given
        spinner = LoadingHandlerSpy()
        spinner.resize(120, 40)
        spinner.show()
        spinner.set_loading(True)
        # When
        setter(spinner)
        # Then
        assert spinner.minimumSize() == QSize(120, 40)
        assert spinner.maximumSize() == QSize(120, 40)
        # When
        spinner.set_loading(False)
        # Then
        assert spinner.minimumSize() != QSize(120, 40) or (
            spinner.maximumSize() != QSize(120, 40)
        )
