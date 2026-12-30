"""Scenarios of DSLoading (components/feedback/loading.py):

TestLoadingPlayback:
- Before being shown it has the first frame, wants to play and does not advance
- Plays when shown, stops advancing when hidden (itself or an ancestor), plays when shown again
- Pause asked by the caller survives hide and show, and can be asked before the first show
- Play asked while hidden only starts once shown
- Pause and play continue from the current frame
- Unreadable animation never plays
- Unreadable animation paints nothing and raises no Qt warning
- A file with a finite number of loops repeats forever, from a file and from bytes
- A single frame file is not restarted

TestLoadingAnimation:
- Set animation swaps to the new one from the start, keeping playing, paused or hidden
- The replaced movie is stopped and deleted
- Set an unreadable animation erases the previous picture

TestLoadingBox:
- Default and custom box, and the box can change later
- The animation keeps its proportion, centered in the box
- On a 2x screen the animation keeps its logical size
- A new frame is repainted

TestLoadingText:
- No text by default
- Text is shown, replaced and removed
- Long text wraps and stays whole
- Empty text keeps the line

TestLoadingLayout:
- Animation is centered and the text sits centered 16 px below it
- No background is painted, outside the box or around the frame inside it
- Text uses the muted color of the palette, set in the constructor or later
- Parent is the given widget

TestLoadingIdentifier:
- Identifier names the root, the animation and the text
- Set identifier none clears the parts

Left out: pixel looks (snapshots), sharpness on real 2x screens, and the sources of DSAnimation
(test_animation.py).
"""

import pytest
from PyQt6.QtCore import QEvent, QPoint, Qt
from PyQt6.QtGui import QColor, QImage, QMovie, QPalette
from PyQt6.QtWidgets import QApplication, QLabel, QVBoxLayout, QWidget

from mc_designsystem.components import DSAnimation, DSLoading
from mc_designsystem.tokens import DSPalette
from tests.mocks.paint_spy import PaintSpy
from tests.support.images import animated_bytes, loading_animation
from tests.support.pixels import ink_bounds

PLAYING = QMovie.MovieState.Running
PAUSED = QMovie.MovieState.Paused
STOPPED = QMovie.MovieState.NotRunning

RED = "#ff0000"
BLUE = "#0000ff"


def solid(color: str, size=(40, 20), frames: int = 1) -> DSAnimation:
    shades = [color, "#000000", "#ffffff"][:frames]
    return DSAnimation.from_bytes(animated_bytes(shades, size, duration_ms=1000))


@pytest.fixture
def make_loading(qtbot):
    def build(animation=None, **kwargs):
        loading = DSLoading(
            animation or loading_animation(),
            **{"identifier": "loading", **kwargs},
        )
        qtbot.addWidget(loading)
        return loading

    return build


def movie_of(loading: DSLoading) -> QMovie:
    (movie,) = loading.findChildren(QMovie)
    return movie


def advance(movie: QMovie, frames: int) -> None:
    for _ in range(frames):
        movie.jumpToNextFrame()


def box_of(loading: DSLoading) -> QWidget:
    return loading.findChild(QWidget, "loading.animation")


def label_of(loading: DSLoading) -> QLabel:
    return loading.findChild(QLabel, "loading.text")


def flush_deleted() -> None:
    QApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)


def painted_area(widget: QWidget, color: str) -> tuple[int, int, int, int] | None:
    """Bounding box (x, y, width, height) of the pixels close to `color`."""
    wanted = QColor(color).getRgb()[:3]
    bounds = ink_bounds(
        widget.grab().toImage(),
        lambda pixel: all(
            abs(a - b) < 40 for a, b in zip(pixel.getRgb()[:3], wanted, strict=True)
        ),
    )
    if bounds is None:
        return None
    left, top, right, bottom = bounds
    return left, top, right - left + 1, bottom - top + 1


def own_painting(widget: QWidget) -> tuple[int, int, int, int] | None:
    """Bounds of what the widget's own paint event draws, without any background."""
    image = QImage(widget.size(), QImage.Format.Format_ARGB32)
    image.fill(Qt.GlobalColor.transparent)
    widget.render(image, flags=QWidget.RenderFlag.DrawChildren)
    return ink_bounds(image, lambda pixel: pixel.alpha() > 0)


