"""Scenarios of DSProgressBar (components/indicators/progress_bar.py):

TestDSProgressBar
- Defaults
- Value is clamped to 0 and 100
- Set value clamps
- Set bar height fixes the height
- Size hint and minimum width fit a small slot
- Expands horizontally

TestDSProgressBarPainting
- Zero paints only the track
- Fill width is proportional to the value
- Small value stays inside the rounded track
- Colors come from the palette
- Accent wins over the palette fill and keeps the track
- Removing the accent goes back to the palette fill

TestDSProgressBarLoading
- Loading shows a segment of 32% instead of the value
- Segment moves with the animation position
- Value is kept and shown again when loading stops
- Set value while loading keeps loading
- Animation runs only while visible
- Turning loading off stops the animation
- Turning loading on starts it when visible

TestDSProgressBarShimmer
- Shimmer is off by default and has a setter
- Shimmer lightens only the filled part
- Shimmer color comes from the palette
- Without shimmer the fill has a single color
- Shimmer runs only with the value in progress
- Loading hides the shimmer and turning it off brings it back

TestDSProgressBarSpeed
- Both cycles have a default and can be set in the constructor
- Changing the cycle while running keeps it running
- A shorter loading cycle gets further in the same time

TestDSProgressBarRepaint
- Every setter repaints the visible bar
- Each animation step repaints the visible bar

TestDSProgressBarIdentifier
- Identifier names the root
- Set identifier none clears the name
"""

import pytest
from PyQt6.QtGui import QColor
from PyQt6.QtWidgets import QSizePolicy, QWidget

from mc_designsystem.components import DSProgressBar
from mc_designsystem.motion import DSSlideAnimation
from mc_designsystem.tokens import DSPalette, DSPaletteRole
from tests.support.charts import close
from tests.support.progress import painted_columns, render

RED = QColor(255, 0, 0)
BLUE = QColor(0, 0, 255)
RED_FILL = DSPalette(fill=RED)
WHITE = QColor("white")
RUNNING = DSSlideAnimation.State.Running


class _PaintCountSpy(DSProgressBar):
    paints = 0

    def paintEvent(self, event) -> None:
        self.paints += 1
        super().paintEvent(event)


@pytest.fixture
def bar(add):
    return add(DSProgressBar(50, palette=RED_FILL))


class TestDSProgressBar:
    def test_defaults(self, add):
        # When
        bar = add(DSProgressBar())
        # Then
        assert bar.value == 0
        assert not bar.loading
        assert bar.bar_height == 4
        assert bar.height() == 4
        assert isinstance(bar.slide, DSSlideAnimation)

    @pytest.mark.parametrize(("raw", "expected"), [(-10, 0), (150, 100), (42.5, 42.5)])
    def test_value_is_clamped_to_0_and_100(self, add, raw, expected):
        # When
        bar = add(DSProgressBar(raw))
        # Then
        assert bar.value == expected

    def test_set_value_clamps(self, bar):
        # When
        bar.set_value(250)
        # Then
        assert bar.value == 100

    def test_set_bar_height_fixes_the_height(self, bar):
        # When
        bar.set_bar_height(8)
        # Then
        assert bar.bar_height == 8
        assert bar.minimumHeight() == bar.maximumHeight() == 8
        assert bar.sizeHint().height() == 8

    def test_size_hint_and_minimum_width_fit_a_small_slot(self, bar):
        # When / Then
        assert bar.sizeHint().width() == 120
        assert 0 < bar.minimumSizeHint().width() <= 96

    def test_expands_horizontally(self, bar):
        # When
        policy = bar.sizePolicy()
        # Then
        assert policy.horizontalPolicy() == QSizePolicy.Policy.Expanding
        assert policy.verticalPolicy() == QSizePolicy.Policy.Fixed


