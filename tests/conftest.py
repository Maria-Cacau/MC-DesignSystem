import os
import sys

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
# Pixel-exact snapshots need 1:1 device pixels and 96 dpi fonts on every machine, not only in CI.
os.environ.setdefault("QT_SCALE_FACTOR", "1")
os.environ.setdefault("QT_ENABLE_HIGHDPI_SCALING", "0")
os.environ.setdefault("QT_FONT_DPI", "96")

import pytest
from PyQt6.QtGui import QColor, QPixmap

from mc_designsystem.components import DSImage
from mc_designsystem.tokens import load_fonts
from tests.support.snapshot import (
    SnapshotHost,
    baseline_path,
    select_story_ids,
    warm_up_icon_font,
)
from tests.support.snapshot_report import DEFAULT_REPORT, REPO_ROOT, SnapshotReport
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


@pytest.fixture(scope="session", autouse=True)
def _icon_font_warmed(_fonts):
    warm_up_icon_font()


@pytest.fixture
def snapshot_host(qtbot):
    host = SnapshotHost()
    qtbot.addWidget(host)
    return host


@pytest.fixture
def snapshot_report(request):
    return request.config.snapshot_report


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
    group.addoption(
        "--snapshot-ids",
        default=None,
        help="Comma-separated story ids (ds_button/primary-hover): run exactly those stories.",
    )
    group.addoption(
        "--snapshot-report",
        default=DEFAULT_REPORT,
        help="JSON file (relative to the repo root) with the result of each snapshot story.",
    )


def pytest_configure(config):
    config.snapshot_report = SnapshotReport()
    config.addinivalue_line(
        "markers", "snapshot: visual snapshot of a story (Windows only)"
    )


def pytest_sessionstart(session):
    report_path = REPO_ROOT / session.config.getoption("--snapshot-report")
    session.config.snapshot_report.clear(report_path)


def pytest_collection_modifyitems(config, items):
    components = config.getoption("--snapshot-component")
    only_missing = config.getoption("--snapshot-missing")
    wanted = {slug.strip() for slug in components.split(",")} if components else None
    ids_option = config.getoption("--snapshot-ids")
    wanted_ids = None
    if ids_option:
        known_ids = [
            story.id
            for item in items
            if (
                story := getattr(getattr(item, "callspec", None), "params", {}).get(
                    "story"
                )
            )
        ]
        try:
            wanted_ids = select_story_ids(known_ids, ids_option)
        except ValueError as error:
            raise pytest.UsageError(str(error)) from error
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
            or wanted_ids is not None
            and story.id not in wanted_ids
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


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    story = getattr(getattr(item, "callspec", None), "params", {}).get("story")
    if story is None or item.get_closest_marker("snapshot") is None:
        return
    if report.failed and story.id not in item.config.snapshot_report:
        item.config.snapshot_report.error(story.id)


def pytest_sessionfinish(session):
    report = session.config.snapshot_report
    if report:
        report.write(REPO_ROOT / session.config.getoption("--snapshot-report"))
