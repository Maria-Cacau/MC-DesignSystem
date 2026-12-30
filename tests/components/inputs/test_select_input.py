"""Scenarios of DSSelectInput (components/inputs/select_input.py):

TestSelectInputOptions:
- Is input base
- Empty select shows placeholder
- Placeholder is not an item
- Custom placeholder
- Duplicate keys in constructor
- Duplicate keys in set options keep previous options
- Initial current
- Unknown initial current raises
- Set current emits key including non string
- Set current to same key does not emit
- Set current unknown key raises
- Set current none emits none
- Set options keeps current when still present
- Set options emits none when current disappears
- Set options without keep current resets
- Set option enabled toggles item
- Option disabled by data is disabled item
- Set option enabled unknown key raises
- Base features

TestSelectInputSearch:
- Search defaults
- Code defaults to none
- Enabling search makes combo editable with placeholder
- Completer matches contains case insensitive
- Filter by name matches inside words
- Filter by code
- Filter by code is case insensitive
- Filter by name only
- Max visible items while typing uses search limit
- No match shows nothing by default
- No match shows disabled message row
- Message row disappears when there is a match
- Pick by activation sets current once
- Exact text on focus out selects option
- Text of current option does not emit again
- Text of disabled option does not select
- Focus out with non matching text clears current
- Focus out with junk and no current clears without emitting
- Set current shows name in the field
- Arrows with popup closed do not select
- Arrows in popup keep typed text and escape restores it
- Focus out after arrows without enter clears current
- Enter after arrows selects and emits once
- Mouse click on suggestion selects and emits once
- Limit setters update properties and completer
- Browse lists every option
- Set options refills search model
- Set option enabled reaches search model
- Disabling search keeps current and placeholder
- Non searchable select ignores code

TestSelectInputIdentifier:
- Identifier names field label error and popup
- Popup window is a top level widget found by name
- Open and close popup toggle the list
- List takes the palette set before and after it opens
- List has no frame besides its own border
- Option rect locates the option to click
- Option rect of an unknown key raises
- Searchable popup is named and locates only listed options
- Set identifier none clears the parts
"""

from dataclasses import replace

import pytest
from PyQt6.QtCore import QEvent, QRect, Qt
from PyQt6.QtGui import QColor, QFocusEvent
from PyQt6.QtTest import QTest
from PyQt6.QtWidgets import (
    QApplication,
    QComboBox,
    QLabel,
    QListView,
    QVBoxLayout,
    QWidget,
)

from mc_designsystem.components import DSInputBase, DSOption, DSSelectInput
from mc_designsystem.tokens import DSPalette, DSStatusType
from tests.mocks import SignalRecorderMock

OPTIONS = [
    DSOption("a", "A"),
    DSOption(2, "Two"),
    DSOption("c", "C", enabled=False),
]


PRODUCTS = [
    DSOption("tb1", "Mini tabletinho no card", code="TB01"),
    DSOption("tb2", "Tablete 100g", code="TB02"),
    DSOption("bm1", "Bombom trufado", code="BM01"),
    DSOption("cx1", "Caixa presente", code="CX01"),
    DSOption("nc", "Sem código"),
    DSOption("off", "Tablete desativado", code="TB09", enabled=False),
]


@pytest.fixture
def make(qtbot):
    def build(options=OPTIONS, *args, **kwargs):
        select = DSSelectInput(options, *args, **kwargs)
        qtbot.addWidget(select)
        return select

    return build


@pytest.fixture
def select(make):
    return make(label="Lbl")


@pytest.fixture
def emitted(select):
    return SignalRecorderMock(select.current_changed)


@pytest.fixture
def search_host(qtbot):
    host = QWidget()
    qtbot.addWidget(host)
    layout = QVBoxLayout(host)
    select = DSSelectInput(PRODUCTS, "Produto", placeholder="Buscar produto…")
    layout.addWidget(select)
    host.show()
    host.activateWindow()
    qtbot.waitUntil(host.isActiveWindow)
    select.host = host
    return select


@pytest.fixture
def searching(search_host):
    search_host.set_searchable(True)
    yield search_host
    if search_host._completer is not None:
        search_host._completer.popup().hide()


@pytest.fixture
def picked(searching):
    return SignalRecorderMock(searching.current_changed)


