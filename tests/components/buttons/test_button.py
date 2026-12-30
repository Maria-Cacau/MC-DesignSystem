"""Scenarios of DSButton (components/buttons/button.py):

- Button type properties
- Button width modes
- Height is fixed
- Height defaults to the type height
- Height argument overrides the type height
- Set height changes and none restores
- Icon type stays square with a custom height
- Size hint height is the button height
- Primary default width
- Auto width
- Icon button is square
- Switching width mode does not inherit limits
- Without image
- With icon image
- Set image none clears icon
- Icon type accepts icon image
- Click emits clicked
- Set action runs callback on click
- Disabled state blocks clicks and dims
- Loading state animates and default restores
- Loading state ignores clicks
- Loading state ignores keyboard activation
- Disabled then loading is not stuck
- Loading ignores click and animate click
- Loading ignores the default button of a dialog
- Click works again after loading
- Loading keeps the size of the button
- Loading shows only the spinner without icon
- Leaving loading restores text, icon and size rules
- Changing width mode during loading keeps the size
- Palette recolors fill and hover
- Palette none returns to brand fill
- Refresh style applies manual color
- Identifier names the root
- Set identifier none clears the name

TestButtonPainting
- No stylesheet is applied
- Hover and pressed use the hover surface
- Hover paints the hover surface
- Down counts as pressed
- Disabled wins over down
- Disabled paints at reduced opacity
- Loading paints without reduced opacity
- Disabled keeps the colors of the type
- Destructive is an outline in the error color
- Destructive paints the error border and the transparent surface
- Destructive hover paints the error tint
- Destructive disabled paints at reduced opacity
- Icon is vertically centered by its ink
- The spinner is drawn whole in the icon button
- Text wider than the button is elided
- Text that fits is not elided
- Auto width grows with the text
- Elided text keeps the icon
"""

from dataclasses import replace

import pytest
from PyQt6.QtCore import QEvent, QPoint, QPointF, Qt
from PyQt6.QtGui import (
    QColor,
    QEnterEvent,
    QFontMetrics,
    QImage,
    QRegion,
)
from PyQt6.QtWidgets import QWIDGETSIZE_MAX, QDialog, QSizePolicy, QWidget

from mc_designsystem.components import (
    DSButton,
    DSButtonState,
    DSButtonType,
    DSButtonVisualState,
    DSButtonWidth,
    DSImage,
)
from mc_designsystem.handlers.loading_handler import DSLoadingHandler
from mc_designsystem.tokens import COLORS, DSIcon, DSIconSize, DSPalette, DSStatusType
from tests.support.pixels import ink_bounds
from tests.support.values import BLUE, HOVER, RED


@pytest.fixture
def make(qtbot):
    def build(*args, **kwargs):
        button = DSButton(*args, **kwargs)
        qtbot.addWidget(button)
        return button

    return build


