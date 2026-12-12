from dataclasses import replace

import pytest
from PyQt6.QtGui import QColor
from PyQt6.QtWidgets import QWIDGETSIZE_MAX, QPushButton

from mc_designsystem.components import (
    DSContainer,
    DSContainerStyle,
    DSSectionHeader,
    DSStatCard,
)
from mc_designsystem.tokens import DSPalette, qss_color

BLUE = QColor("#2474CF")


@pytest.fixture
def add(qtbot):
    def register(widget):
        qtbot.addWidget(widget)
        return widget

    return register


def test_container_defaults(add):
    container = add(DSContainer())
    assert container.bordered
    assert container.graphicsEffect() is not None
    assert container.padding == 16


def test_container_without_shadow_has_no_effect(add):
    assert add(DSContainer(shadow=False)).graphicsEffect() is None


def test_container_border_is_toggled(add):
    container = add(DSContainer())
    assert "1px solid" in container.styleSheet()
    container.set_bordered(False)
    assert container.bordered is False
    assert "border: none" in container.styleSheet()


@pytest.mark.parametrize(
    ("style", "expected"),
    [
        (DSContainerStyle.PLAIN, qss_color(DSPalette().surface)),
        (DSContainerStyle.SOFT, qss_color(DSPalette().surface_subtle)),
        (DSContainerStyle.TRANSPARENT, "rgba(0, 0, 0, 0)"),
    ],
    ids=lambda v: v.name if isinstance(v, DSContainerStyle) else None,
)
def test_container_style_background(add, style, expected):
    assert f"background-color: {expected}" in add(DSContainer(style)).styleSheet()


def test_container_follows_palette(add):
    container = add(DSContainer())
    container.set_palette(replace(DSPalette(), surface=BLUE))
    assert qss_color(BLUE) in container.styleSheet()


def test_section_header_title(add):
    header = add(DSSectionHeader("Pedidos"))
    assert header.title == "Pedidos"
    header.title = "Clientes"
    assert header.title == "Clientes"


def test_section_header_actions_keep_order(add):
    header = add(DSSectionHeader("Pedidos"))
    first, second = QPushButton("a"), QPushButton("b")
    header.add_action(first)
    header.add_action(second)
    assert header._actions.count() == 2
    assert header._actions.itemAt(0).widget() is first
    assert header._actions.itemAt(1).widget() is second
    assert header.layout().itemAt(0).widget() is header._title_label


def test_stat_card_defaults(add):
    card = add(DSStatCard("Pedidos", "12"))
    card.show()
    assert card._title_label.text() == "PEDIDOS"
    assert card._value_label.text() == "12"
    assert not card._subtitle_label.isVisibleTo(card)
    assert card.fixed is False


def test_stat_card_set_value_with_and_without_subtitle(add):
    card = add(DSStatCard("Pedidos", "12"))
    card.set_value("15", "+3")
    assert card._value_label.text() == "15"
    assert card._subtitle_label.text() == "+3"
    assert card._subtitle_label.isVisibleTo(card)
    card.set_value("15")
    assert not card._subtitle_label.isVisibleTo(card)


def test_stat_card_accent_setter(add):
    card = add(DSStatCard("Pedidos", "12"))
    card.accent = BLUE
    assert card.palette.accent == BLUE
    assert card.accent == BLUE


def test_stat_card_accent_in_constructor_wins_over_palette(add):
    assert add(DSStatCard("a", "1", accent=BLUE)).accent == BLUE


def test_stat_card_fixed_width_locks_the_width(add):
    card = add(DSStatCard("Pedidos", "12", width=200, fixed=True))
    assert card.card_width == 200
    assert card.minimumWidth() == card.maximumWidth() == 200


def test_stat_card_flexible_width_releases_the_maximum(add):
    card = add(DSStatCard("Pedidos", "12", width=200, fixed=True))
    card.fixed = False
    assert card.minimumWidth() == 200
    assert card.maximumWidth() == QWIDGETSIZE_MAX


def test_stat_card_card_width_setter(add):
    card = add(DSStatCard("Pedidos", "12"))
    card.card_width = 240
    assert card.minimumWidth() == 240
