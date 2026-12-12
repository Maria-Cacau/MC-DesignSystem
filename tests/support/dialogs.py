from collections.abc import Callable

from PyQt6.QtCore import QTimer
from PyQt6.QtWidgets import QApplication


def on_modal(act: Callable) -> None:
    """Runs `act(dialog)` on the modal dialog as soon as its event loop starts, so a blocking `exec()` can be driven."""

    def run():
        dialog = QApplication.activeModalWidget()
        if dialog is None:
            QTimer.singleShot(0, run)
            return
        act(dialog)

    QTimer.singleShot(0, run)