class TestDSProgressBarPainting:
    def test_zero_paints_only_the_track(self, add):
        # Given
        bar = add(DSProgressBar(0, palette=RED_FILL))
        # When
        image = render(bar)
        # Then
        assert painted_columns(image, RED, 2) == []
        track = bar.palette.color(DSPaletteRole.BORDER_SUBTLE)
        assert close(image.pixelColor(50, 2), track)

    def test_fill_width_is_proportional_to_the_value(self, bar):
        # When
        image = render(bar, 100)
        # Then
        columns = painted_columns(image, RED, 2)
        assert min(columns) == pytest.approx(0, abs=1)
        assert max(columns) == pytest.approx(49, abs=1)

    def test_small_value_stays_inside_the_rounded_track(self, add):
        # Given
        bar = add(DSProgressBar(1, palette=RED_FILL, height=8))
        # When
        image = render(bar, 100)
        # Then
        track = bar.palette.color(DSPaletteRole.BORDER_SUBTLE)
        assert close(image.pixelColor(0, 4), RED, 40)
        assert close(image.pixelColor(2, 4), track)
        assert close(image.pixelColor(0, 0), WHITE, 20)
        assert close(image.pixelColor(0, 7), WHITE, 20)

    def test_colors_come_from_the_palette(self, add):
        # Given
        bar = add(DSProgressBar(50))
        # When
        bar.set_palette(DSPalette(fill=RED, border_subtle=BLUE))
        # Then
        image = render(bar, 100)
        assert close(image.pixelColor(20, 2), RED)
        assert close(image.pixelColor(80, 2), BLUE)

    def test_accent_wins_over_the_palette_fill_and_keeps_the_track(self, add):
        # Given
        palette = DSPalette(fill=BLUE)
        # When
        bar = add(DSProgressBar(50, accent=RED, palette=palette))
        # Then
        image = render(bar, 100)
        assert bar.accent == RED
        assert close(image.pixelColor(20, 2), RED)
        assert close(image.pixelColor(80, 2), palette.border_subtle)

    def test_removing_the_accent_goes_back_to_the_palette_fill(self, add):
        # Given
        bar = add(DSProgressBar(50, accent=RED, palette=DSPalette(fill=BLUE)))
        # When
        bar.set_accent(None)
        # Then
        assert bar.accent is None
        assert close(render(bar, 100).pixelColor(20, 2), BLUE)


