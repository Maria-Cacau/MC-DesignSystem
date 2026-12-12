import pytest
from PyQt6.QtGui import QColor, QPixmap

from mc_designsystem.components import DSEmptyState, DSImage, DSNotice
from mc_designsystem.components.containers import DSContainerStyle
from mc_designsystem.tokens import DSIcon, DSPalette, DSStatusType, qss_color

BLUE = QColor("#2474CF")


@pytest.fixture
def pixmap_image():
    pixmap = QPixmap(20, 20)
    pixmap.fill(QColor("red"))
    return DSImage.from_pixmap(pixmap)


@pytest.fixture
def make_notice(qtbot):
    def build(*args, **kwargs):
        notice = DSNotice(*args, **kwargs)
        qtbot.addWidget(notice)
        return notice

    return build


@pytest.fixture
def make_empty(qtbot):
    def build(*args, **kwargs):
        state = DSEmptyState(*args, **kwargs)
        qtbot.addWidget(state)
        return state

    return build


def test_notice_defaults(make_notice):
    notice = make_notice("msg")
    assert notice.text == "msg"
    assert notice.status is None
    assert notice.accent is None
    assert notice.palette == DSPalette()


def test_notice_palette_from_status(make_notice):
    notice = make_notice("x", status=DSStatusType.ERROR)
    assert notice.palette == DSStatusType.ERROR.palette


def test_notice_palette_from_accent(make_notice):
    assert make_notice("x", accent=BLUE).palette == DSPalette.from_accent(BLUE)


def test_notice_status_wins_over_accent(make_notice):
    notice = make_notice("x", status=DSStatusType.ERROR, accent=BLUE)
    assert notice.palette == DSStatusType.ERROR.palette


def test_notice_palette_wins_over_accent_and_status(make_notice):
    custom = DSPalette(fill=BLUE)
    notice = make_notice("x", status=DSStatusType.ERROR, accent=BLUE, palette=custom)
    assert notice.palette is custom


def test_notice_setters_recompute_palette(make_notice):
    notice = make_notice("x")
    notice.set_accent(BLUE)
    assert notice.palette == DSPalette.from_accent(BLUE)
    notice.set_status(DSStatusType.WARNING)
    assert notice.palette == DSStatusType.WARNING.palette
    notice.set_status(None)
    assert notice.palette == DSPalette.from_accent(BLUE)
    notice.set_accent(None)
    assert notice.palette == DSPalette()


def test_notice_set_text(make_notice):
    notice = make_notice("x")
    notice.set_text("y")
    assert notice.text == "y"


def test_notice_set_palette_none_returns_to_derived(make_notice):
    notice = make_notice("x", status=DSStatusType.INFO, palette=DSPalette(fill=BLUE))
    notice.set_palette(None)
    assert notice.palette == DSStatusType.INFO.palette


def test_notice_status_colors_text_with_on_tint(make_notice):
    notice = make_notice("x", status=DSStatusType.ERROR)
    assert qss_color(notice.palette.on_tint) in notice.styleSheet()
    assert qss_color(notice.palette.tint) in notice.styleSheet()


def test_notice_without_image_has_no_icon_even_with_status(make_notice):
    assert make_notice("x", status=DSStatusType.ERROR)._icon_label is None


def test_notice_icon_image_becomes_glyph_text(make_notice):
    notice = make_notice("x", DSImage.from_icon(DSIcon.CHECK))
    assert notice._icon_label.text() == DSIcon.CHECK.value
    assert notice.image.icon_glyph is DSIcon.CHECK


def test_notice_pixmap_image_becomes_pixmap(make_notice, pixmap_image):
    notice = make_notice("x", pixmap_image)
    assert notice._icon_label.text() == ""
    assert not notice._icon_label.pixmap().isNull()


def test_notice_set_image_none_removes_icon(make_notice):
    notice = make_notice("x", DSImage.from_icon(DSIcon.CHECK))
    notice.set_image(None)
    assert notice._icon_label is None


def test_empty_state_shows_icon_image_as_glyph(make_empty):
    state = make_empty("t", image=DSImage.from_icon(DSIcon.SEARCH))
    assert state._icon_label.text() == DSIcon.SEARCH.value
    assert state.image is not None


def test_empty_state_set_image_none_hides_icon(make_empty):
    state = make_empty("t", image=DSImage.from_icon(DSIcon.SEARCH))
    state.show()
    state.set_image(None)
    assert state.image is None
    assert not state._icon_label.isVisibleTo(state)


def test_empty_state_set_title(make_empty):
    state = make_empty("t")
    state.set_title("new")
    assert state._title_label.text() == "new"


def test_empty_state_message_is_optional(make_empty):
    state = make_empty("t", message="m")
    state.show()
    assert state._message_label.isVisibleTo(state)
    state.set_message(None)
    assert not state._message_label.isVisibleTo(state)
    state.set_message("again")
    assert state._message_label.isVisibleTo(state)
    assert state._message_label.text() == "again"


def test_empty_state_is_borderless_by_default_and_toggles(make_empty):
    state = make_empty("t")
    assert state.bordered is False
    assert state._style is DSContainerStyle.TRANSPARENT
    state.set_bordered(True)
    assert state.bordered is True
    assert state._style is DSContainerStyle.PLAIN
    assert state.graphicsEffect() is None
