import pytest
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QPlainTextEdit, QVBoxLayout, QWidget

from mc_designsystem.components import DSAreaInput, DSInputBase, DSSizeMode
from mc_designsystem.tokens import DSStatusType

LINES_5 = "a\nb\nc\nd\ne"
LINES_8 = "a\nb\nc\nd\ne\nf\ng\nh"
ALWAYS_OFF = Qt.ScrollBarPolicy.ScrollBarAlwaysOff
AS_NEEDED = Qt.ScrollBarPolicy.ScrollBarAsNeeded


def field_height(area):
    return area._frame.height() - 4


@pytest.fixture
def host(qtbot):
    root = QWidget()
    qtbot.addWidget(root)
    QVBoxLayout(root)
    root.setFixedWidth(400)
    root.show()
    return root


@pytest.fixture
def make(host, qtbot):
    def build(**kwargs):
        area = DSAreaInput(**kwargs)
        host.layout().addWidget(area)
        qtbot.wait(1)
        return area

    return build


def test_is_input_base_with_plain_text_editor(make):
    area = make(label="L")
    assert isinstance(area, DSInputBase)
    assert isinstance(area._edit, QPlainTextEdit)
    assert area._edit.lineWrapMode() == QPlainTextEdit.LineWrapMode.WidgetWidth
    assert area._edit.horizontalScrollBarPolicy() == ALWAYS_OFF


def test_defaults(make):
    area = make(label="L", placeholder="ph")
    assert area.height_mode is DSSizeMode.FIT
    assert field_height(area) == 58
    assert area.text == ""
    assert area._edit.placeholderText() == "ph"


def test_fit_grows_with_content_and_shrinks_back(make):
    area = make()
    area.set_text(LINES_5)
    five = field_height(area)
    assert five > 58
    area.set_text("a")
    assert field_height(area) == 58
    area.set_text(LINES_8)
    assert field_height(area) > five


def test_text_changed_emits_current_text(make, qtbot):
    area = make()
    values = []
    area.text_changed.connect(values.append)
    area.set_text(LINES_5)
    assert values[-1] == LINES_5
    qtbot.keyClicks(area._edit, "xy")
    assert values[-1].startswith("xy")


def test_max_height_caps_growth_and_enables_scroll(make):
    area = make()
    area.set_max_height(100)
    area.set_text("a")
    assert field_height(area) == 58
    area.set_text(LINES_8)
    assert field_height(area) == 100
    assert area._edit.verticalScrollBarPolicy() == AS_NEEDED
    area.set_max_height(None)
    assert field_height(area) > 100
    assert area._edit.verticalScrollBarPolicy() == ALWAYS_OFF


def test_min_height(make):
    area = make()
    area.set_min_height(200)
    assert field_height(area) == 200


def test_fixed_mode_keeps_height_and_scrolls_when_content_overflows(make):
    area = make()
    area.set_height_mode(DSSizeMode.FIXED)
    assert field_height(area) == 58
    area.set_text(LINES_8)
    assert field_height(area) == 58
    assert area._edit.verticalScrollBarPolicy() == AS_NEEDED
    area.set_text("a")
    assert area._edit.verticalScrollBarPolicy() == ALWAYS_OFF


def test_fill_mode_is_rejected_in_constructor(qtbot):
    with pytest.raises(ValueError):
        DSAreaInput(height_mode=DSSizeMode.FILL)


def test_fill_mode_is_rejected_in_setter_and_keeps_fit(make):
    area = make()
    with pytest.raises(ValueError):
        area.set_height_mode(DSSizeMode.FILL)
    assert area.height_mode is DSSizeMode.FIT


def test_narrower_width_increases_height(host, make):
    area = make(text="palavra " * 80)
    assert field_height(area) > 58
    host.setFixedWidth(900)
    wide = field_height(area)
    host.setFixedWidth(400)
    assert field_height(area) > wide


def test_group_features(make):
    area = make(
        label="Obs",
        required=True,
        height_mode=DSSizeMode.FIXED,
        min_height=80,
        text="t",
    )
    assert field_height(area) == 80
    assert area._mark.isVisibleTo(area)
    area.set_status(DSStatusType.ERROR, "erro")
    assert area._message.isVisibleTo(area)
    assert area._message.text() == "erro"
    area.set_status(None)
    assert not area._message.isVisibleTo(area)
    area.set_required(False)
    assert not area._mark.isVisibleTo(area)
    area.set_label(None)
    assert not area._label_row.isVisibleTo(area)
    area.set_enabled(False)
    assert not area._edit.isEnabled()
    area.set_placeholder("novo")
    assert area._edit.placeholderText() == "novo"