class TestDSProgressBarLoading:
    def test_loading_shows_a_segment_of_32_percent_instead_of_the_value(self, add):
        # Given
        bar = add(DSProgressBar(90, palette=RED_FILL, loading=True))
        bar.resize(100, 4)
        # When
        image = render(bar, 100)
        # Then
        columns = painted_columns(image, RED, 2)
        assert min(columns) == pytest.approx(0, abs=1)
        assert max(columns) == pytest.approx(31, abs=1)

    def test_segment_moves_with_the_animation_position(self, add):
        # Given
        bar = add(DSProgressBar(0, palette=RED_FILL, loading=True))
        bar.slide.pause()
        bar.slide.setCurrentTime(bar.slide.cycle_ms // 2)
        # When
        image = render(bar, 100)
        # Then
        columns = painted_columns(image, RED, 2)
        assert min(columns) == pytest.approx(68, abs=1)
        assert max(columns) == pytest.approx(99, abs=1)

    def test_value_is_kept_and_shown_again_when_loading_stops(self, add):
        # Given
        bar = add(DSProgressBar(50, palette=RED_FILL, loading=True))
        # When
        bar.set_loading(False)
        # Then
        assert not bar.loading
        columns = painted_columns(render(bar, 100), RED, 2)
        assert min(columns) == pytest.approx(0, abs=1)
        assert max(columns) == pytest.approx(49, abs=1)

    def test_set_value_while_loading_keeps_loading(self, add):
        # Given
        bar = add(DSProgressBar(10, palette=RED_FILL, loading=True))
        # When
        bar.set_value(80)
        # Then
        assert bar.loading
        assert bar.value == 80
        assert max(painted_columns(render(bar, 100), RED, 2)) == pytest.approx(
            31, abs=1
        )
        bar.set_loading(False)
        assert max(painted_columns(render(bar, 100), RED, 2)) == pytest.approx(
            79, abs=1
        )

    def test_animation_runs_only_while_visible(self, add):
        # Given
        bar = add(DSProgressBar(loading=True))
        # When / Then
        assert bar.slide.state() != RUNNING
        bar.show()
        assert bar.slide.state() == RUNNING
        bar.hide()
        assert bar.slide.state() != RUNNING

    def test_turning_loading_off_stops_the_animation(self, add):
        # Given
        bar = add(DSProgressBar(loading=True))
        bar.show()
        # When
        bar.set_loading(False)
        # Then
        assert bar.slide.state() != RUNNING

    def test_turning_loading_on_starts_it_when_visible(self, add):
        # Given
        bar = add(DSProgressBar())
        bar.show()
        # When
        bar.set_loading(True)
        # Then
        assert bar.loading
        assert bar.slide.state() == RUNNING


class TestDSProgressBarShimmer:
    @pytest.fixture
    def shimmering(self, add):
        bar = add(DSProgressBar(50, accent=RED, shimmer=True))
        bar.shimmer_animation.pause()
        bar.shimmer_animation.setCurrentTime(bar.shimmer_animation.cycle_ms // 2)
        return bar

    def test_shimmer_is_off_by_default_and_has_a_setter(self, add):
        # Given
        bar = add(DSProgressBar(50))
        # When / Then
        assert not bar.shimmer
        assert not bar.shimmer_animation.enabled
        bar.set_shimmer(True)
        assert bar.shimmer
        assert bar.shimmer_animation.enabled

    def test_shimmer_lightens_only_the_filled_part(self, shimmering):
        # When
        image = render(shimmering, 100)
        # Then
        assert image.pixelColor(25, 2).green() > 80
        assert close(image.pixelColor(4, 2), RED)
        assert close(image.pixelColor(46, 2), RED)
        assert close(image.pixelColor(75, 2), shimmering.palette.border_subtle)

    def test_shimmer_color_comes_from_the_palette(self, shimmering):
        # When
        shimmering.set_palette(DSPalette(on_fill=BLUE))
        # Then
        middle = render(shimmering, 100).pixelColor(25, 2)
        assert middle.blue() > 80
        assert middle.green() == 0

    def test_without_shimmer_the_fill_has_a_single_color(self, shimmering):
        # When
        shimmering.set_shimmer(False)
        # Then
        assert close(render(shimmering, 100).pixelColor(25, 2), RED)

    @pytest.mark.parametrize(("value", "runs"), [(0, False), (50, True), (100, False)])
    def test_shimmer_runs_only_with_the_value_in_progress(self, add, value, runs):
        # Given
        bar = add(DSProgressBar(10, shimmer=True))
        bar.show()
        # When
        bar.set_value(value)
        # Then
        assert (bar.shimmer_animation.state() == RUNNING) is runs

    def test_loading_hides_the_shimmer_and_turning_it_off_brings_it_back(self, add):
        # Given
        bar = add(DSProgressBar(50, shimmer=True))
        bar.show()
        # When / Then
        bar.set_loading(True)
        assert bar.shimmer
        assert bar.shimmer_animation.state() != RUNNING
        bar.set_loading(False)
        assert bar.shimmer_animation.state() == RUNNING


class TestDSProgressBarSpeed:
    def test_both_cycles_have_a_default_and_can_be_set_in_the_constructor(self, add):
        # When
        default = add(DSProgressBar())
        custom = add(DSProgressBar(loading_cycle_ms=800, shimmer_cycle_ms=600))
        # Then
        assert (default.loading_cycle_ms, default.shimmer_cycle_ms) == (2000, 1500)
        assert (custom.loading_cycle_ms, custom.shimmer_cycle_ms) == (800, 600)

    def test_changing_the_cycle_while_running_keeps_it_running(self, add):
        # Given
        loading = add(DSProgressBar(loading=True))
        shimmering = add(DSProgressBar(50, shimmer=True))
        loading.show()
        shimmering.show()
        # When
        loading.set_loading_cycle_ms(800)
        shimmering.set_shimmer_cycle_ms(600)
        # Then
        assert loading.loading_cycle_ms == 800
        assert shimmering.shimmer_cycle_ms == 600
        assert loading.slide.state() == RUNNING
        assert shimmering.shimmer_animation.state() == RUNNING

    def test_a_shorter_loading_cycle_gets_further_in_the_same_time(self, add):
        # Given
        bars = [
            add(DSProgressBar(accent=RED, loading=True, loading_cycle_ms=cycle))
            for cycle in (1000, 4000)
        ]
        # When
        for bar in bars:
            bar.slide.pause()
            bar.slide.setCurrentTime(500)
        # Then
        fast, slow = (min(painted_columns(render(bar, 100), RED, 2)) for bar in bars)
        assert fast == pytest.approx(68, abs=1)
        assert slow < fast / 2


class TestDSProgressBarRepaint:
    @pytest.fixture
    def shown(self, add, qtbot):
        bar = add(_PaintCountSpy(50))
        bar.show()
        qtbot.waitUntil(lambda: bar.paints > 0)
        return bar

    @pytest.mark.parametrize(
        "change",
        [
            lambda bar: bar.set_value(80),
            lambda bar: bar.set_accent(RED),
            lambda bar: bar.set_palette(RED_FILL),
            lambda bar: bar.set_bar_height(8),
            lambda bar: bar.set_shimmer(True),
        ],
        ids=["value", "accent", "palette", "bar-height", "shimmer"],
    )
    def test_every_setter_repaints_the_visible_bar(self, shown, qtbot, change):
        # Given
        before = shown.paints
        # When
        change(shown)
        # Then
        qtbot.waitUntil(lambda: shown.paints > before)

    def test_each_animation_step_repaints_the_visible_bar(self, shown, qtbot):
        # Given
        shown.set_loading(True)
        shown.slide.pause()
        qtbot.wait(20)
        before = shown.paints
        # When
        shown.slide.setCurrentTime(shown.slide.cycle_ms // 2)
        # Then
        qtbot.waitUntil(lambda: shown.paints > before)


class TestDSProgressBarIdentifier:
    def test_identifier_names_the_root(self, add):
        # Given
        host = add(QWidget())
        # When
        widget = DSProgressBar(identifier="progress", parent=host)
        # Then
        assert widget.identifier == "progress"
        assert host.findChild(DSProgressBar, "progress") is widget

    def test_set_identifier_none_clears_the_name(self, add):
        # Given
        widget = add(DSProgressBar(identifier="progress"))
        # When
        widget.set_identifier(None)
        # Then
        assert widget.identifier is None
        assert widget.objectName() == ""
