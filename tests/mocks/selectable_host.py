from PyQt6.QtCore import QObject, pyqtSignal

from mc_designsystem.helpers import DSSelectable


class SelectableHostMock(DSSelectable, QObject):
    """Minimal DSSelectable host: the signal, the init call and a counted hook."""

    selection_changed = pyqtSignal(tuple)

    def __init__(self):
        super().__init__()
        self._init_selectable((), True, True)
        self.hook_calls = 0

    def _on_selection_changed(self):
        self.hook_calls += 1