class TestLoadingPlayback:
    def test_before_being_shown_it_waits_on_the_first_frame(self, make_loading):
        # When
        loading = make_loading()
        # Then
        assert loading.is_playing
        assert movie_of(loading).state() is PAUSED
        assert movie_of(loading).currentFrameNumber() == 0
        assert not movie_of(loading).currentPixmap().isNull()

    def test_plays_when_shown(self, make_loading):
        # Given
        loading = make_loading()
        # When
        loading.show()
        # Then
        assert movie_of(loading).state() is PLAYING

    def test_does_not_advance_when_hidden_and_plays_again_when_shown(
        self, make_loading
    ):
        # Given
        loading = make_loading()
        loading.show()
        # When
        loading.hide()
        # Then
        assert movie_of(loading).state() is PAUSED
        assert loading.is_playing
        # When
        loading.show()
        # Then
        assert movie_of(loading).state() is PLAYING

    def test_hiding_an_ancestor_stops_the_frames(self, qtbot):
        # Given
        host = QWidget()
        loading = DSLoading(loading_animation())
        QVBoxLayout(host).addWidget(loading)
        qtbot.addWidget(host)
        host.show()
        # When
        host.hide()
        # Then
        assert movie_of(loading).state() is PAUSED

    def test_pause_stops_a_playing_animation(self, make_loading):
        # Given
        loading = make_loading()
        loading.show()
        # When
        loading.pause()
        # Then
        assert not loading.is_playing
        assert movie_of(loading).state() is PAUSED

    def test_pause_survives_hide_and_show(self, make_loading):
        # Given
        loading = make_loading()
        loading.show()
        loading.pause()
        # When
        loading.hide()
        loading.show()
        # Then
        assert not loading.is_playing
        assert movie_of(loading).state() is PAUSED

    def test_pause_before_the_first_show_is_kept(self, make_loading):
        # Given
        loading = make_loading()
        loading.pause()
        # When
        loading.show()
        # Then
        assert movie_of(loading).state() is PAUSED

    def test_play_resumes_a_shown_animation(self, make_loading):
        # Given
        loading = make_loading()
        loading.show()
        loading.pause()
        # When
        loading.play()
        # Then
        assert loading.is_playing
        assert movie_of(loading).state() is PLAYING

    def test_play_while_hidden_only_starts_once_shown(self, make_loading):
        # Given
        loading = make_loading()
        loading.show()
        loading.pause()
        loading.hide()
        # When
        loading.play()
        # Then
        assert loading.is_playing
        assert movie_of(loading).state() is PAUSED
        # When
        loading.show()
        # Then
        assert movie_of(loading).state() is PLAYING

    def test_pause_and_play_continue_from_the_current_frame(self, make_loading):
        # Given
        loading = make_loading()
        loading.show()
        advance(movie_of(loading), 5)
        # When
        loading.pause()
        # Then
        assert movie_of(loading).currentFrameNumber() == 5
        # When
        loading.play()
        # Then
        assert movie_of(loading).currentFrameNumber() == 5

    def test_hide_and_show_continue_from_the_current_frame(self, make_loading):
        # Given
        loading = make_loading()
        loading.show()
        advance(movie_of(loading), 5)
        # When
        loading.hide()
        loading.show()
        # Then
        assert movie_of(loading).currentFrameNumber() == 5

    def test_unreadable_animation_never_plays(self, make_loading):
        # Given
        loading = make_loading(DSAnimation.from_bytes(b"not an image"))
        loading.show()
        loading.pause()
        # When
        loading.play()
        # Then
        assert movie_of(loading).state() is STOPPED

    def test_unreadable_animation_paints_nothing(self, make_loading, qtlog):
        # Given
        loading = make_loading(DSAnimation.from_bytes(b"not an image"))
        loading.show()
        # When
        painted = own_painting(box_of(loading))
        # Then
        assert painted is None
        assert [
            record.message
            for record in qtlog.records
            if "propagateSizeHints" not in record.message
        ] == []

    @pytest.mark.parametrize("source", ["file", "bytes"])
    def test_a_file_with_finite_loops_repeats_forever(
        self, make_loading, qtbot, tmp_path, source
    ):
        # Given
        data = animated_bytes([RED, BLUE], loop=None)
        path = tmp_path / "once.gif"
        path.write_bytes(data)
        animation = (
            DSAnimation.from_file(str(path))
            if source == "file"
            else DSAnimation.from_bytes(data)
        )
        loading = make_loading(animation)
        frames = []
        movie_of(loading).frameChanged.connect(frames.append)
        # When
        loading.show()
        # Then
        qtbot.waitUntil(lambda: len(frames) >= 6, timeout=3000)
        assert movie_of(loading).state() is PLAYING
        loading.pause()
        movie_of(loading).stop()
        movie_of(loading).setFileName("")

    def test_a_single_frame_file_is_not_restarted(self, make_loading, qtbot):
        # Given
        data = animated_bytes([RED], loop=None)
        loading = make_loading(DSAnimation.from_bytes(data))
        restarts = []
        movie_of(loading).started.connect(lambda: restarts.append(1))
        # When
        loading.show()
        qtbot.wait(150)
        # Then
        assert restarts == []
        assert painted_area(box_of(loading), RED) is not None


