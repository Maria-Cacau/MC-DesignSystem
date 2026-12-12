from PyQt6.QtWidgets import QWidget

from mc_designsystem.helpers import DSHoverable


class HoverableHostSpy(DSHoverable, QWidget):
    """DSHoverable host that overrides both hooks to count the calls it receives."""

    def __init__(self):
        super().__init__()
        self.hover_changes = 0
        self.press_changes = 0

    def _on_hover_changed(self):
        self.hover_changes += 1

    def _on_press_changed(self):
        self.press_changes += 1
