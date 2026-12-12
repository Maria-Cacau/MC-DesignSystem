from PyQt6.QtWidgets import QWidget

from mc_designsystem.handlers.loading_handler import DSLoadingHandler


class LoadingHandlerSpy(DSLoadingHandler, QWidget):
    """DSLoadingHandler host that records every hook call it receives."""

    def __init__(self):
        super().__init__()
        self.frames = []
        self.content_visible = True
        self.hide_calls = 0
        self.show_calls = 0
        self._init_loading()

    def _hide_loading_content(self):
        self.content_visible = False
        self.hide_calls += 1

    def _show_loading_content(self):
        self.content_visible = True
        self.show_calls += 1

    def _on_loading_tick(self, frame):
        self.frames.append(frame)


class LoadingHandlerMock(DSLoadingHandler, QWidget):
    """DSLoadingHandler host that implements none of the hooks."""

    def __init__(self):
        super().__init__()
        self._init_loading()