class TestLoadingAnimation:
    def test_set_animation_shows_the_new_one_from_the_start(self, make_loading):
        # Given
        first = loading_animation()
        second = solid(RED, frames=3)
        loading = make_loading(first)
        advance(movie_of(loading), 5)
        assert loading.animation is first
        # When
        loading.set_animation(second)
        flush_deleted()
        # Then
        assert loading.animation is second
        assert movie_of(loading).currentFrameNumber() == 0
        assert painted_area(box_of(loading), RED) is not None

    def test_set_animation_keeps_playing(self, make_loading):
        # Given
        loading = make_loading()
        loading.show()
        # When
        loading.set_animation(solid(RED, frames=3))
        flush_deleted()
        # Then
        assert movie_of(loading).state() is PLAYING

    def test_set_animation_keeps_paused_on_the_first_frame(self, make_loading):
        # Given
        loading = make_loading()
        loading.show()
        loading.pause()
        # When
        loading.set_animation(solid(BLUE, frames=3))
        flush_deleted()
        # Then
        assert not loading.is_playing
        assert movie_of(loading).state() is PAUSED
        assert painted_area(box_of(loading), BLUE) is not None

    def test_set_animation_while_hidden_does_not_advance(self, make_loading):
        # Given
        loading = make_loading()
        # When
        loading.set_animation(solid(RED, frames=3))
        flush_deleted()
        # Then
        assert loading.is_playing
        assert movie_of(loading).state() is PAUSED

    def test_replaced_movie_is_stopped_and_deleted(self, make_loading):
        # Given
        loading = make_loading()
        loading.show()
        old = movie_of(loading)
        destroyed = []
        old.destroyed.connect(lambda: destroyed.append(True))
        # When
        loading.set_animation(solid(RED, frames=3))
        state = old.state()
        flush_deleted()
        # Then
        assert state is STOPPED
        assert destroyed == [True]

    def test_set_unreadable_animation_erases_the_previous_picture(
        self, make_loading, qtbot
    ):
        # Given
        loading = make_loading(solid(RED))
        loading.show()
        qtbot.waitExposed(loading)
        QApplication.processEvents()
        paints = PaintSpy(box_of(loading))
        # When
        loading.set_animation(DSAnimation.from_bytes(b"not an image"))
        flush_deleted()
        # Then
        qtbot.waitUntil(lambda: paints.count > 0, timeout=1000)
        assert painted_area(box_of(loading), RED) is None


class TestLoadingBox:
    def test_default_box_is_96_by_64(self, make_loading):
        # When
        box = box_of(make_loading())
        # Then
        assert (box.width(), box.height()) == (96, 64)
        assert box.minimumSize() == box.maximumSize()

    def test_constructor_sets_the_box(self, make_loading):
        # When
        box = box_of(make_loading(width=144, height=120))
        # Then
        assert (box.width(), box.height()) == (144, 120)

    def test_set_animation_size_changes_the_box(self, make_loading):
        # Given
        loading = make_loading()
        # When
        loading.set_animation_size(200, 110)
        loading.show()
        # Then
        assert (box_of(loading).width(), box_of(loading).height()) == (200, 110)

    @pytest.mark.parametrize(
        ("source", "expected"),
        [
            ((40, 20), (0, 25, 100, 50)),
            ((20, 40), (25, 0, 50, 100)),
            ((400, 200), (0, 25, 100, 50)),
        ],
        ids=["wide-enlarged", "tall-enlarged", "wide-reduced"],
    )
    def test_animation_keeps_its_proportion_centered_in_the_box(
        self, make_loading, source, expected
    ):
        # Given
        loading = make_loading(solid(RED, source), width=100, height=100)
        # When
        area = painted_area(box_of(loading), RED)
        # Then
        assert area == expected

    def test_animation_keeps_its_logical_size_on_a_2x_screen(
        self, make_loading, monkeypatch
    ):
        # Given
        loading = make_loading(solid(RED), width=100, height=100)
        monkeypatch.setattr(box_of(loading), "devicePixelRatioF", lambda: 2.0)
        # When
        area = painted_area(box_of(loading), RED)
        # Then
        assert area == (0, 25, 100, 50)

    def test_a_new_frame_is_repainted(self, make_loading, qtbot):
        # Given
        loading = make_loading()
        loading.pause()
        loading.show()
        qtbot.waitExposed(loading)
        QApplication.processEvents()
        paints = PaintSpy(box_of(loading))
        # When
        advance(movie_of(loading), 3)
        # Then
        qtbot.waitUntil(lambda: paints.count > 0, timeout=1000)


