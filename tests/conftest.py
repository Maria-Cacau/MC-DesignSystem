import os
import sys

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

import pytest
from PyQt6.QtGui import QColor, QPixmap

from mc_designsystem.components import DSImage
from mc_designsystem.tokens import load_fonts
from tests.support.snapshot import SnapshotHost, baseline_path
from tests.support.story import component_slug

SNAPSHOT_ANY_OS_ENV = "MC_SNAPSHOT_ANY_OS"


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


@pytest.fixture
def snapshot_host(qtbot):
    host = SnapshotHost()
    qtbot.addWidget(host)
    return host


def pytest_addoption(parser):
    group = parser.getgroup("snapshots")
    group.addoption(
        "--snapshot-component",
        default=None,
        help="Comma-separated component slugs (ds_button,ds_badge): run only their stories.",
    )
    group.addoption(
        "--snapshot-missing",
        action="store_true",
        default=False,
        help="Run only the stories that have no baseline yet.",
    )


def pytest_configure(config):
    config.addinivalue_line(
        "markers", "snapshot: visual snapshot of a story (Windows only)"
    )


def pytest_collection_modifyitems(config, items):
    components = config.getoption("--snapshot-component")
    only_missing = config.getoption("--snapshot-missing")
    wanted = {slug.strip() for slug in components.split(",")} if components else None
    if wanted is not None:
        known = {
            component_slug(story.component)
            for item in items
            if (
                story := getattr(getattr(item, "callspec", None), "params", {}).get(
                    "story"
                )
            )
        }
        unknown = wanted - known
        if unknown:
            raise pytest.UsageError(f"Unknown snapshot component(s): {sorted(unknown)}")
    skip = pytest.mark.skip(reason="snapshots run on Windows only")
    off_windows = sys.platform != "win32" and not os.environ.get(SNAPSHOT_ANY_OS_ENV)

    deselected = []
    kept = []
    for item in items:
        story = getattr(getattr(item, "callspec", None), "params", {}).get("story")
        if item.get_closest_marker("snapshot") is None or story is None:
            kept.append(item)
            continue
        slug = component_slug(story.component)
        if (
            wanted is not None
            and slug not in wanted
            or only_missing
            and baseline_path(story.id).is_file()
        ):
            deselected.append(item)
        else:
            if off_windows:
                item.add_marker(skip)
            kept.append(item)
    if deselected:
        config.hook.pytest_deselected(items=deselected)
        items[:] = kept
