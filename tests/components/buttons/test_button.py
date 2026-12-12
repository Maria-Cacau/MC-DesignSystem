"""Scenarios of DSButton (components/buttons/button.py):

- Button type properties
- Button width modes
- Height is fixed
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
- Loading keeps the size of the button
- Loading shows only the spinner without icon
- Leaving loading restores text, icon and size rules
- Changing width mode during loading keeps the size
- Palette recolors fill and hover
- Palette none returns to brand fill
- Refresh style applies manual color
- Identifier names the root
- Set identifier none clears the name
"""

from dataclasses import replace

import pytest
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QWIDGETSIZE_MAX, QSizePolicy, QWidget

from mc_designsystem.components import (
    DSButton,
    DSButtonState,
    DSButtonType,
    DSButtonVisualState,
    DSButtonWidth,
    DSImage,
)
from mc_designsystem.handlers.loading_handler import DSLoadingHandler
from mc_designsystem.tokens import COLORS, DSIcon, DSPalette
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
        assert button.height() == 30
        assert button.minimumHeight() == button.maximumHeight() == 30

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
        assert button.isEnabled()
        assert button.graphicsEffect() is None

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