@pytest.fixture
def type_text(searching, qtbot):
    def type_(text):
        line = searching._combo.lineEdit()
        line.clear()
        line.setFocus()
        qtbot.keyClicks(line, text)
        return shown(searching)

    return type_


def shown(select):
    model = select._completer.completionModel()
    return [
        model.index(row, 0).data(Qt.ItemDataRole.DisplayRole)
        for row in range(model.rowCount())
    ]


def focus_out(select):
    select._completer.popup().hide()
    QApplication.sendEvent(
        select._combo.lineEdit(),
        QFocusEvent(QEvent.Type.FocusOut, Qt.FocusReason.TabFocusReason),
    )


def activate_first(select):
    completer = select._completer
    completer.complete()
    index = completer.completionModel().index(0, 0)
    completer.activated[type(index)].emit(index)


STATES = [DSOption("sp", "São Paulo"), DSOption("rj", "Rio")]


class TestSelectInputOptions:
    def test_is_input_base(self, select):
        # When / Then
        assert isinstance(select, DSInputBase)

    def test_empty_select_shows_placeholder(self, select):
        # When / Then
        assert select.current_key is None
        assert select._combo.placeholderText() == "— Selecione —"
        assert select._combo.currentIndex() == -1
        assert select._combo.count() == 3

    def test_placeholder_is_not_an_item(self, select):
        # When / Then
        assert all(
            select._combo.itemText(row) != "— Selecione —"
            for row in range(select._combo.count())
        )

    def test_custom_placeholder(self, make):
        # When / Then
        assert make(placeholder="Escolha")._combo.placeholderText() == "Escolha"

    def test_duplicate_keys_in_constructor(self, qtbot):
        # When / Then
        with pytest.raises(ValueError):
            DSSelectInput([DSOption("a", "x"), DSOption("a", "y")])

    def test_duplicate_keys_in_set_options_keep_previous_options(self, select):
        # When / Then
        with pytest.raises(ValueError):
            select.set_options([DSOption(1, "x"), DSOption(1, "y")])
        # Then
        assert select._combo.count() == 3

    def test_initial_current(self, make):
        # When
        select = make(current=2)
        # Then
        assert select.current_key == 2
        assert select._combo.currentText() == "Two"

    def test_unknown_initial_current_raises(self, qtbot):
        # When / Then
        with pytest.raises(ValueError):
            DSSelectInput(OPTIONS, current="zz")

    def test_set_current_emits_key_including_non_string(self, select, emitted):
        # When
        select.set_current("a")
        select.set_current(2)
        # Then
        assert emitted == ["a", 2]
        assert select.current_key == 2

    def test_set_current_to_same_key_does_not_emit(self, select, emitted):
        # Given
        select.set_current(2)
        # When
        select.set_current(2)
        # Then
        assert emitted == [2]

    def test_set_current_unknown_key_raises(self, select):
        # When / Then
        with pytest.raises(ValueError):
            select.set_current("nope")

    def test_set_current_none_emits_none(self, select, emitted):
        # Given
        select.set_current("a")
        # When
        select.set_current(None)
        # Then
        assert emitted[-1] is None
        assert select.current_key is None

    def test_set_options_keeps_current_when_still_present(self, select, emitted):
        # Given
        select.set_current("a")
        emitted.clear()
        # When
        select.set_options([DSOption("x", "X"), DSOption("a", "A2")])
        # Then
        assert select.current_key == "a"
        assert select._combo.currentText() == "A2"
        assert emitted == []

    def test_set_options_emits_none_when_current_disappears(self, select, emitted):
        # Given
        select.set_current("a")
        emitted.clear()
        # When
        select.set_options([DSOption("x", "X")])
        # Then
        assert select.current_key is None
        assert emitted == [None]

    def test_set_options_without_keep_current_resets(self, select, emitted):
        # Given
        select.set_current("a")
        emitted.clear()
        # When
        select.set_options(OPTIONS, keep_current=False)
        # Then
        assert select.current_key is None
        assert emitted == [None]

    def test_set_option_enabled_toggles_item(self, select):
        # When
        select.set_option_enabled("a", False)
        # Then
        assert not select._model.item(0).isEnabled()
        # When
        select.set_option_enabled("a", True)
        # Then
        assert select._model.item(0).isEnabled()

    def test_option_disabled_by_data_is_disabled_item(self, select):
        # When / Then
        assert not select._model.item(2).isEnabled()

    def test_set_option_enabled_unknown_key_raises(self, select):
        # When / Then
        with pytest.raises(ValueError):
            select.set_option_enabled("q", True)

    def test_base_features(self, make):
        # Given
        select = make(label="L", required=True)
        select.show()
        # When
        select.set_status(DSStatusType.ERROR, "msg")
        # Then
        assert select._message.text() == "msg"
        assert not select._message.isHidden()
        assert not select._mark.isHidden()
        assert select._label.text() == "L"
        assert select._frame.height() == 34
        # When
        select.set_enabled(False)
        # Then
        assert not select.isEnabled()
        # When
        select.set_enabled(True)
        # Then
        assert select.isEnabled()