class TestButton:
    @pytest.mark.parametrize(
        ("button_type", "is_square", "min_width"),
        [
            (DSButtonType.PRIMARY, False, 120),
            (DSButtonType.SECONDARY, False, 120),
            (DSButtonType.DESTRUCTIVE, False, 120),
            (DSButtonType.ICON, True, 30),
        ],
        ids=lambda v: v.name if isinstance(v, DSButtonType) else None,
    )
    def test_button_type_properties(self, button_type, is_square, min_width):
        # When / Then
        assert button_type.height == 30
        assert button_type.is_square is is_square
        assert button_type.min_width == min_width

    def test_button_width_modes(self):
        # When / Then
        assert DSButtonWidth.DEFAULT.min_width is None
        assert DSButtonWidth.AUTO.min_width == 64
        assert not DSButtonWidth.DEFAULT.fits_text
        assert DSButtonWidth.AUTO.fits_text

    @pytest.mark.parametrize("button_type", list(DSButtonType), ids=lambda t: t.name)
    def test_height_is_fixed(self, make, button_type):
        # When
        button = make("x", button_type)
        # Then
        assert button.height() == button_type.height
        assert button.minimumHeight() == button.maximumHeight() == button_type.height

    def test_height_defaults_to_the_type_height(self, make):
        # When
        button = make("x")
        # Then
        assert button.button_height == 30

    def test_height_argument_overrides_the_type_height(self, make):
        # When
        button = make("x", height=40)
        # Then
        assert button.button_height == 40
        assert button.minimumHeight() == button.maximumHeight() == 40

    def test_set_height_changes_and_none_restores(self, make):
        # Given
        button = make("x")
        # When
        button.set_height(24)
        # Then
        assert button.button_height == 24
        assert button.height() == 24
        # When
        button.set_height(None)
        # Then
        assert button.button_height == 30
        assert button.height() == 30

    def test_icon_type_stays_square_with_a_custom_height(self, make):
        # When
        button = make(
            "", DSButtonType.ICON, image=DSImage.from_icon(DSIcon.TRASH), height=24
        )
        # Then
        assert button.minimumWidth() == button.maximumWidth() == 24
        assert button.height() == 24

    @pytest.mark.parametrize("height", [None, 22, 44])
    def test_size_hint_height_is_the_button_height(self, make, height):
        # When
        button = make("Salvar", height=height)
        # Then
        assert button.sizeHint().height() == button.button_height

    def test_primary_default_width(self, make):
        # When
        button = make("Salvar")
        # Then
        assert button.minimumWidth() == 120
        assert button.sizePolicy().horizontalPolicy() == QSizePolicy.Policy.Minimum

    def test_auto_width(self, make):
        # When
        button = make("Salvar", width_mode=DSButtonWidth.AUTO)
        # Then
        assert button.minimumWidth() == 64
        assert button.sizePolicy().horizontalPolicy() == QSizePolicy.Policy.Fixed

    def test_icon_button_is_square(self, make):
        # When
        button = make("", DSButtonType.ICON, image=DSImage.from_icon(DSIcon.TRASH))
        # Then
        assert button.minimumWidth() == button.maximumWidth() == 30

    def test_switching_width_mode_does_not_inherit_limits(self, make):
        # Given
        button = make("Salvar")
        button.width_mode = DSButtonWidth.AUTO
        # When
        button.width_mode = DSButtonWidth.DEFAULT
        # Then
        assert button.minimumWidth() == 120
        assert button.maximumWidth() == QWIDGETSIZE_MAX
        assert button.sizePolicy().horizontalPolicy() == QSizePolicy.Policy.Minimum

    def test_without_image(self, make):
        # When
        button = make("Consultar")
        # Then
        assert button.icon().isNull()
        assert button.image is None

    def test_with_icon_image(self, make):
        # When
        button = make("Consultar", image=DSImage.from_icon(DSIcon.SEARCH))
        # Then
        assert button.image.icon_glyph is DSIcon.SEARCH
        assert button.sizeHint().width() > make("Consultar").sizeHint().width()

    def test_set_image_none_clears_icon(self, make):
        # Given
        button = make("Consultar", image=DSImage.from_icon(DSIcon.SEARCH))
        # When
        button.set_image(None)
        # Then
        assert button.sizeHint() == make("Consultar").sizeHint()

    def test_icon_type_accepts_icon_image(self, make):
        # When
        button = make("", DSButtonType.ICON, image=DSImage.from_icon(DSIcon.TRASH))
        # Then
        assert button.image.icon_glyph is DSIcon.TRASH

    def test_click_emits_clicked(self, make, qtbot):
        # Given
        button = make("x")
        # When / Then
        with qtbot.waitSignal(button.clicked):
            qtbot.mouseClick(button, Qt.MouseButton.LeftButton)

    def test_set_action_runs_callback_on_click(self, make, qtbot):
        # Given
        button = make("x")
        calls = []
        button.set_action(lambda: calls.append(1))
        # When
        qtbot.mouseClick(button, Qt.MouseButton.LeftButton)
        # Then
        assert calls == [1]

    def test_disabled_state_blocks_clicks_and_dims(self, make, qtbot):
        # Given
        button = make("x")
        # When
        button.update_state(DSButtonState.DISABLED)
        # Then
        assert not button.isEnabled()
        assert button._content_color(button.visual_state()) == DSPalette().on_fill
        # When / Then
        with qtbot.assertNotEmitted(button.clicked):
            qtbot.mouseClick(button, Qt.MouseButton.LeftButton)

    def test_loading_state_animates_and_default_restores(self, make, qtbot):
        # Given
        button = make("Salvar")
        # When
        button.update_state(DSButtonState.LOADING)
        qtbot.waitUntil(lambda: button.text() in DSLoadingHandler._SPINNER_FRAMES)
        # Then
        assert button._loading_timer.isActive()
        # When
        button.update_state(DSButtonState.DEFAULT)
        # Then
        assert button.text() == "Salvar"
        assert not button._loading_timer.isActive()

    def test_loading_state_ignores_clicks(self, make, qtbot):
        # Given
        button = make("Salvar")
        # When
        button.update_state(DSButtonState.LOADING)
        # When / Then
        with qtbot.assertNotEmitted(button.clicked):
            qtbot.mouseClick(button, Qt.MouseButton.LeftButton)

    @pytest.mark.parametrize(
        "key", [Qt.Key.Key_Space, Qt.Key.Key_Return, Qt.Key.Key_Enter]
    )
    def test_loading_state_ignores_keyboard_activation(self, make, qtbot, key):
        # Given
        button = make("Salvar")
        button.update_state(DSButtonState.LOADING)
        # When
        button.setFocus()
        # When / Then
        with qtbot.assertNotEmitted(button.clicked):
            qtbot.keyClick(button, key)

    def test_disabled_then_loading_is_not_stuck(self, make):
        # Given
        button = make("Salvar")
        button.update_state(DSButtonState.DISABLED)
        # When
        button.update_state(DSButtonState.LOADING)
        # Then
        assert button.visual_state() is DSButtonVisualState.NORMAL
        assert button.graphicsEffect() is None

    @pytest.mark.parametrize("method", ["click", "animateClick"])
    def test_loading_ignores_click_and_animate_click(self, make, qtbot, method):
        # Given
        button = make("Salvar")
        button.update_state(DSButtonState.LOADING)
        # When / Then
        with qtbot.assertNotEmitted(button.clicked):
            getattr(button, method)()
            qtbot.wait(200)

    def test_loading_ignores_the_default_button_of_a_dialog(self, make, qtbot):
        # Given
        dialog = QDialog()
        qtbot.addWidget(dialog)
        button = DSButton("Salvar", parent=dialog)
        button.setDefault(True)
        button.update_state(DSButtonState.LOADING)
        dialog.show()
        qtbot.waitExposed(dialog)
        # When / Then
        with qtbot.assertNotEmitted(button.clicked):
            qtbot.keyClick(dialog, Qt.Key.Key_Return)

    def test_click_works_again_after_loading(self, make, qtbot):
        # Given
        button = make("Salvar")
        button.update_state(DSButtonState.LOADING)
        # When
        button.update_state(DSButtonState.DEFAULT)
        # Then
        with qtbot.waitSignal(button.clicked, timeout=500) as blocker:
            button.click()
        assert blocker.signal_triggered

    @pytest.mark.parametrize("width_mode", [DSButtonWidth.DEFAULT, DSButtonWidth.AUTO])
    @pytest.mark.parametrize("with_icon", [False, True])
    def test_loading_keeps_the_size_of_the_button(
        self, make, qtbot, width_mode, with_icon
    ):
        """Loading freezes width and height while the spinner frames replace the text."""
        # Given
        image = DSImage.from_icon(DSIcon.SEARCH) if with_icon else None
        button = make("Consultar", width_mode=width_mode, image=image)
        button.show()
        before = button.size()
        # When
        button.update_state(DSButtonState.LOADING)
        for frame in DSLoadingHandler._SPINNER_FRAMES:
            button._on_loading_tick(frame)
            # Then
            assert button.size() == before

    def test_loading_shows_only_the_spinner_without_icon(self, make):
        """Loading clears the icon and leaves just the spinner frame as text."""
        # Given
        button = make("Consultar", image=DSImage.from_icon(DSIcon.SEARCH))
        button.show()
        # When
        button.update_state(DSButtonState.LOADING)
        button._on_loading_tick(DSLoadingHandler._SPINNER_FRAMES[0])
        # Then
        assert button.icon().isNull()
        assert button.text() == DSLoadingHandler._SPINNER_FRAMES[0]

    @pytest.mark.parametrize("width_mode", [DSButtonWidth.DEFAULT, DSButtonWidth.AUTO])
    def test_leaving_loading_restores_text_icon_and_size_rules(self, make, width_mode):
        """Leaving loading brings back text, icon and the width rule of the mode."""
        # Given
        button = make(
            "Consultar", width_mode=width_mode, image=DSImage.from_icon(DSIcon.SEARCH)
        )
        button.show()
        minimum, maximum = button.minimumWidth(), button.maximumWidth()
        policy = button.sizePolicy().horizontalPolicy()
        size_hint = button.sizeHint()
        button.update_state(DSButtonState.LOADING)
        # When
        button.update_state(DSButtonState.DEFAULT)
        # Then
        assert button.text() == "Consultar"
        assert button.sizeHint() == size_hint
        assert button.minimumWidth() == minimum
        assert button.maximumWidth() == maximum
        assert button.sizePolicy().horizontalPolicy() == policy

    def test_changing_width_mode_during_loading_keeps_the_size(self, make):
        """Width mode applied while loading takes effect only after loading ends."""
        # Given
        button = make("Consultar", width_mode=DSButtonWidth.DEFAULT)
        button.show()
        before = button.size()
        button.update_state(DSButtonState.LOADING)
        # When
        button.width_mode = DSButtonWidth.AUTO
        # Then
        assert button.size() == before
        assert button.minimumWidth() == before.width()
        # When
        button.update_state(DSButtonState.DEFAULT)
        # Then
        assert button.minimumWidth() == DSButtonWidth.AUTO.min_width
        assert button.sizePolicy().horizontalPolicy() == QSizePolicy.Policy.Fixed

    def test_palette_recolors_fill_and_hover(self, make):
        # Given
        button = make("x")
        # When
        button.set_palette(replace(DSPalette(), fill=BLUE, fill_hover=HOVER))
        # Then
        assert button._surface_colors(DSButtonVisualState.NORMAL)[0] == BLUE
        assert button._surface_colors(DSButtonVisualState.HOVER)[0] == HOVER

    def test_palette_none_returns_to_brand_fill(self, make):
        # Given
        button = make("x")
        button.set_palette(replace(DSPalette(), fill=BLUE))
        # When
        button.set_palette(None)
        # Then
        assert button._surface_colors(DSButtonVisualState.NORMAL)[0] == COLORS.bg_brand

    def test_refresh_style_applies_manual_color(self, make):
        # Given
        button = make("x")
        button.color = RED
        # When
        button.refresh_style()
        # Then
        assert button._surface_colors(DSButtonVisualState.NORMAL)[0] == RED


