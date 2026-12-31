"""Scenarios of DSContainer (components/containers/container.py):

- Container has no stylesheet
- Container keeps its content inside the border
- Palette change keeps the margins set by the caller
- Shadow follows the container
- Shadow moves to the new parent
- Container survives the end of its old parent
- Container without parent has no shadow window
- Shadow is hidden when the container is deleted
- Shadow stays right behind the container
- Container defaults
- Container without shadow has no effect
- Container border is toggled
- Container style background
- Container follows palette
- Container border takes the palette border color
- Identifier names the root
- Set identifier none clears the name
"""

from dataclasses import replace

import pytest
from PyQt6 import sip
from PyQt6.QtCore import QRect
from PyQt6.QtGui import QColor
from PyQt6.QtWidgets import QWidget

from mc_designsystem.components import (
    DSContainer,
    DSContainerStyle,
)
from mc_designsystem.tokens import DSPalette
from tests.support.values import BLUE

SIZE = (120, 60)
MIDDLE = 30


def color_at(widget: QWidget, x: int, y: int) -> QColor:
    return widget.grab().toImage().pixelColor(x, y)


class TestContainer:
    def test_container_defaults(self, add):
        # When
        host = add(QWidget())
        container = DSContainer(parent=host)
        # Then
        assert container.bordered
        assert container.graphicsEffect() is None
        assert container._backdrop is not None
        assert container.padding == 16

    def test_container_without_shadow_has_no_effect(self, add):
        # When / Then
        assert add(DSContainer(shadow=False)).graphicsEffect() is None

    def test_container_has_no_stylesheet(self, add):
        # When / Then
        assert add(DSContainer()).styleSheet() == ""

    def test_container_border_is_toggled(self, add):
        # Given
        container = add(DSContainer(shadow=False))
        container.resize(*SIZE)
        assert color_at(container, 0, MIDDLE) == DSPalette().border_subtle
        # When
        container.set_bordered(False)
        # Then
        assert container.bordered is False
        assert color_at(container, 0, MIDDLE) == DSPalette().surface

    def test_container_keeps_its_content_inside_the_border(self, add):
        # Given
        container = add(DSContainer())
        container.resize(*SIZE)
        # When / Then
        assert container.contentsRect() == container.rect().adjusted(1, 1, -1, -1)
        # When
        container.set_bordered(False)
        # Then
        assert container.contentsRect() == container.rect()

    def test_palette_change_keeps_the_margins_set_by_the_caller(self, add):
        # Given
        container = add(DSContainer())
        container.setContentsMargins(9, 9, 9, 9)
        # When
        container.set_palette(DSPalette())
        # Then
        assert container.contentsMargins().left() == 9

    @pytest.mark.parametrize(
        ("style", "expected"),
        [
            (DSContainerStyle.PLAIN, DSPalette().surface),
            (DSContainerStyle.SOFT, DSPalette().surface_subtle),
            (DSContainerStyle.TRANSPARENT, BLUE),
        ],
        ids=lambda v: v.name if isinstance(v, DSContainerStyle) else None,
    )
    def test_container_style_background(self, add, style, expected):
        # Given
        host = add(QWidget())
        host.setStyleSheet(f"QWidget {{ background-color: {BLUE.name()}; }}")
        container = DSContainer(style, shadow=False, parent=host)
        container.resize(*SIZE)
        # When / Then
        assert color_at(host, MIDDLE, MIDDLE) == expected

    def test_container_follows_palette(self, add):
        # Given
        container = add(DSContainer(shadow=False))
        container.resize(*SIZE)
        # When
        container.set_palette(replace(DSPalette(), surface=BLUE))
        # Then
        assert color_at(container, MIDDLE, MIDDLE) == BLUE


class TestContainerShadow:
    @pytest.fixture
    def host(self, add):
        host = add(QWidget())
        host.resize(300, 300)
        host.show()
        return host

    def test_shadow_follows_the_container(self, host):
        # Given
        container = DSContainer(parent=host)
        # When
        container.setGeometry(40, 50, *SIZE)
        container.show()
        # Then
        assert container._backdrop.isVisible()
        assert container._backdrop.geometry().contains(container.geometry())
        # When
        container.move(80, 90)
        # Then
        assert container._backdrop.geometry().center() == container.geometry().center()
        # When
        container.hide()
        # Then
        assert not container._backdrop.isVisible()

    def test_shadow_moves_to_the_new_parent(self, host, add):
        # Given
        container = DSContainer(parent=host)
        container.show()
        other = add(QWidget())
        other.show()
        # When
        container.setParent(other)
        container.setGeometry(QRect(20, 20, *SIZE))
        container.show()
        # Then
        assert container._backdrop.parentWidget() is other
        assert container._backdrop.isVisible()

    def test_container_survives_the_end_of_its_old_parent(self, qtbot, add):
        # Given
        old, new = QWidget(), add(QWidget())
        old.show()
        new.show()
        container = DSContainer(parent=old)
        container.show()
        # When
        container.setParent(None)
        sip.delete(old)
        container.setParent(new)
        container.show()
        # Then
        assert container._backdrop.parentWidget() is new
        assert container._backdrop.isVisible()

    def test_container_without_parent_has_no_shadow_window(self, host, add):
        # Given
        container = add(DSContainer(parent=host))
        container.show()
        # When
        container.setParent(None)
        container.show()
        container.resize(200, 150)
        container.set_palette(None)
        # Then
        assert container._backdrop.isHidden()

    def test_shadow_is_hidden_when_the_container_is_deleted(self, host):
        # Given
        container = DSContainer(parent=host)
        container.show()
        shadow = container._backdrop
        # When
        sip.delete(container)
        # Then
        assert shadow.isHidden()

    def test_shadow_stays_right_behind_the_container(self, host):
        # Given
        sibling = QWidget(host)
        # When
        container = DSContainer(parent=host)
        container.show()
        # Then
        order = [child for child in host.children() if child.isWidgetType()]
        assert order == [sibling, container._backdrop, container]

    def test_container_border_takes_the_palette_border_color(self, add):
        # When
        container = add(DSContainer(palette=replace(DSPalette(), border_subtle=BLUE)))
        container.resize(80, 60)
        # Then
        assert color_at(container, 40, 0) == BLUE


class TestContainerIdentifier:
    def test_identifier_names_the_root(self, add):
        # Given
        host = add(QWidget())
        # When
        widget = DSContainer(identifier="status", parent=host)
        # Then
        assert widget.identifier == "status"
        assert host.findChild(DSContainer, "status") is widget

    def test_set_identifier_none_clears_the_name(self, add):
        # Given
        widget = add(DSContainer(identifier="status"))
        # When
        widget.set_identifier(None)
        # Then
        assert widget.identifier is None
        assert widget.objectName() == ""
