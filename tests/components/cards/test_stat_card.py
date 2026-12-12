"""Scenarios of DSStatCard (components/cards/stat_card.py):

- Stat card defaults
- Stat card set value with and without subtitle
- Stat card accent setter
- Stat card accent in constructor wins over palette
- Stat card fixed width locks the width
- Stat card flexible width releases the maximum
- Stat card card width setter
- Identifier names title value and subtitle
- Identifier keeps the container root named
"""

from PyQt6.QtWidgets import QWIDGETSIZE_MAX

from mc_designsystem.components import (
    DSLabel,
    DSStatCard,
)
from tests.support.values import BLUE


class TestStatCard:
    def test_stat_card_defaults(self, add):
        # Given
        card = add(DSStatCard("Pedidos", "12"))
        card.show()
        # When / Then
        assert card._title_label.text() == "PEDIDOS"
        assert card._value_label.text() == "12"
        assert not card._subtitle_label.isVisibleTo(card)
        assert card.fixed is False

    def test_stat_card_set_value_with_and_without_subtitle(self, add):
        # Given
        card = add(DSStatCard("Pedidos", "12"))
        # When
        card.set_value("15", "+3")
        # Then
        assert card._value_label.text() == "15"
        assert card._subtitle_label.text() == "+3"
        assert card._subtitle_label.isVisibleTo(card)
        # When
        card.set_value("15")
        # Then
        assert not card._subtitle_label.isVisibleTo(card)

    def test_stat_card_accent_setter(self, add):
        # Given
        card = add(DSStatCard("Pedidos", "12"))
        # When
        card.accent = BLUE
        # Then
        assert card.palette.accent == BLUE
        assert card.accent == BLUE

    def test_stat_card_accent_in_constructor_wins_over_palette(self, add):
        # When / Then
        assert add(DSStatCard("a", "1", accent=BLUE)).accent == BLUE

    def test_stat_card_fixed_width_locks_the_width(self, add):
        # When
        card = add(DSStatCard("Pedidos", "12", width=200, fixed=True))
        # Then
        assert card.card_width == 200
        assert card.minimumWidth() == card.maximumWidth() == 200

    def test_stat_card_flexible_width_releases_the_maximum(self, add):
        # Given
        card = add(DSStatCard("Pedidos", "12", width=200, fixed=True))
        # When
        card.fixed = False
        # Then
        assert card.minimumWidth() == 200
        assert card.maximumWidth() == QWIDGETSIZE_MAX

    def test_stat_card_card_width_setter(self, add):
        # Given
        card = add(DSStatCard("Pedidos", "12"))
        # When
        card.card_width = 240
        # Then
        assert card.minimumWidth() == 240


class TestStatCardIdentifier:
    def test_identifier_names_title_value_and_subtitle(self, add):
        # Given
        card = add(DSStatCard("Orders", "12", subtitle="today", identifier="orders"))
        # When
        value = card.findChild(DSLabel, "orders.value")
        # Then
        assert value.text() == "12"
        assert card.findChild(DSLabel, "orders.title") is not None
        assert card.findChild(DSLabel, "orders.subtitle").text() == "today"

    def test_identifier_keeps_the_container_root_named(self, add):
        # When
        card = add(DSStatCard("Orders", "12", identifier="orders"))
        # Then
        assert card.objectName() == "orders"