class TestSelectInputSearch:
    def test_search_defaults(self, search_host):
        # When / Then
        assert not search_host.searchable
        assert not search_host._combo.isEditable()
        assert search_host.browse_max_items == 10
        assert search_host.search_max_items == 15
        assert search_host.empty_message is None

    def test_code_defaults_to_none(self):
        # When / Then
        assert DSOption("a", "A").code is None

    def test_enabling_search_makes_combo_editable_with_placeholder(self, searching):
        # When
        line = searching._combo.lineEdit()
        # Then
        assert searching.searchable
        assert searching._combo.isEditable()
        assert line.placeholderText() == "Buscar produto…"

    def test_completer_matches_contains_case_insensitive(self, searching):
        # Given
        completer = searching._completer
        # When / Then
        assert completer.filterMode() == Qt.MatchFlag.MatchContains
        assert completer.caseSensitivity() == Qt.CaseSensitivity.CaseInsensitive

    def test_filter_by_name_matches_inside_words(self, type_text):
        # When
        names = type_text("tab")
        # Then
        assert "Mini tabletinho no card" in names
        assert "Tablete 100g" in names
        assert "Bombom trufado" not in names

    def test_filter_by_code(self, type_text):
        # When / Then
        assert type_text("TB02") == ["Tablete 100g"]

    def test_filter_by_code_is_case_insensitive(self, type_text):
        # When
        names = type_text("tb0")
        # Then
        assert "Mini tabletinho no card" in names
        assert "Bombom trufado" not in names

    def test_filter_by_name_only(self, type_text):
        # When / Then
        assert type_text("trufado") == ["Bombom trufado"]

    def test_max_visible_items_while_typing_uses_search_limit(
        self, searching, type_text
    ):
        # When
        type_text("trufado")
        # Then
        assert searching._completer.maxVisibleItems() == 15

    def test_no_match_shows_nothing_by_default(self, type_text):
        # When / Then
        assert type_text("zzz") == []

    def test_no_match_shows_disabled_message_row(self, searching, type_text):
        # When
        searching.set_empty_message("Nenhum resultado")
        # Then
        assert len(type_text("zzz")) == 1
        # When
        index = searching._completer.completionModel().index(0, 0)
        # Then
        assert not index.flags() & Qt.ItemFlag.ItemIsEnabled
        assert index.data(Qt.ItemDataRole.UserRole + 3) == "Nenhum resultado"

    def test_message_row_disappears_when_there_is_a_match(self, searching, type_text):
        # Given
        searching.set_empty_message("Nenhum resultado")
        type_text("zzz")
        # When
        names = type_text("tab")
        # Then
        assert len(names) >= 2
        assert "" not in names

    def test_pick_by_activation_sets_current_once(self, searching, type_text, picked):
        # Given
        type_text("tablete 1")
        # When
        activate_first(searching)
        # Then
        assert picked == ["tb2"]
        assert searching.current_key == "tb2"
        assert searching._combo.lineEdit().text() == "Tablete 100g"

    def test_exact_text_on_focus_out_selects_option(self, searching, picked):
        # Given
        searching._combo.lineEdit().setText("Caixa presente")
        # When
        focus_out(searching)
        # Then
        assert searching.current_key == "cx1"
        assert picked == ["cx1"]

    def test_text_of_current_option_does_not_emit_again(self, searching, picked):
        # Given
        searching._combo.lineEdit().setText("Caixa presente")
        focus_out(searching)
        picked.clear()
        # When
        focus_out(searching)
        # Then
        assert picked == []
        assert searching.current_key == "cx1"

    def test_text_of_disabled_option_does_not_select(self, searching):
        # Given
        searching._combo.lineEdit().setText("Tablete desativado")
        # When
        focus_out(searching)
        # Then
        assert searching.current_key is None

    def test_focus_out_with_non_matching_text_clears_current(self, searching, picked):
        # Given
        searching.set_current("tb1")
        picked.clear()
        searching._combo.lineEdit().setText("Bombom tru")
        # When
        focus_out(searching)
        # Then
        assert searching.current_key is None
        assert searching._combo.lineEdit().text() == ""
        assert picked == [None]

    def test_focus_out_with_junk_and_no_current_clears_without_emitting(
        self, searching, picked
    ):
        # Given
        searching._combo.lineEdit().setText("junk")
        # When
        focus_out(searching)
        # Then
        assert searching._combo.lineEdit().text() == ""
        assert picked == []

    def test_set_current_shows_name_in_the_field(self, searching):
        # When
        searching.set_current("tb1")
        # Then
        assert searching._combo.lineEdit().text() == "Mini tabletinho no card"

    def test_arrows_with_popup_closed_do_not_select(
        self, searching, type_text, qtbot, picked
    ):
        # Given
        searching.set_current("tb1")
        picked.clear()
        type_text("tab")
        searching._completer.popup().hide()
        # When
        line = searching._combo.lineEdit()
        qtbot.keyClick(line, Qt.Key.Key_Down)
        qtbot.keyClick(line, Qt.Key.Key_Up)
        # Then
        assert searching.current_key == "tb1"
        assert picked == []
        assert line.text() == "tab"

    def test_arrows_in_popup_keep_typed_text_and_escape_restores_it(
        self, searching, type_text, qtbot, picked
    ):
        # Given
        searching.set_current("tb1")
        picked.clear()
        type_text("tab")
        popup = searching._completer.popup()
        # When
        for _ in range(2):
            qtbot.keyClick(popup, Qt.Key.Key_Down)
        qtbot.keyClick(popup, Qt.Key.Key_Escape)
        # Then
        assert searching._combo.lineEdit().text() == "tab"
        assert searching.current_key == "tb1"
        assert picked == []

    def test_focus_out_after_arrows_without_enter_clears_current(
        self, searching, type_text, qtbot, picked
    ):
        # Given
        type_text("tab")
        # When
        popup = searching._completer.popup()
        for _ in range(2):
            qtbot.keyClick(popup, Qt.Key.Key_Down)
        focus_out(searching)
        # Then
        assert searching.current_key is None
        assert searching._combo.lineEdit().text() == ""
        assert picked == []

    def test_enter_after_arrows_selects_and_emits_once(
        self, searching, type_text, qtbot, picked
    ):
        # Given
        type_text("tablete 1")
        popup = searching._completer.popup()
        # When
        qtbot.keyClick(popup, Qt.Key.Key_Down)
        qtbot.keyClick(popup, Qt.Key.Key_Return)
        # Then
        assert picked == ["tb2"]
        assert searching._combo.lineEdit().text() == "Tablete 100g"

    def test_mouse_click_on_suggestion_selects_and_emits_once(
        self, searching, type_text, qtbot, picked
    ):
        # Given
        type_text("caixa")
        view = searching._completer.popup()
        first = view.visualRect(view.model().index(0, 0)).center()
        # When
        qtbot.mouseClick(view.viewport(), Qt.MouseButton.LeftButton, pos=first)
        # Then
        assert picked == ["cx1"]
        assert searching._combo.lineEdit().text() == "Caixa presente"

    def test_limit_setters_update_properties_and_completer(self, searching):
        # When
        searching.set_browse_max_items(4)
        searching.set_search_max_items(7)
        # Then
        assert searching.browse_max_items == 4
        assert searching.search_max_items == 7
        # When
        searching._show_all_suggestions()
        # Then
        assert searching._completer.maxVisibleItems() == 4

    def test_browse_lists_every_option(self, searching):
        # When
        searching._show_all_suggestions()
        # Then
        assert len(shown(searching)) == len(PRODUCTS)

    def test_set_options_refills_search_model(self, searching):
        # When
        searching.set_options(PRODUCTS[:3])
        # Then
        assert searching._search_model.rowCount() == 3

    def test_set_option_enabled_reaches_search_model(self, searching):
        # When
        searching.set_option_enabled("tb2", False)
        # Then
        assert not searching._search_model.item(1).isEnabled()
        # When
        searching.set_option_enabled("tb2", True)
        # Then
        assert searching._search_model.item(1).isEnabled()

    def test_disabling_search_keeps_current_and_placeholder(self, searching):
        # Given
        searching.set_current("bm1")
        # When
        searching.set_searchable(False)
        # Then
        assert not searching._combo.isEditable()
        assert searching._completer is None
        assert searching.current_key == "bm1"
        assert searching._combo.currentText() == "Bombom trufado"
        assert searching._combo.placeholderText() == "Buscar produto…"

    def test_non_searchable_select_ignores_code(self, make):
        # When
        select = make(PRODUCTS, "Produto", current="tb2")
        # Then
        assert select._combo.itemText(1) == "Tablete 100g"


