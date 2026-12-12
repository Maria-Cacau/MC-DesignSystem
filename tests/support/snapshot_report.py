"""Machine-readable result of a snapshot run, for CI to publish the images of what diverged."""

import io
import json
import shutil
from pathlib import Path

from PIL import Image, ImageChops

from tests.support.snapshot import SNAPSHOTS, baseline_path

REPO_ROOT = SNAPSHOTS.parents[1]
TMP_DIR = REPO_ROOT / "snapshot-tmp"
DEFAULT_REPORT = "snapshot-report.json"
VERSION = 1
HIGHLIGHT = (255, 0, 255)
_DIM = 0.7


def _relative(path: Path) -> str:
    return path.relative_to(REPO_ROOT).as_posix()


def highlight_diff(obtained: Image.Image, reference: Image.Image) -> Image.Image:
    """Obtained image dimmed, with every pixel that differs in any channel painted in magenta."""
    red, green, blue = ImageChops.difference(obtained, reference).split()
    changed = ImageChops.lighter(ImageChops.lighter(red, green), blue)
    canvas = Image.blend(obtained, Image.new("RGB", obtained.size, "black"), _DIM)
    canvas.paste(HIGHLIGHT, mask=changed.point(lambda value: 255 if value else 0))
    return canvas


class SnapshotReport:
    """Collects one entry per compared story and writes them as JSON."""

    def __init__(self, tmp_dir: Path = TMP_DIR) -> None:
        self._tmp_dir = tmp_dir
        self._stories: dict[str, dict] = {}

    def __bool__(self) -> bool:
        return bool(self._stories)

    def __contains__(self, story_id: str) -> bool:
        return story_id in self._stories

    def same(self, story_id: str) -> None:
        self._stories[story_id] = {"id": story_id, "status": "same"}

    def new(self, story_id: str) -> None:
        self._stories[story_id] = {
            "id": story_id,
            "status": "new",
            "obtained": _relative(baseline_path(story_id)),
        }

    def error(self, story_id: str) -> None:
        self._stories[story_id] = {"id": story_id, "status": "error"}

    def clear(self, report_path: Path) -> None:
        """Forgets the files of a previous run, so nothing stale is read as this run's result."""
        report_path.unlink(missing_ok=True)
        shutil.rmtree(self._tmp_dir, ignore_errors=True)

    def changed(self, story_id: str, png: bytes, previous: bytes) -> None:
        """Saves the obtained image (and its diff, when the sizes match) under the temp folder.

        `previous` is the baseline as it was before the run: a regeneration overwrites the file
        before the failure is raised, so the file on disk can no longer be the expected image.
        """
        expected = baseline_path(story_id)
        if expected.read_bytes() != previous:
            expected = self._tmp_dir / f"{story_id}.expected.png"
            expected.parent.mkdir(parents=True, exist_ok=True)
            expected.write_bytes(previous)
        obtained_path = self._tmp_dir / f"{story_id}.obtained.png"
        obtained_path.parent.mkdir(parents=True, exist_ok=True)
        obtained_path.write_bytes(png)
        entry = {
            "id": story_id,
            "status": "changed",
            "expected": _relative(expected),
            "obtained": _relative(obtained_path),
        }
        obtained = Image.open(io.BytesIO(png)).convert("RGB")
        reference = Image.open(io.BytesIO(previous)).convert("RGB")
        if obtained.size == reference.size:
            diff_path = self._tmp_dir / f"{story_id}.diff.png"
            highlight_diff(obtained, reference).save(diff_path)
            entry["diff"] = _relative(diff_path)
        self._stories[story_id] = entry

    def to_dict(self) -> dict:
        return {
            "version": VERSION,
            "baselines": _relative(SNAPSHOTS),
            "stories": list(self._stories.values()),
        }

    def write(self, path: Path) -> None:
        path.write_text(json.dumps(self.to_dict(), indent=2) + "\n", encoding="utf-8")
