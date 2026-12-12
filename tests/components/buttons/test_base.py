"""Scenarios of DSButtonBase (components/buttons/base.py) and DSButtonVisualState (states.py):

TestDSButtonBaseVisualState
- A plain enabled button is normal
- Hover gives hover
- Press gives pressed
- Focus gives focus
- Checked gives checked
- Disabled gives disabled
- Precedence between simultaneous conditions
- Disabled wins over checked and focus
- Visual checked override is respected
- Visual checked override can hide the native checked

TestDSButtonBaseContent
- Content color is abstract
- Text is centered
- Text follows the width of the button
- Icon and text are centered together
- Icon alone is centered
- Pixmap image is centered vertically
- Content is drawn with the color of the visual state
"""

import pytest
from PyQt6.QtCore import QEvent, QPointF, QRectF, Qt
from PyQt6.QtGui import QColor, QEnterEvent, QFontMetrics, QImage

from mc_designsystem.components import DSButtonVisualState, DSImage
from mc_designsystem.tokens import DSIcon, DSIconSize
from tests.mocks import (
    ButtonBaseAbstractHost,
    ButtonBaseCheckedSpy,
    ButtonBaseHostMock,
    ButtonBaseHostSpy,
)
from tests.mocks.button_base_host import CONTENT_COLOR
from tests.support.pixels import ink_bounds

WIDTH, HEIGHT = 120, 30
GAP = 6


@pytest.fixture
def make(qtbot):
    def build(cls=ButtonBaseHostMock, *args):
        host = cls(*args)
        qtbot.addWidget(host)
        host.resize(WIDTH, HEIGHT)
        host.show()
        qtbot.waitExposed(host)
        qtbot.wait(10)
        host.leaveEvent(QEvent(QEvent.Type.Leave))
        host.clearFocus()
        return host

    return build


def enter(host):
    point = QPointF(1, 1)
    host.enterEvent(QEnterEvent(point, point, point))


def render(host) -> QImage:
    image = QImage(host.size(), QImage.Format.Format_ARGB32)
    image.fill(Qt.GlobalColor.transparent)
    host.render(image)
    return image


def content_bounds(image: QImage) -> tuple[int, int, int, int]:
    """Bounds of the pixels that differ clearly from the window background."""
    background = image.pixelColor(0, 0)

    def differs(color: QColor) -> bool:
        return (
            abs(color.red() - background.red())
            + abs(color.green() - background.green())
            + abs(color.blue() - background.blue())
            > 150
        )

    return ink_bounds(image, differs)


class TestDSButtonBaseVisualState:
    def test_a_plain_enabled_button_is_normal(self, make):
        # Given
        host = make()
        # When / Then
        assert host.visual_state() is DSButtonVisualState.NORMAL

    def test_hover_gives_hover(self, make):
        # Given
        host = make()
        # When
        enter(host)
        # Then
        assert host.visual_state() is DSButtonVisualState.HOVER

    def test_press_gives_pressed(self, make, qtbot):
        # Given
        host = make()
        # When
        qtbot.mousePress(host, Qt.MouseButton.LeftButton)
        # Then
        assert host.visual_state() is DSButtonVisualState.PRESSED

    def test_focus_gives_focus(self, make):
        # Given
        host = make()
        host.setFocusPolicy(Qt.FocusPolicy.StrongFocus)
        # When
        host.setFocus(Qt.FocusReason.TabFocusReason)
        # Then
        assert host.visual_state() is DSButtonVisualState.FOCUS

    def test_checked_gives_checked(self, make):
        # Given
        host = make()
        host.setCheckable(True)
        # When
        host.setChecked(True)
        # Then
        assert host.visual_state() is DSButtonVisualState.CHECKED

    def test_disabled_gives_disabled(self, make):
        # Given
        host = make()
        # When
        host.setEnabled(False)
        # Then
        assert host.visual_state() is DSButtonVisualState.DISABLED

    @pytest.mark.parametrize(
        ("conditions", "expected"),
        [
            (("checked", "pressed", "hover", "focus"), DSButtonVisualState.CHECKED),
            (("pressed", "hover", "focus"), DSButtonVisualState.PRESSED),
            (("hover", "focus"), DSButtonVisualState.HOVER),
            (("focus",), DSButtonVisualState.FOCUS),
        ],
        ids=lambda v: v.name if isinstance(v, DSButtonVisualState) else None,
    )
    def test_precedence_between_simultaneous_conditions(
        self, make, qtbot, conditions, expected
    ):
        # Given
        host = make()
        host.setCheckable(True)
        host.setFocusPolicy(Qt.FocusPolicy.StrongFocus)
        # When
        if "checked" in conditions:
            host.setChecked(True)
        if "pressed" in conditions:
            qtbot.mousePress(host, Qt.MouseButton.LeftButton)
        if "hover" in conditions:
            enter(host)
        if "focus" in conditions:
            host.setFocus(Qt.FocusReason.TabFocusReason)
        # Then
        assert host.visual_state() is expected

    def test_disabled_wins_over_checked_and_focus(self, make):
        # Given
        host = make()
        host.setCheckable(True)
        host.setFocusPolicy(Qt.FocusPolicy.StrongFocus)
        host.setChecked(True)
        host.setFocus(Qt.FocusReason.TabFocusReason)
        # When
        host.setEnabled(False)
        # Then
        assert host.visual_state() is DSButtonVisualState.DISABLED

    def test_visual_checked_override_is_respected(self, make):
        # Given
        host = make(ButtonBaseCheckedSpy)
        host.visually_checked = True
        # When / Then
        assert not host.isChecked()
        assert host.visual_state() is DSButtonVisualState.CHECKED

    def test_visual_checked_override_can_hide_the_native_checked(self, make):
        # Given
        host = make(ButtonBaseCheckedSpy)
        host.setCheckable(True)
        host.setChecked(True)
        # When / Then
        assert host.visual_state() is DSButtonVisualState.NORMAL


