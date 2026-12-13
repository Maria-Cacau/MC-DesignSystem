"""Scenarios of the snapshot report (support/snapshot_report.py):

- Same story lists only id and status
- New story points to the baseline it will create
- Error story lists only id and status
- Changed story saves obtained and diff images under the temp folder, with repo-relative paths
- Changed story with another size has no diff
- Changed story whose baseline was overwritten keeps the previous image as expected
- Diff paints every differing pixel in magenta over a dimmed obtained image
- Clear removes the previous report file and temp folder
- Report is empty until a story is recorded
- Written file has version, baselines folder and stories
"""

import io
import json

import pytest
from PIL import Image

from tests.support import snapshot, snapshot_report
from tests.support.snapshot_report import HIGHLIGHT, SnapshotReport

STORY_ID = "ds_button/primary-hover"


def _png(color: str, size=(4, 4), pixel=None) -> bytes:
    image = Image.new("RGB", size, color)
    if pixel is not None:
        image.putpixel((0, 0), pixel)
    buffer = io.BytesIO()
    image.save(buffer, "PNG")
    return buffer.getvalue()


@pytest.fixture
def repo(tmp_path, monkeypatch):
    baselines = tmp_path / "tests" / "snapshots"
    monkeypatch.setattr(snapshot, "SNAPSHOTS", baselines)
    monkeypatch.setattr(snapshot_report, "SNAPSHOTS", baselines)
    monkeypatch.setattr(snapshot_report, "REPO_ROOT", tmp_path)
    (baselines / "ds_button").mkdir(parents=True)
    (baselines / f"{STORY_ID}.png").write_bytes(_png("red"))
    return tmp_path


@pytest.fixture
def report(repo):
    return SnapshotReport(repo / "snapshot-tmp")


class TestSnapshotReport:
    def test_same_story_lists_only_id_and_status(self, report):
        # Given / When
        report.same(STORY_ID)

        # Then
        assert report.to_dict()["stories"] == [{"id": STORY_ID, "status": "same"}]

    def test_new_story_points_to_the_baseline_it_will_create(self, report):
        # Given / When
        report.new(STORY_ID)

        # Then
        assert report.to_dict()["stories"] == [
            {
                "id": STORY_ID,
                "status": "new",
                "obtained": f"tests/snapshots/{STORY_ID}.png",
            }
        ]

    def test_error_story_lists_only_id_and_status(self, report):
        # Given / When
        report.error(STORY_ID)

        # Then
        assert report.to_dict()["stories"] == [{"id": STORY_ID, "status": "error"}]

    def test_changed_story_saves_obtained_and_diff_images(self, report, repo):
        # Given / When
        report.changed(STORY_ID, _png("blue"), _png("red"))

        # Then
        entry = report.to_dict()["stories"][0]
        assert entry == {
            "id": STORY_ID,
            "status": "changed",
            "expected": f"tests/snapshots/{STORY_ID}.png",
            "obtained": f"snapshot-tmp/{STORY_ID}.obtained.png",
            "diff": f"snapshot-tmp/{STORY_ID}.diff.png",
        }
        assert (repo / entry["obtained"]).is_file()
        assert (repo / entry["diff"]).is_file()

    def test_changed_story_with_another_size_has_no_diff(self, report):
        # Given / When
        report.changed(STORY_ID, _png("blue", size=(8, 8)), _png("red"))

        # Then
        assert "diff" not in report.to_dict()["stories"][0]

    def test_changed_story_whose_baseline_was_overwritten_keeps_the_previous_image(
        self, report, repo
    ):
        # Given
        (repo / "tests" / "snapshots" / f"{STORY_ID}.png").write_bytes(_png("blue"))

        # When
        report.changed(STORY_ID, _png("blue"), _png("red"))

        # Then
        entry = report.to_dict()["stories"][0]
        assert entry["expected"] == f"snapshot-tmp/{STORY_ID}.expected.png"
        assert (repo / entry["expected"]).read_bytes() == _png("red")
        with Image.open(repo / entry["diff"]) as diff:
            assert diff.getpixel((0, 0)) == HIGHLIGHT

    def test_diff_paints_every_differing_pixel_in_magenta_over_a_dimmed_obtained_image(
        self, report, repo
    ):
        # Given
        obtained = _png("white", pixel=(255, 255, 254))

        # When
        report.changed(STORY_ID, obtained, _png("white"))

        # Then
        with Image.open(repo / report.to_dict()["stories"][0]["diff"]) as diff:
            assert diff.getpixel((0, 0)) == HIGHLIGHT
            assert diff.getpixel((1, 1)) == (76, 76, 76)

    def test_clear_removes_the_previous_report_file_and_temp_folder(self, report, repo):
        # Given
        stale = repo / "snapshot-report.json"
        stale.write_text("{}")
        (repo / "snapshot-tmp").mkdir()
        (repo / "snapshot-tmp" / "old.png").write_bytes(b"")

        # When
        report.clear(stale)

        # Then
        assert not stale.exists()
        assert not (repo / "snapshot-tmp").exists()

    def test_report_is_empty_until_a_story_is_recorded(self, report):
        # Given / When
        empty = bool(report)
        report.same(STORY_ID)

        # Then
        assert empty is False
        assert bool(report) is True
        assert STORY_ID in report

    def test_written_file_has_version_baselines_and_stories(self, report, repo):
        # Given
        report.same(STORY_ID)

        # When
        report.write(repo / "snapshot-report.json")

        # Then
        assert json.loads((repo / "snapshot-report.json").read_text()) == {
            "version": 1,
            "baselines": "tests/snapshots",
            "stories": [{"id": STORY_ID, "status": "same"}],
        }
