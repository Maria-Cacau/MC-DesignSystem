from PyQt6.QtWidgets import QWidget

from mc_designsystem.helpers import DSReadOnly


class ReadOnlyHostSpy(DSReadOnly, QWidget):
    """DSReadOnly host that records the state seen by the hook on each call."""

    def __init__(self):
        super().__init__()
        self.seen = []

    def _on_read_only_changed(self):
        self.seen.append(self.read_only)
