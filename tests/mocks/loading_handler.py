from PyQt6.QtCore import QObject

from mc_designsystem.handlers.loading_handler import DSLoadingHandler


class LoadingHandlerSpy(DSLoadingHandler, QObject):
    """DSLoadingHandler host that records every frame the tick hook receives."""

    def __init__(self):
        super().__init__()
        self.frames = []
        self._setup_loading()

    def _on_loading_tick(self, frame):
        self.frames.append(frame)


class LoadingHandlerMock(DSLoadingHandler, QObject):
    """DSLoadingHandler host that does not implement the tick hook."""

    def __init__(self):
        super().__init__()
        self._setup_loading()
