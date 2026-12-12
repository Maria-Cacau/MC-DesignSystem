"""Host, capture and command line of the visual snapshot tests.

`python -m tests.support.snapshot --list-missing` prints the ids of the stories without a baseline;
`--fonts` prints how the fonts used by the snapshots resolve on this machine.
"""

import argparse
import os
import sys
from pathlib import Path

from PyQt6.QtCore import QBuffer, QIODevice, QPoint, Qt
from PyQt6.QtGui import (
    QColor,
    QCursor,
    QFont,
    QFontDatabase,
    QFontInfo,
    QPainter,
    QPaintEvent,
)
from PyQt6.QtWidgets import QApplication, QVBoxLayout, QWidget

from mc_designsystem.tokens import (
    DSFontFamily,
    DSIcon,
    DSIconSize,
    DSPalette,
    load_fonts,
)
from tests.support.story import DSStory

SNAPSHOTS = Path(__file__).resolve().parents[1] / "snapshots"
MARGIN = 16
_CURSOR_PARKING = QPoint(10_000, 10_000)


def warm_up_icon_font() -> None:
    """Draws every icon glyph once, so no story is the first to rasterize one.

    The first time Qt rasterizes a glyph of the icon font its antialiasing can differ from later
    draws, which made a story's pixels depend on which stories ran before it in the session.
    """
    from mc_designsystem.components import DSIconLabel

    for size in DSIconSize:
        for icon in DSIcon:
            DSIconLabel(icon, size, QColor("black")).grab()


class SnapshotHost(QWidget):
    """Opaque window that shows one story and captures it as PNG bytes."""

    def __init__(self) -> None:
        super().__init__()
        self._background = QColor(DSPalette().canvas)

    def mount(self, story: DSStory) -> QWidget:
        self._background = QColor(
            DSPalette.dark_brand().surface if story.dark else DSPalette().canvas
        )
        widget = story.build()
        layout = QVBoxLayout(self)
        layout.setContentsMargins(MARGIN, MARGIN, MARGIN, MARGIN)
        layout.addWidget(
            widget, 0, Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignLeft
        )
        self.setFixedSize(story.size)
        # A cursor left over from a previous story would hover whatever is under it on show().
        QCursor.setPos(_CURSOR_PARKING)
        self.show()
        QApplication.processEvents()
        # The offscreen platform activates the window and focuses its first focusable widget.
        focused = QApplication.focusWidget()
        if focused is not None:
            focused.clearFocus()
        QApplication.processEvents()
        return widget

    def grab_png(self) -> bytes:
        QApplication.processEvents()
        buffer = QBuffer()
        buffer.open(QIODevice.OpenModeFlag.WriteOnly)
        self.grab().save(buffer, "PNG")
        return bytes(buffer.data())

    def paintEvent(self, event: QPaintEvent) -> None:
        QPainter(self).fillRect(self.rect(), self._background)


def baseline_path(story_id: str) -> Path:
    return SNAPSHOTS / f"{story_id}.png"


def missing_ids(story_ids: list[str]) -> list[str]:
    return [story_id for story_id in story_ids if not baseline_path(story_id).is_file()]


def select_story_ids(known: list[str], option: str) -> set[str]:
    """Ids listed in a comma-separated option; raises ValueError when empty or naming the unknown ones."""
    wanted = {story_id.strip() for story_id in option.split(",") if story_id.strip()}
    if not wanted:
        raise ValueError("No snapshot id given")
    unknown = wanted - set(known)
    if unknown:
        raise ValueError(f"Unknown snapshot id(s): {sorted(unknown)}")
    return wanted


def font_report() -> tuple[list[str], bool]:
    """Report lines about the fonts the snapshots depend on, and whether all of them resolve."""
    load_fonts()
    lines = [f"families: {QFontDatabase.families()}"]
    ok = True
    for family in DSFontFamily:
        name = family.value.name
        resolved = QFontInfo(QFont(name)).family()
        ok &= resolved == name
        lines.append(
            f"{name!r} -> {resolved!r} ({'ok' if resolved == name else 'MISSING'})"
        )
    return lines, ok


def main(argv: list[str] | None = None) -> int:
    os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
    parser = argparse.ArgumentParser(prog="python -m tests.support.snapshot")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--list-missing", action="store_true")
    group.add_argument("--fonts", action="store_true")
    args = parser.parse_args(argv)

    if args.list_missing:
        from tests.stories.registry import REGISTRY

        for story_id in missing_ids([story.id for story in REGISTRY]):
            print(story_id)
        return 0

    app = QApplication.instance() or QApplication([])
    lines, ok = font_report()
    print("\n".join(lines))
    del app
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