class TestButtonIdentifier:
    def test_identifier_names_the_root(self, add):
        # Given
        host = add(QWidget())
        # When
        widget = DSButton("Save", identifier="status", parent=host)
        # Then
        assert widget.identifier == "status"
        assert host.findChild(DSButton, "status") is widget

    def test_set_identifier_none_clears_the_name(self, add):
        # Given
        widget = add(DSButton("Save", identifier="status"))
        # When
        widget.set_identifier(None)
        # Then
        assert widget.identifier is None
        assert widget.objectName() == ""


def render(button, background=Qt.GlobalColor.transparent) -> QImage:
    image = QImage(button.size(), QImage.Format.Format_ARGB32)
    image.fill(background)
    button.render(image, QPoint(), QRegion(), QWidget.RenderFlag.DrawChildren)
    return image


class TestButtonPainting:
    def test_no_stylesheet_is_applied(self, make):
        # When
        button = make("x", DSButtonType.SECONDARY)
        # Then
        assert button.styleSheet() == ""

    @pytest.mark.parametrize(
        "state", [DSButtonVisualState.HOVER, DSButtonVisualState.PRESSED]
    )
    @pytest.mark.parametrize("button_type", list(DSButtonType), ids=lambda t: t.name)
    def test_hover_and_pressed_use_the_hover_surface(self, make, button_type, state):
        # Given
        button = make("x", button_type)
        palette = button.palette
        hover = {
            DSButtonType.PRIMARY: palette.fill_hover,
            DSButtonType.SECONDARY: palette.surface_hover,
            DSButtonType.DESTRUCTIVE: DSStatusType.ERROR.palette.tint,
            DSButtonType.ICON: palette.surface_subtle,
            DSButtonType.TEXT: QColor(Qt.GlobalColor.transparent),
        }[button_type]
        # When / Then
        assert button._surface_colors(state)[0] == hover

    def test_hover_paints_the_hover_surface(self, make):
        # Given
        button = make("x")
        button.resize(120, 30)
        before = render(button).pixelColor(6, 15)
        point = QPointF(1, 1)
        # When
        button.enterEvent(QEnterEvent(point, point, point))
        after = render(button).pixelColor(6, 15)
        # Then
        assert before == button.palette.fill
        assert after == button.palette.fill_hover
        button.leaveEvent(QEvent(QEvent.Type.Leave))

    def test_down_counts_as_pressed(self, make):
        # Given
        button = make("x")
        # When
        button.setDown(True)
        # Then
        assert button.visual_state() is DSButtonVisualState.PRESSED

    def test_disabled_wins_over_down(self, make):
        # Given
        button = make("x")
        button.setDown(True)
        # When
        button.setEnabled(False)
        # Then
        assert button.visual_state() is DSButtonVisualState.DISABLED

    def test_disabled_paints_at_reduced_opacity(self, make):
        # Given
        button = make("x")
        button.resize(120, 30)
        white = QColor("white")
        enabled = render(button, white).pixelColor(6, 15)
        # When
        button.setEnabled(False)
        disabled = render(button, white).pixelColor(6, 15)
        # Then
        assert enabled == button.palette.fill
        assert disabled.lightness() > enabled.lightness()
        for channel in ("red", "green", "blue"):
            expected = 0.35 * getattr(enabled, channel)() + 0.65 * 255
            assert getattr(disabled, channel)() == pytest.approx(expected, abs=2)

    def test_loading_paints_without_reduced_opacity(self, make):
        # Given
        button = make("x")
        button.resize(120, 30)
        white = QColor("white")
        # When
        button.update_state(DSButtonState.LOADING)
        loading = render(button, white).pixelColor(6, 15)
        # Then
        assert not button.isEnabled()
        assert loading == button.palette.fill

    @pytest.mark.parametrize("fill", [None, BLUE, RED], ids=["brand", "blue", "red"])
    def test_disabled_keeps_the_colors_of_the_type(self, make, fill):
        # Given
        palette = None if fill is None else replace(DSPalette(), fill=fill)
        button = make("x", palette=palette)
        button.resize(120, 30)
        white = QColor("white")
        enabled = render(button, white).pixelColor(6, 15)
        # When
        button.setEnabled(False)
        disabled = render(button, white).pixelColor(6, 15)
        # Then
        assert abs(disabled.hslHue() - enabled.hslHue()) <= 5
        assert button._surface_colors(button.visual_state())[0] == button.palette.fill

    def test_destructive_is_an_outline_in_the_error_color(self, make):
        # Given
        error = DSStatusType.ERROR
        button = make("x", DSButtonType.DESTRUCTIVE)
        state = button.visual_state()
        # When
        background, border = button._surface_colors(state)
        # Then
        assert background == button.palette.surface
        assert border == error.color
        assert button._content_color(state) == error.color

    def test_destructive_paints_the_error_border_and_the_surface(self, make):
        # Given
        button = make("x", DSButtonType.DESTRUCTIVE)
        button.resize(120, 30)
        # When
        image = render(button, QColor("white"))
        # Then
        assert image.pixelColor(0, 15) == DSStatusType.ERROR.color
        assert image.pixelColor(6, 15) == button.palette.surface

    def test_destructive_hover_paints_the_error_tint(self, make):
        # Given
        button = make("x", DSButtonType.DESTRUCTIVE)
        button.resize(120, 30)
        point = QPointF(1, 1)
        # When
        button.enterEvent(QEnterEvent(point, point, point))
        image = render(button)
        # Then
        assert image.pixelColor(6, 15) == DSStatusType.ERROR.palette.tint
        assert image.pixelColor(0, 15) == DSStatusType.ERROR.color
        button.leaveEvent(QEvent(QEvent.Type.Leave))

    def test_destructive_disabled_paints_at_reduced_opacity(self, make):
        # Given
        button = make("x", DSButtonType.DESTRUCTIVE)
        button.resize(120, 30)
        white = QColor("white")
        enabled = render(button, white).pixelColor(0, 15)
        # When
        button.setEnabled(False)
        disabled = render(button, white).pixelColor(0, 15)
        # Then
        assert enabled == DSStatusType.ERROR.color
        for channel in ("red", "green", "blue"):
            expected = 0.35 * getattr(enabled, channel)() + 0.65 * 255
            assert getattr(disabled, channel)() == pytest.approx(expected, abs=2)

    @pytest.mark.parametrize(
        "icon", [DSIcon.CHECK, DSIcon.SEARCH, DSIcon.TRASH], ids=lambda i: i.name
    )
    def test_icon_is_vertically_centered_by_its_ink(self, make, icon):
        # Given
        palette = replace(DSPalette(), fill=QColor("black"), on_fill=QColor("white"))
        button = make("", DSButtonType.ICON, image=DSImage.from_icon(icon))
        button.set_palette(palette)
        button.color = QColor("black")
        button.text_color = QColor("white")
        # When
        _, top, _, bottom = ink_bounds(
            render(button, QColor("black")), lambda color: color.lightness() >= 96
        )
        # Then
        assert (top + bottom + 1) / 2 == pytest.approx(button.height() / 2, abs=0.5)

    @pytest.mark.parametrize("frame", DSLoadingHandler._SPINNER_FRAMES)
    def test_the_spinner_is_drawn_whole_in_the_icon_button(self, make, frame):
        # Given
        bounds = []
        for button in (make("", DSButtonType.ICON), make("")):
            button.color = QColor("black")
            button.text_color = QColor("white")
            button.update_state(DSButtonState.LOADING)
            # When
            button._on_loading_tick(frame)
            bounds.append(ink_bounds(render(button, QColor("black")), _is_light))
        # Then
        icon, wide = bounds
        assert icon is not None
        assert icon[2] - icon[0] == wide[2] - wide[0]


