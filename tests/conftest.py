import os

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

import pytest
from PyQt6.QtGui import QColor, QPixmap

from mc_designsystem.components import DSImage
from mc_designsystem.tokens import load_fonts


@pytest.fixture(scope="session", autouse=True)
def _fonts(qapp):
    load_fonts()


@pytest.fixture
def image():
    pixmap = QPixmap(20, 20)
    pixmap.fill(QColor("red"))
    return DSImage.from_pixmap(pixmap)


@pytest.fixture
def add(qtbot):
    def register(widget):
        qtbot.addWidget(widget)
        return widget

    return register