class TestDSButtonBaseContent:
    def test_content_color_is_abstract(self, qtbot):
        # Given
        host = ButtonBaseAbstractHost()
        qtbot.addWidget(host)
        # When / Then
        with pytest.raises(NotImplementedError):
            host._content_color(DSButtonVisualState.NORMAL)

    def test_text_is_centered(self, make):
        # Given
        host = make(ButtonBaseHostMock, "HEH")
        # When
        left, top, right, bottom = content_bounds(render(host))
        # Then
        assert (left + right + 1) / 2 == pytest.approx(WIDTH / 2, abs=1.5)
        assert (top + bottom + 1) / 2 == pytest.approx(HEIGHT / 2, abs=1.5)

    def test_text_follows_the_width_of_the_button(self, make):
        # Given
        host = make(ButtonBaseHostMock, "HEH")
        before = content_bounds(render(host))
        # When
        host.resize(WIDTH + 20, HEIGHT)
        after = content_bounds(render(host))
        # Then
        assert after[0] - before[0] == 10
        assert after[1] == before[1]

    def test_icon_and_text_are_centered_together(self, make):
        # Given
        host = make(ButtonBaseHostSpy, "Salvar", DSImage.from_icon(DSIcon.CHECK))
        advance = QFontMetrics(host._content_font).horizontalAdvance("Salvar")
        total = DSIconSize.SM + GAP + advance
        host.image_calls.clear()
        # When
        render(host)
        # Then
        assert host.image_calls == [
            (QRectF(0, 0, WIDTH, HEIGHT), int((WIDTH - total) / 2))
        ]

    def test_icon_alone_is_centered(self, make):
        # Given
        host = make(ButtonBaseHostSpy, "", DSImage.from_icon(DSIcon.CHECK))
        host.image_calls.clear()
        # When
        render(host)
        # Then
        assert host.image_calls == [
            (QRectF(0, 0, WIDTH, HEIGHT), int((WIDTH - DSIconSize.SM) / 2))
        ]

    def test_pixmap_image_is_centered_vertically(self, make, image):
        # Given
        host = make(ButtonBaseHostMock, "", image)
        # When
        _, top, _, bottom = content_bounds(render(host))
        # Then
        assert (top + bottom + 1) / 2 == HEIGHT / 2

    def test_content_is_drawn_with_the_color_of_the_visual_state(self, make):
        # Given
        host = make(ButtonBaseHostMock, "HEH")
        # When
        rendered = render(host)
        colors = {
            rendered.pixelColor(x, y).rgb() for x in range(WIDTH) for y in range(HEIGHT)
        }
        # Then
        assert CONTENT_COLOR.rgb() in colors
