"""Grava uma story que se mexe, avançando o tempo quadro a quadro em vez de esperar por ele."""

import io
from dataclasses import replace
from pathlib import Path

from PIL import Image
from PyQt6.QtCore import QTimer, QVariantAnimation
from PyQt6.QtGui import QMovie
from PyQt6.QtWidgets import QWidget

from tests.support.snapshot import SnapshotHost
from tests.support.story import DSMotionStory

FRAME_MS = 40


class _Clock:
    """Para as animações e os timers do widget e os move para o instante pedido."""

    def __init__(self) -> None:
        self._started: dict[QVariantAnimation, int] = {}
        self._due: dict[QTimer, int] = {}

    def go_to(self, widget: QWidget, now: int) -> None:
        """Leva `widget` ao instante `now`, em milissegundos desde o começo."""
        # Antes dos timers: pausado, o `QMovie` para o dele, e o quadro sai do instante pedido
        # (que supõe quadros de mesma duração).
        for movie in widget.findChildren(QMovie):
            movie.setPaused(True)
            movie.jumpToFrame(now // movie.nextFrameDelay() % movie.frameCount())
        for animation in widget.findChildren(QVariantAnimation):
            if animation.state() is QVariantAnimation.State.Running:
                animation.pause()
                self._started[animation] = now
            if animation.state() is QVariantAnimation.State.Paused:
                animation.setCurrentTime(now - self._started[animation])
        self.hold_timers(widget, now)
        for timer, due in self._due.items():
            if now >= due:
                timer.timeout.emit()
                self._due[timer] = due + timer.interval()

    def hold_timers(self, widget: QWidget, now: int = 0) -> None:
        """Para os timers ativos: daqui em diante, só `go_to` os dispara."""
        for timer in widget.findChildren(QTimer):
            if timer.isActive():
                timer.stop()
                self._due[timer] = now


def frames(story: DSMotionStory) -> list[bytes]:
    """Os quadros da story, em PNG, um a cada `FRAME_MS`."""
    clock = _Clock()

    def build() -> QWidget:
        widget = story.build()
        clock.hold_timers(widget)
        return widget

    host = SnapshotHost()
    widget = host.mount(replace(story, build=build))
    actions = list(story.actions)
    captured = []
    for now in range(0, story.duration_ms, FRAME_MS):
        while actions and actions[0][0] <= now:
            actions.pop(0)[1](widget)
        clock.go_to(widget, now)
        captured.append(host.grab_png())
    host.close()
    host.deleteLater()
    return captured


def record(story: DSMotionStory, path: Path) -> None:
    """Grava a story em `path` como WebP animado, que repete sem parar; sem movimento, é erro."""
    recording = frames(story)
    if len(set(recording)) == 1:
        raise ValueError(f"{story.id} does not move: every frame is the same")
    first, *others = [Image.open(io.BytesIO(frame)) for frame in recording]
    durations = [
        min(FRAME_MS, story.duration_ms - start)
        for start in range(0, story.duration_ms, FRAME_MS)
    ]
    first.save(
        path,
        save_all=True,
        append_images=others,
        duration=durations,
        loop=0,
        lossless=True,
    )
