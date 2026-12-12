from dataclasses import replace

import pytest
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QColor
from PyQt6.QtWidgets import QWIDGETSIZE_MAX, QSizePolicy

from mc_designsystem.components import (
    DSButton,
    DSButtonState,
    DSButtonType,
    DSButtonWidth,
    DSImage,
)
from mc_designsystem.handlers.loading_handler import DSLoadingHandler
from mc_designsystem.tokens import COLORS, DSIcon, DSIconSize, DSPalette, qss_color

BLUE = QColor("#2474CF")
HOVER = QColor("#173B6A")
RED = QColor("#ff0000")


@pytest.fixture
def make(qtbot):
    def build(*args, **kwargs):
        button = DSButton(*args, **kwargs)
        qtbot.addWidget(button)
        return button

    return build


@pytest.mark.parametrize(
    ("button_type", "is_square", "min_width"),
    [
        (DSButtonType.PRIMARY, False, 120),
        (DSButtonType.SECONDARY, False, 120),
        (DSButtonType.ICON, True, 30),
    ],
    ids=lambda v: v.name if isinstance(v, DSButtonType) else None,
)
def test_button_type_properties(button_type, is_square, min_width):
    assert button_type.height == 30
    assert button_type.is_square is is_square
    assert button_type.min_width == min_width


def test_button_width_modes():
    assert DSButtonWidth.DEFAULT.min_width is None
    assert DSButtonWidth.AUTO.min_width == 64
    assert not DSButtonWidth.DEFAULT.fits_text
    assert DSButtonWidth.AUTO.fits_text


@pytest.mark.parametrize("button_type", list(DSButtonType), ids=lambda t: t.name)
def test_height_is_fixed(make, button_type):
    button = make("x", button_type)
    assert button.height() == 30
    assert button.minimumHeight() == button.maximumHeight() == 30


def test_primary_default_width(make):
    button = make("Salvar")
    assert button.minimumWidth() == 120
    assert button.sizePolicy().horizontalPolicy() == QSizePolicy.Policy.Minimum


def test_auto_width(make):
    button = make("Salvar", width_mode=DSButtonWidth.AUTO)
    assert button.minimumWidth() == 64
    assert button.sizePolicy().horizontalPolicy() == QSizePolicy.Policy.Fixed


def test_icon_button_is_square(make):
    button = make("", DSButtonType.ICON, image=DSImage.from_icon(DSIcon.TRASH))
    assert button.minimumWidth() == button.maximumWidth() == 30


def test_switching_width_mode_does_not_inherit_limits(make):
    button = make("Salvar")
    button.width_mode = DSButtonWidth.AUTO
    button.width_mode = DSButtonWidth.DEFAULT
    assert button.minimumWidth() == 120
    assert button.maximumWidth() == QWIDGETSIZE_MAX
    assert button.sizePolicy().horizontalPolicy() == QSizePolicy.Policy.Minimum


def test_without_image(make):
    button = make("Consultar")
    assert button.icon().isNull()
    assert button.image is None


def test_with_icon_image(make):
    button = make("Consultar", image=DSImage.from_icon(DSIcon.SEARCH))
    assert not button.icon().isNull()
    assert button.image.icon_glyph is DSIcon.SEARCH
    assert button.iconSize().height() == DSIconSize.SM


def test_set_image_none_clears_icon(make):
    button = make("Consultar", image=DSImage.from_icon(DSIcon.SEARCH))
    button.set_image(None)
    assert button.icon().isNull()


def test_icon_type_accepts_icon_image(make):
    button = make("", DSButtonType.ICON, image=DSImage.from_icon(DSIcon.TRASH))
    assert not button.icon().isNull()


def test_click_emits_clicked(make, qtbot):
    button = make("x")
    with qtbot.waitSignal(button.clicked):
        qtbot.mouseClick(button, Qt.MouseButton.LeftButton)


def test_set_action_runs_callback_on_click(make, qtbot):
    button = make("x")
    calls = []
    button.set_action(lambda: calls.append(1))
    qtbot.mouseClick(button, Qt.MouseButton.LeftButton)
    assert calls == [1]


def test_disabled_state_blocks_clicks_and_dims(make, qtbot):
    button = make("x")
    button.update_state(DSButtonState.DISABLED)
    assert not button.isEnabled()
    assert button.graphicsEffect().opacity() == 0.35
    with qtbot.assertNotEmitted(button.clicked):
        qtbot.mouseClick(button, Qt.MouseButton.LeftButton)


def test_loading_state_animates_and_default_restores(make, qtbot):
    button = make("Salvar")
    button.update_state(DSButtonState.LOADING)
    qtbot.waitUntil(lambda: button.text() in DSLoadingHandler._SPINNER_FRAMES)
    assert button._loading_timer.isActive()
    button.update_state(DSButtonState.DEFAULT)
    assert button.text() == "Salvar"
    assert not button._loading_timer.isActive()


def test_loading_state_ignores_clicks(make, qtbot):
    button = make("Salvar")
    button.update_state(DSButtonState.LOADING)
    with qtbot.assertNotEmitted(button.clicked):
        qtbot.mouseClick(button, Qt.MouseButton.LeftButton)


@pytest.mark.parametrize("key", [Qt.Key.Key_Space, Qt.Key.Key_Return, Qt.Key.Key_Enter])
def test_loading_state_ignores_keyboard_activation(make, qtbot, key):
    button = make("Salvar")
    button.update_state(DSButtonState.LOADING)
    button.setFocus()
    with qtbot.assertNotEmitted(button.clicked):
        qtbot.keyClick(button, key)


def test_disabled_then_loading_is_not_stuck(make):
    button = make("Salvar")
    button.update_state(DSButtonState.DISABLED)
    button.update_state(DSButtonState.LOADING)
    assert button.isEnabled()
    assert button.graphicsEffect() is None


def test_palette_recolors_fill_and_hover(make):
    button = make("x")
    button.set_palette(replace(DSPalette(), fill=BLUE, fill_hover=HOVER))
    assert qss_color(BLUE) in button.styleSheet()
    assert qss_color(HOVER) in button.styleSheet()


def test_palette_none_returns_to_brand_fill(make):
    button = make("x")
    button.set_palette(replace(DSPalette(), fill=BLUE))
    button.set_palette(None)
    assert qss_color(COLORS.bg_brand) in button.styleSheet()


def test_refresh_style_applies_manual_color(make):
    button = make("x")
    button.color = RED
    button.refresh_style()
    assert qss_color(RED) in button.styleSheet()