class TestLoadingText:
    def test_no_text_by_default(self, make_loading):
        # When
        loading = make_loading()
        # Then
        assert loading.text is None
        assert label_of(loading).isHidden()

    @pytest.mark.parametrize("text", ["Carregando pedidos", "Aguarde"])
    def test_constructor_text_is_shown(self, make_loading, text):
        # When
        loading = make_loading(text=text)
        # Then
        assert loading.text == text
        assert label_of(loading).text() == text
        assert not label_of(loading).isHidden()

    def test_set_text_replaces_the_text(self, make_loading):
        # Given
        loading = make_loading()
        # When
        loading.set_text("Enviando 12 pedidos")
        # Then
        assert loading.text == "Enviando 12 pedidos"
        assert label_of(loading).text() == "Enviando 12 pedidos"
        assert not label_of(loading).isHidden()

    def test_set_text_none_hides_the_line(self, make_loading):
        # Given
        loading = make_loading(text="Aguarde")
        # When
        loading.set_text(None)
        # Then
        assert loading.text is None
        assert label_of(loading).text() == ""
        assert label_of(loading).isHidden()

    def test_long_text_wraps_whole(self, make_loading):
        # Given
        text = "Carregando os pedidos da semana e as entregas pendentes " * 3
        loading = make_loading(text=text)
        loading.resize(200, 400)
        # When
        loading.show()
        label = label_of(loading)
        # Then
        assert label.text() == text
        assert label.width() == 200
        assert label.height() > 2 * label.fontMetrics().lineSpacing()

    def test_empty_text_keeps_the_line(self, make_loading):
        # Given
        loading = make_loading()
        # When
        loading.set_text("")
        # Then
        assert loading.text == ""
        assert not label_of(loading).isHidden()


class TestLoadingLayout:
    def test_animation_is_centered(self, make_loading):
        # Given
        loading = make_loading()
        loading.resize(300, 200)
        # When
        loading.show()
        box = box_of(loading).geometry()
        # Then
        assert (box.x(), box.y()) == (102, 68)

    def test_text_sits_centered_16px_below_the_animation(self, make_loading):
        # Given
        loading = make_loading(text="Aguarde")
        loading.resize(300, 200)
        # When
        loading.show()
        box = box_of(loading).geometry()
        label = label_of(loading)
        ink = painted_area(label, DSPalette().text_muted.name())
        # Then
        assert label.geometry().top() - (box.y() + box.height()) == 16
        assert ink[0] + ink[2] / 2 == pytest.approx(label.width() / 2, abs=4)

    def test_no_background_is_painted(self, qtbot):
        # Given
        host = QWidget()
        host.setStyleSheet("background: #00ff00")
        loading = DSLoading(solid(RED), text="Aguarde", identifier="loading")
        QVBoxLayout(host).addWidget(loading)
        qtbot.addWidget(host)
        host.resize(300, 200)
        host.show()
        # When
        image = host.grab().toImage()
        outside_box = loading.geometry().topLeft() + QPoint(2, 2)
        above_frame = box_of(loading).mapTo(host, QPoint(2, 2))
        # Then
        assert image.pixelColor(outside_box) == QColor("#00ff00")
        assert image.pixelColor(above_frame) == QColor("#00ff00")

    def test_text_uses_the_muted_color_of_the_constructor_palette(self, make_loading):
        # When
        loading = make_loading(
            text="Aguarde", palette=DSPalette(text_muted=QColor(BLUE))
        )
        label_of(loading).ensurePolished()
        # Then
        color = QWidget.palette(label_of(loading)).color(QPalette.ColorRole.WindowText)
        assert color == QColor(BLUE)

    def test_set_palette_recolors_the_text(self, make_loading):
        # Given
        loading = make_loading(text="Aguarde")
        label_of(loading).ensurePolished()
        # When
        loading.set_palette(DSPalette(text_muted=QColor(RED)))
        # Then
        color = QWidget.palette(label_of(loading)).color(QPalette.ColorRole.WindowText)
        assert color == QColor(RED)

    def test_parent_is_the_given_widget(self, qtbot):
        # Given
        host = QWidget()
        qtbot.addWidget(host)
        # When
        loading = DSLoading(loading_animation(), parent=host)
        # Then
        assert loading.parentWidget() is host


class TestLoadingIdentifier:
    def test_identifier_names_the_parts(self, make_loading):
        # When
        loading = make_loading(text="Aguarde", identifier="orders")
        # Then
        assert loading.objectName() == "orders"
        assert loading.findChild(QWidget, "orders.animation") is not None
        assert loading.findChild(QLabel, "orders.text").text() == "Aguarde"

    def test_set_identifier_none_clears_the_parts(self, make_loading):
        # Given
        loading = make_loading(identifier="orders")
        # When
        loading.set_identifier(None)
        # Then
        assert loading.findChild(QWidget, "orders.animation") is None
        assert loading.findChild(QLabel, "orders.text") is None
