"""Scenarios of DSAreaInput (components/inputs/area_input.py):

- Is input base with plain text editor
- Defaults
- Fit grows with content and shrinks back
- Text changed emits current text
- Max height caps growth and enables scroll
- Min height
- Fixed mode keeps height and scrolls when content overflows
- Fill mode is rejected in constructor
- Fill mode is rejected in setter and keeps fit
- Narrower width increases height
- Group features
- Identifier names field label and error
- Typing into the named field changes the text
- Named error shows the status message
- Set identifier none clears the parts
"""

import pytest
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QLabel, QPlainTextEdit, QVBoxLayout, QWidget

from mc_designsystem.components import DSAreaInput, DSInputBase, DSSizeMode
from mc_designsystem.tokens import DSStatusType
from tests.mocks import SignalRecorderMock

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


class TestAreaInput:
    def test_is_input_base_with_plain_text_editor(self, make):
        # When
        area = make(label="L")
        # Then
        assert isinstance(area, DSInputBase)
        assert isinstance(area._edit, QPlainTextEdit)
        assert area._edit.lineWrapMode() == QPlainTextEdit.LineWrapMode.WidgetWidth
        assert area._edit.horizontalScrollBarPolicy() == ALWAYS_OFF

    def test_defaults(self, make):
        # When
        area = make(label="L", placeholder="ph")
        # Then
        assert area.height_mode is DSSizeMode.FIT
        assert field_height(area) == 58
        assert area.text == ""
        assert area._edit.placeholderText() == "ph"

    def test_fit_grows_with_content_and_shrinks_back(self, make):
        # Given
        area = make()
        # When
        area.set_text(LINES_5)
        five = field_height(area)
        # Then
        assert five > 58
        # When
        area.set_text("a")
        # Then
        assert field_height(area) == 58
        # When
        area.set_text(LINES_8)
        # Then
        assert field_height(area) > five

    def test_text_changed_emits_current_text(self, make, qtbot):
        # Given
        area = make()
        values = SignalRecorderMock(area.text_changed)
        # When
        area.set_text(LINES_5)
        # Then
        assert values[-1] == LINES_5
        # When
        qtbot.keyClicks(area._edit, "xy")
        # Then
        assert values[-1].startswith("xy")

    def test_max_height_caps_growth_and_enables_scroll(self, make):
        # Given
        area = make()
        # When
        area.set_max_height(100)
        area.set_text("a")
        # Then
        assert field_height(area) == 58
        # When
        area.set_text(LINES_8)
        # Then
        assert field_height(area) == 100
        assert area._edit.verticalScrollBarPolicy() == AS_NEEDED
        # When
        area.set_max_height(None)
        # Then
        assert field_height(area) > 100
        assert area._edit.verticalScrollBarPolicy() == ALWAYS_OFF

    def test_min_height(self, make):
        # Given
        area = make()
        # When
        area.set_min_height(200)
        # Then
        assert field_height(area) == 200

    def test_fixed_mode_keeps_height_and_scrolls_when_content_overflows(self, make):
        # Given
        area = make()
        # When
        area.set_height_mode(DSSizeMode.FIXED)
        # Then
        assert field_height(area) == 58
        # When
        area.set_text(LINES_8)
        # Then
        assert field_height(area) == 58
        assert area._edit.verticalScrollBarPolicy() == AS_NEEDED
        # When
        area.set_text("a")
        # Then
        assert area._edit.verticalScrollBarPolicy() == ALWAYS_OFF

    def test_fill_mode_is_rejected_in_constructor(self, qtbot):
        # When / Then
        with pytest.raises(ValueError):
            DSAreaInput(height_mode=DSSizeMode.FILL)

    def test_fill_mode_is_rejected_in_setter_and_keeps_fit(self, make):
        # Given
        area = make()
        # When / Then
        with pytest.raises(ValueError):
            area.set_height_mode(DSSizeMode.FILL)
        # Then
        assert area.height_mode is DSSizeMode.FIT

    def test_narrower_width_increases_height(self, host, make):
        # When
        area = make(text="palavra " * 80)
        # Then
        assert field_height(area) > 58
        # When
        host.setFixedWidth(900)
        wide = field_height(area)
        host.setFixedWidth(400)
        # Then
        assert field_height(area) > wide

    def test_group_features(self, make):
        # When
        area = make(
            label="Obs",
            required=True,
            height_mode=DSSizeMode.FIXED,
            min_height=80,
            text="t",
        )
        # Then
        assert field_height(area) == 80
        assert area._mark.isVisibleTo(area)
        # When
        area.set_status(DSStatusType.ERROR, "erro")
        # Then
        assert area._message.isVisibleTo(area)
        assert area._message.text() == "erro"
        # When
        area.set_status(None)
        # Then
        assert not area._message.isVisibleTo(area)
        # When
        area.set_required(False)
        # Then
        assert not area._mark.isVisibleTo(area)
        # When
        area.set_label(None)
        # Then
        assert not area._label_row.isVisibleTo(area)
        # When
        area.set_enabled(False)
        # Then
        assert not area._edit.isEnabled()
        # When
        area.set_placeholder("novo")
        # Then
        assert area._edit.placeholderText() == "novo"


class TestAreaInputIdentifier:
    def test_identifier_names_field_label_and_error(self, add):
        # When
        field = add(DSAreaInput("Notes", identifier="customer"))
        # Then
        assert field.objectName() == "customer"
        assert field.findChild(QPlainTextEdit, "customer.field") is not None
        assert field.findChild(QLabel, "customer.label").text() != ""
        assert field.findChild(QLabel, "customer.error") is not None

    def test_typing_into_the_named_field_changes_the_text(self, add, qtbot):
        # Given
        field = add(DSAreaInput("Notes", identifier="customer"))
        field.show()
        # When
        qtbot.keyClicks(field.findChild(QPlainTextEdit, "customer.field"), "abc")
        # Then
        assert field.text == "abc"

    def test_named_error_shows_the_status_message(self, add):
        # Given
        field = add(DSAreaInput("Notes", identifier="customer"))
        field.show()
        # When
        field.set_status(DSStatusType.ERROR, "Required")
        # Then
        error = field.findChild(QLabel, "customer.error")
        assert error.text() == "Required"
        assert error.isVisible()

    def test_set_identifier_none_clears_the_parts(self, add):
        # Given
        field = add(DSAreaInput("Notes", identifier="customer"))
        # When
        field.set_identifier(None)
        # Then
        assert field.findChild(QPlainTextEdit, "customer.field") is None
        assert field.findChild(QLabel, "customer.error") is None
