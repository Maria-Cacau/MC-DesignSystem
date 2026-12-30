"""Scenarios of DSAnimation (components/images/animation.py):

TestAnimationMovie:
- Movie is a stopped child of the parent, from a file and from bytes
- Movie decodes the frames of its own source, GIF and WebP
- Each call creates an independent movie
- Movie from bytes outlives the animation and the data it came from
- Unreadable source builds an invalid movie without raising

Left out: playback in a widget and what a widget shows for an unreadable source (test_loading.py).
"""

import gc

import pytest
from PyQt6.QtCore import QObject
from PyQt6.QtGui import QColor, QMovie

from mc_designsystem.components import DSAnimation
from tests.support.images import animated_bytes

RED = "#ff0000"
BLUE = "#0000ff"


def from_file(tmp_path, data: bytes, name: str = "source.img") -> DSAnimation:
    path = tmp_path / name
    path.write_bytes(data)
    return DSAnimation.from_file(str(path))


def from_bytes(_tmp_path, data: bytes) -> DSAnimation:
    return DSAnimation.from_bytes(data)


@pytest.fixture
def parent(qapp):
    owner = QObject()
    yield owner
    for movie in owner.findChildren(QMovie):
        movie.stop()
        movie.setFileName("")


def color_of(movie: QMovie) -> QColor:
    return movie.currentImage().pixelColor(5, 5)


@pytest.mark.parametrize("source", [from_file, from_bytes])
class TestAnimationMovie:
    def test_movie_is_a_stopped_child_of_the_parent(self, source, tmp_path, parent):
        # Given
        animation = source(tmp_path, animated_bytes([RED, BLUE]))
        # When
        movie = animation.movie(parent)
        # Then
        assert movie.parent() is parent
        assert movie.state() is QMovie.MovieState.NotRunning

    @pytest.mark.parametrize("file_format", ["GIF", "WEBP"])
    def test_movie_decodes_the_frames_of_its_source(
        self, source, file_format, tmp_path, parent
    ):
        # Given
        data = animated_bytes([RED, BLUE], (48, 24), file_format=file_format)
        movie = source(tmp_path, data).movie(parent)
        # When
        movie.jumpToFrame(0)
        first = color_of(movie)
        movie.jumpToNextFrame()
        second = color_of(movie)
        # Then
        assert movie.frameCount() == 2
        assert (movie.currentImage().width(), movie.currentImage().height()) == (48, 24)
        assert first.red() > 200 and first.blue() < 60
        assert second.blue() > 200 and second.red() < 60

    def test_each_call_creates_an_independent_movie(self, source, tmp_path, parent):
        # Given
        animation = source(tmp_path, animated_bytes([RED, BLUE]))
        first = animation.movie(parent)
        second = animation.movie(parent)
        first.jumpToFrame(0)
        second.jumpToFrame(0)
        # When
        first.jumpToNextFrame()
        # Then
        assert first is not second
        assert first.currentFrameNumber() == 1
        assert second.currentFrameNumber() == 0


class TestAnimationSources:
    def test_movie_from_bytes_outlives_the_animation_and_the_data(self, parent):
        # Given
        data = bytearray(animated_bytes([RED, BLUE]))
        animation = DSAnimation.from_bytes(bytes(data))
        movie = animation.movie(parent)
        # When
        del animation, data
        gc.collect()
        movie.jumpToFrame(0)
        movie.jumpToNextFrame()
        # Then
        assert color_of(movie).blue() > 200

    @pytest.mark.parametrize(
        "build",
        [
            lambda tmp: DSAnimation.from_file(str(tmp / "missing.gif")),
            lambda tmp: from_file(tmp, b"not an image"),
            lambda tmp: DSAnimation.from_bytes(b"not an image"),
            lambda tmp: DSAnimation.from_bytes(b""),
        ],
        ids=["missing-file", "garbage-file", "garbage-bytes", "empty-bytes"],
    )
    def test_unreadable_source_builds_an_invalid_movie(self, build, tmp_path, parent):
        # When
        movie = build(tmp_path).movie(parent)
        movie.start()
        # Then
        assert not movie.isValid()
        assert movie.currentPixmap().isNull()
        assert movie.state() is QMovie.MovieState.NotRunning