class TestSelectInputIdentifier:
    def test_identifier_names_field_label_error_and_popup(self, add):
        # When
        field = add(DSSelectInput(STATES, "State", identifier="state"))
        # Then
        assert field.objectName() == "state"
        assert field.findChild(QComboBox, "state.field") is not None
        assert field.findChild(QLabel, "state.label").text() == "State"
        assert field.findChild(QLabel, "state.error") is not None
        assert field.findChild(QListView, "state.popup") is field.popup_view()

    def test_popup_window_is_a_top_level_widget_found_by_name(self, add):
        # Given
        field = add(DSSelectInput(STATES, "State", identifier="state"))
        # When
        window = field.popup_view().window()
        # Then
        assert window in QApplication.topLevelWidgets()
        assert window.objectName() == "state.popup.window"

    def test_open_and_close_popup_toggle_the_list(self, add):
        # Given
        field = add(DSSelectInput(STATES, "State", identifier="state"))
        field.show()
        # When
        field.open_popup()
        opened = field.popup_view().isVisible()
        field.close_popup()
        # Then
        assert opened
        assert not field.popup_view().isVisible()

    def test_list_takes_the_palette_set_before_and_after_it_opens(self, add):
        # Given
        field = add(DSSelectInput(STATES, "State"))
        field.show()
        first, second = QColor("#00ff00"), QColor("#0000ff")
        field.set_palette(replace(DSPalette(), surface=first))
        # When
        field.open_popup()
        opened = field.popup_view().grab().toImage()
        field.set_palette(replace(DSPalette(), surface=second))
        changed = field.popup_view().grab().toImage()
        # Then
        corner = opened.width() - 5, opened.height() - 5
        assert opened.pixelColor(*corner) == first
        assert changed.pixelColor(*corner) == second

    def test_list_has_no_frame_besides_its_own_border(self, add):
        # Given
        field = add(DSSelectInput(STATES, "State"))
        field.show()
        # When
        field.open_popup()
        # Then
        assert field.popup_view().window().frameWidth() == 0

    def test_option_rect_locates_the_option_to_click(self, add, qtbot):
        # Given
        field = add(DSSelectInput(STATES, "State", identifier="state"))
        field.show()
        field.open_popup()
        view = field.popup_view()
        # When
        qtbot.mouseClick(
            view.viewport(),
            Qt.MouseButton.LeftButton,
            pos=field.option_rect("rj").center(),
        )
        # Then
        assert field.current_key == "rj"
        assert view.indexAt(field.option_rect("sp").center()) == field.option_index(
            "sp"
        )

    def test_option_rect_of_an_unknown_key_raises(self, add):
        # Given
        field = add(DSSelectInput(STATES, "State", identifier="state"))
        # When / Then
        with pytest.raises(ValueError):
            field.option_rect("zz")

    def test_searchable_popup_is_named_and_locates_only_listed_options(self, add):
        # Given
        field = add(DSSelectInput(STATES, "State", identifier="state"))
        field.show()
        # When
        field.set_searchable(True)
        field._combo.lineEdit().setFocus()
        field._combo.lineEdit().clear()
        field.open_popup()
        QTest.keyClicks(field._combo.lineEdit(), "rio")
        # Then
        assert field.popup_view().objectName() == "state.popup"
        assert field.option_rect("rj") != QRect()
        assert not field.option_index("sp").isValid()
        assert field.option_rect("sp") == QRect()

    def test_set_identifier_none_clears_the_parts(self, add):
        # Given
        field = add(DSSelectInput(STATES, "State", identifier="state"))
        # When
        field.set_identifier(None)
        # Then
        assert field.findChild(QComboBox, "state.field") is None
        assert field.popup_view().objectName() == ""