LONG_LABEL = "Salvar pedido e enviar"
_PADDING = 14


def _is_light(color: QColor) -> bool:
    return color.lightness() >= 160


class TestButtonTextElision:
    def test_text_wider_than_the_button_is_elided(self, make):
        # Given
        button = make(LONG_LABEL)
        button.setFixedWidth(120)
        metrics = QFontMetrics(button._content_font)
        elided = metrics.elidedText(
            LONG_LABEL, Qt.TextElideMode.ElideRight, 120 - 2 * _PADDING
        )
        reference = make(elided)
        reference.setFixedWidth(120)
        # When
        painted = render(button, QColor("black"))
        # Then
        assert elided.endswith("…")
        assert elided != LONG_LABEL
        assert painted == render(reference, QColor("black"))
        _, _, right, _ = ink_bounds(painted, _is_light)
        assert right < 120 - _PADDING

    def test_text_that_fits_is_not_elided(self, make):
        # Given
        button = make("Salvar")
        button.setFixedWidth(120)
        wide = make("Salvar")
        wide.setFixedWidth(300)
        # When
        narrow_bounds = ink_bounds(render(button, QColor("black")), _is_light)
        wide_bounds = ink_bounds(render(wide, QColor("black")), _is_light)
        # Then
        assert narrow_bounds[2] - narrow_bounds[0] == wide_bounds[2] - wide_bounds[0]
        advance = QFontMetrics(button._content_font).horizontalAdvance("Salvar")
        assert narrow_bounds[2] - narrow_bounds[0] + 1 == pytest.approx(advance, abs=3)

    def test_auto_width_grows_with_the_text(self, make):
        # Given
        short = make("OK", width_mode=DSButtonWidth.AUTO)
        long = make(LONG_LABEL, width_mode=DSButtonWidth.AUTO)
        # When
        short.adjustSize()
        long.adjustSize()
        bounds = ink_bounds(render(long, QColor("black")), _is_light)
        # Then
        advance = QFontMetrics(long._content_font).horizontalAdvance(LONG_LABEL)
        assert long.width() > short.width()
        assert long.width() >= advance + 2 * _PADDING
        assert bounds[2] - bounds[0] + 1 == pytest.approx(advance, abs=4)

    def test_elided_text_keeps_the_icon(self, make):
        # Given
        button = make(LONG_LABEL, image=DSImage.from_icon(DSIcon.SAVE))
        button.setFixedWidth(120)
        # When
        painted = render(button, QColor("black"))
        left, _, right, _ = ink_bounds(painted, _is_light)
        # Then
        icon_area = painted.copy(0, 0, _PADDING + DSIconSize.SM, button.height())
        assert ink_bounds(icon_area, _is_light) is not None
        assert left < _PADDING + DSIconSize.SM
        assert right < 120 - _PADDING
