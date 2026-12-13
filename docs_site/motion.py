"""Grava uma story que se mexe, avançando o tempo quadro a quadro em vez de esperar por ele."""

import io
from pathlib import Path

from PIL import Image
from PyQt6.QtCore import QTimer, QVariantAnimation
from PyQt6.QtWidgets import QWidget

from tests.support.snapshot import SnapshotHost
from tests.support.story import DSMotionStory

FRAME_MS = 40


class _Clock:
    """Para as animações e os timers do widget e os move para o instante pedido."""

    def __init__(self, widget: QWidget) -> None:
        self._widget = widget
        self._started: dict[QVariantAnimation, int] = {}
        self._timers: dict[QTimer, int] = {}

    def go_to(self, now: int) -> None:
        """Leva o widget ao instante `now`, em milissegundos desde o começo."""
        for animation in self._widget.findChildren(QVariantAnimation):
            if animation.state() is QVariantAnimation.State.Running:
                animation.pause()
                self._started[animation] = now
            if animation.state() is QVariantAnimation.State.Paused:
                animation.setCurrentTime(now - self._started[animation])
        for timer in self._widget.findChildren(QTimer):
            if timer.isActive():
                timer.stop()
                self._timers[timer] = now
        for timer, due in self._timers.items():
            if now >= due:
                timer.timeout.emit()
                self._timers[timer] = due + timer.interval()


def frames(story: DSMotionStory) -> list[bytes]:
    """Os quadros da story, em PNG, um a cada `FRAME_MS`."""
    host = SnapshotHost()
    widget = host.mount(story)
    clock = _Clock(widget)
    actions = list(story.actions)
    captured = []
    for now in range(0, story.duration_ms, FRAME_MS):
        while actions and actions[0][0] <= now:
            actions.pop(0)[1](widget)
        clock.go_to(now)
        captured.append(host.grab_png())
    host.close()
    host.deleteLater()
    return captured


def record(story: DSMotionStory, path: Path) -> None:
    """Grava a story em `path` como WebP animado, que repete sem parar."""
    first, *others = [Image.open(io.BytesIO(frame)) for frame in frames(story)]
    first.save(
        path,
        save_all=True,
        append_images=others,
        duration=FRAME_MS,
        loop=0,
        lossless=True,
    )
