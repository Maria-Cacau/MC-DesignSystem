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
- Leaving for another field, by Tab or mouse, clears text that was not chosen; the list and other windows do not
- Leaving keeps the chosen option among equal names
- Leaving with the whole name typed chooses it, whatever the case and accents
- Search, CTA and footer ignore accents
- Close popup closes the search list
- Browse lists every option
- Set options refills search model
- Set option enabled reaches search model
- Disabling search keeps current and placeholder
- Non searchable select ignores code
- Trailing does not enter the search
- Trailing does not reach the closed field

TestSelectInputFooter:
- No footer by default
- Footer gets the typed text and the number of matches (name, code, any case, disabled, none)
- Footer counts every match beyond the visible limit, typing and browsing
- Footer does not count the row shown when nothing matches, with or without message
- A long footer wraps
- The list grows back once the footer is hidden
- The CTA row stays visible above the footer
- The scrollbar ends above the footer
- The list height follows set options while open, closing when nothing is left to show
- Footer returning none or removed hides it and gives the list its height back
- Footer stays below the rows, which all remain visible up to the limit
- Footer alone keeps the list open when nothing matches
- Footer text is plain text
- Footer follows the palette
- Set options refreshes the footer of an open list
- The list shrinks to keep the footer on the screen, with at least one row
- Set options while typing keeps text, rows, footer and selection, which callbacks already see
- A footer that raises does not lose the typed term
- Options renamed while browsing keep the selection
- Footer changed while the list is open is applied
- Set options does not open a closed list

TestSelectInputCTA:
- CTA label gets the typed text without surrounding spaces
- A CTA never appears with results
- A CTA never appears with empty or blank text
- Spaces around an existing name or code do not offer to create it, in any case
- A term nobody has is still offered with spaces around it
- A CTA replaces the empty message; blank text falls back to the message
- The empty message is not listed with results
- CTA row follows the typed text
- No extra row once there are results again
- Click, Return and Enter emit the stripped text once, close the list, consume the key and keep field and selection
- Picking an option or closing with Escape does not emit
- Removing the CTAs leaves the list without it, also when it is on screen
- An empty label offers nothing, and leaves the message and the footer
- Set options refreshes the CTA of an open list

TestSelectInputManyCTAs:
- Without results every CTA is a visible row, in order
- With results or browsing, only the always shown one comes, after the options, even with no options
- Click emits the key of the row; Enter without highlight skips always shown; arrows choose the CTA
- Triggering or just passing by a CTA while browsing keeps field and selection
- Always shown with a footer adds no empty row
- Always shown keeps the empty message above it
- CTAs changed while open are applied; an empty label hides only its CTA; repeated keys raise

TestSelectInputIcon:
- Chevron is the default icon
- Set icon repaints the field with the new icon
- Click on the icon still opens the list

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

Left out: how each row is painted (test_search.py), pixel looks of the open list (no test, it has
no snapshot) and focus moving to another widget with text typed.
"""

from dataclasses import replace

import pytest
from PyQt6.QtCore import QEvent, QPoint, QRect, Qt
from PyQt6.QtGui import QColor, QFocusEvent, QPalette
from PyQt6.QtTest import QTest
from PyQt6.QtWidgets import (
    QApplication,
    QComboBox,
    QLabel,
    QLineEdit,
    QListView,
    QStyle,
    QStyleOptionSlider,
    QVBoxLayout,
    QWidget,
)

from mc_designsystem.components import DSInputBase, DSOption, DSSelectCTA, DSSelectInput
from mc_designsystem.components.inputs import _drop_icon
from mc_designsystem.components.inputs._internal.search import EMPTY_ROLE
from mc_designsystem.tokens import DSIcon, DSPalette, DSStatusType
from tests.mocks import CallbackRecorderMock, SignalRecorderMock
from tests.support.typing_text import type_into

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
def type_text(searching):
    def type_(text):
        line = searching._combo.lineEdit()
        line.clear()
        line.setFocus()
        type_into(line, text)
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
        select._combo,
        QFocusEvent(QEvent.Type.FocusOut, Qt.FocusReason.TabFocusReason),
    )


def activate_first(select):
    completer = select._completer
    completer.complete()
    index = completer.completionModel().index(0, 0)
    completer.activated[type(index)].emit(index)


STATES = [DSOption("sp", "São Paulo"), DSOption("rj", "Rio")]


MANY = [DSOption(number, f"Item {number:02d}") for number in range(23)]


def echo(text, count):
    return f"[{text}] {count}"


def add_label(text):
    return f"Adicionar <{text}>"


def record_ctas(select):
    recorder = CallbackRecorderMock()
    select.cta_triggered.connect(lambda key, text: recorder((key, text)))
    return recorder


def footer_of(select):
    return select.popup_view().findChild(QLabel)


def row_label(select, row=0):
    return select.popup_view().model().index(row, 0).data(EMPTY_ROLE)


@pytest.fixture
def requested(searching):
    searching.set_ctas([DSSelectCTA("add", add_label)])
    return record_ctas(searching)


@pytest.fixture
def drawn_icons(monkeypatch):
    icons = []
    original = _drop_icon.paint_icon

    def record(painter, rect, icon, size, color):
        icons.append(icon)
        original(painter, rect, icon, size, color)

    monkeypatch.setattr(_drop_icon, "paint_icon", record)
    return icons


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

    @pytest.mark.parametrize("how", ["tab", "mouse"])
    def test_leaving_for_another_field_clears_text_that_was_not_chosen(
        self, searching, type_text, qtbot, how
    ):
        # Given
        other = QLineEdit()
        searching.host.layout().addWidget(other)
        other.show()
        type_text("tab")
        qtbot.keyClick(searching.popup_view(), Qt.Key.Key_Escape)
        # When
        if how == "tab":
            qtbot.keyClick(QApplication.focusWidget(), Qt.Key.Key_Tab)
        else:
            qtbot.mouseClick(other, Qt.MouseButton.LeftButton)
        # Then
        assert other.hasFocus()
        assert searching._combo.lineEdit().text() == ""
        assert searching.current_key is None

    @pytest.mark.parametrize(
        "reason",
        [Qt.FocusReason.PopupFocusReason, Qt.FocusReason.ActiveWindowFocusReason],
    )
    def test_text_survives_the_list_and_another_window(
        self, searching, type_text, reason
    ):
        # Given
        type_text("tab")
        # When
        QApplication.sendEvent(
            searching._combo, QFocusEvent(QEvent.Type.FocusOut, reason)
        )
        # Then
        assert searching._combo.lineEdit().text() == "tab"

    def test_leaving_keeps_the_chosen_one_among_equal_names(self, searching, picked):
        # Given
        searching.set_options([DSOption("a", "Bombom"), DSOption("b", "Bombom")])
        searching.set_current("b")
        picked.clear()
        # When
        focus_out(searching)
        # Then
        assert searching.current_key == "b"
        assert picked == []

    @pytest.mark.parametrize("typed", ["pao", "PÃO", "pão", "Páo"])
    @pytest.mark.parametrize("name", ["Pão de mel", "PAO DE MEL", "Pa\u0303o de mel"])
    def test_search_ignores_accents_on_both_sides(
        self, searching, type_text, name, typed
    ):
        # Given
        searching.set_options([DSOption("p", name), DSOption("x", "Bombom")])
        # When
        names = type_text(typed)
        # Then
        assert names == [name]

    @pytest.mark.parametrize("typed", ["pao ", "Páo "])
    def test_existing_name_with_other_accents_offers_no_cta(
        self, searching, type_text, typed
    ):
        # Given
        searching.set_options([DSOption("p", "Pão de mel")])
        searching.set_ctas([DSSelectCTA("add", add_label)])
        searching.set_footer(echo)
        # When
        names = type_text(typed)
        # Then
        assert names == ["Pão de mel"]
        assert footer_of(searching).text() == f"[{typed}] 1"

    def test_missing_name_with_accents_offers_the_cta(self, searching, type_text):
        # Given
        searching.set_ctas([DSSelectCTA("add", add_label)])
        # When
        type_text("Maçã")
        # Then
        assert row_label(searching) == "Adicionar <Maçã>"

    @pytest.mark.parametrize("typed", ["Pão de mel", "PÃO DE MEL", "pao de mel"])
    @pytest.mark.parametrize("chosen", [None, "p"])
    def test_leaving_with_the_whole_name_typed_chooses_it(
        self, searching, type_text, picked, chosen, typed
    ):
        # Given
        searching.set_options([DSOption("x", "Bombom"), DSOption("p", "Pão de mel")])
        searching.set_current(chosen)
        picked.clear()
        type_text(typed)
        # When
        focus_out(searching)
        # Then
        assert searching.current_key == "p"
        assert searching._combo.lineEdit().text() == "Pão de mel"
        assert picked == ([] if chosen else ["p"])

    @pytest.mark.parametrize(
        ("typed", "chosen", "expected"),
        [
            ("Cocó", "a", "b"),
            ("Coco", "b", "a"),
            ("COCO", "b", "b"),
            ("COCO", None, "a"),
        ],
        ids=["same-spelling", "same-spelling-first", "chosen", "first"],
    )
    def test_leaving_with_names_that_differ_only_in_accents(
        self, searching, type_text, typed, chosen, expected
    ):
        # Given
        searching.set_options([DSOption("a", "Coco"), DSOption("b", "Cocó")])
        searching.set_current(chosen)
        type_text(typed)
        # When
        focus_out(searching)
        # Then
        assert searching.current_key == expected

    def test_tab_with_the_list_open_leaves_the_field(self, searching, type_text, qtbot):
        # Given
        other = QLineEdit()
        searching.host.layout().addWidget(other)
        other.show()
        type_text("tab")
        # Sem gerenciador de janelas, a lista fica com a ativação que seria da janela.
        searching.host.activateWindow()
        # When
        qtbot.keyClick(searching.popup_view(), Qt.Key.Key_Tab)
        # Then
        assert other.hasFocus()
        assert not searching.popup_view().isVisible()
        assert searching._combo.lineEdit().text() == ""

    def test_close_popup_closes_the_search_list(self, searching, type_text):
        # Given
        type_text("tab")
        assert searching.popup_view().isVisible()
        # When
        searching.close_popup()
        # Then
        assert not searching.popup_view().isVisible()
        assert searching._combo.lineEdit().text() == "tab"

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

    def test_trailing_does_not_enter_the_search(self, searching, type_text):
        # Given
        searching.set_options([DSOption("a", "Tablete", trailing="R$ 12,50")])
        # When / Then
        assert type_text("12,50") == []

    def test_trailing_does_not_reach_the_closed_field(self, make):
        # When
        select = make([DSOption("a", "Tablete", trailing="R$ 12,50")], current="a")
        # Then
        assert select._combo.currentText() == "Tablete"


class TestSelectInputFooter:
    def test_no_footer_by_default(self, searching, type_text):
        # When
        type_text("tab")
        # Then
        assert not footer_of(searching).isVisible()

    @pytest.mark.parametrize(
        ("typed", "expected"),
        [
            ("trufado", "[trufado] 1"),
            ("tab", "[tab] 3"),
            ("TaB", "[TaB] 3"),
            ("tb0", "[tb0] 3"),
            (" trufado", "[ trufado] 1"),
            ("zzz", "[zzz] 0"),
        ],
    )
    def test_footer_gets_typed_text_and_number_of_matches(
        self, searching, type_text, typed, expected
    ):
        # Given
        searching.set_footer(echo)
        # When
        type_text(typed)
        # Then
        assert footer_of(searching).isVisible()
        assert footer_of(searching).text() == expected

    def test_footer_counts_matches_beyond_the_search_limit(self, searching, type_text):
        # Given
        searching.set_options(MANY)
        searching.set_search_max_items(4)
        searching.set_footer(echo)
        # When
        type_text("item")
        # Then
        assert footer_of(searching).text() == "[item] 23"

    def test_footer_counts_every_option_when_browsing(self, searching):
        # Given
        searching.set_options(MANY)
        searching.set_browse_max_items(4)
        searching.set_footer(echo)
        # When
        searching.open_popup()
        # Then
        assert footer_of(searching).text() == "[] 23"

    @pytest.mark.parametrize("message", [None, "Nada"])
    def test_footer_does_not_count_the_no_match_row(
        self, searching, type_text, qtbot, message
    ):
        # Given
        searching.set_empty_message(message)
        searching.set_footer(echo)
        type_text("zzz")
        # When
        qtbot.keyClick(searching._combo.lineEdit(), Qt.Key.Key_Backspace)
        # Then
        assert footer_of(searching).text() == "[zz] 0"

    def test_footer_returning_none_hides_it(self, searching, type_text):
        # Given
        searching.set_footer(lambda text, count: "Muitos" if count > 1 else None)
        type_text("tab")
        # When
        type_text("trufado")
        # Then
        assert not footer_of(searching).isVisible()

    @pytest.mark.parametrize("footer", [None, lambda text, count: None])
    def test_removed_footer_gives_the_list_its_height_back(
        self, searching, type_text, footer
    ):
        # Given
        type_text("tab")
        plain = searching.popup_view().height()
        searching.set_footer(echo)
        type_text("tab")
        searching.set_footer(footer)
        # When
        type_text("tab")
        # Then
        assert not footer_of(searching).isVisible()
        assert searching.popup_view().height() == plain
        assert searching.popup_view().viewport().height() == plain - 2

    @pytest.mark.parametrize(("limit", "visible"), [(15, 3), (2, 2)])
    def test_footer_stays_below_the_visible_rows(
        self, searching, type_text, limit, visible
    ):
        # Given
        searching.set_search_max_items(limit)
        searching.set_footer(echo)
        # When
        type_text("tab")
        # Then
        popup = searching.popup_view()
        row = popup.sizeHintForRow(0)
        footer = footer_of(searching)
        assert visible * row <= popup.viewport().height() < (visible + 1) * row
        assert popup.viewport().geometry().bottom() < footer.geometry().top()
        assert footer.geometry().bottom() == popup.height() - popup.frameWidth() - 1

    def test_footer_does_not_scroll_with_the_rows(self, searching, type_text):
        # Given
        searching.set_options(MANY)
        searching.set_search_max_items(4)
        searching.set_footer(echo)
        type_text("item")
        before = footer_of(searching).geometry()
        # When
        searching.popup_view().scrollToBottom()
        # Then
        assert footer_of(searching).geometry() == before
        assert footer_of(searching).isVisible()

    def test_footer_alone_keeps_the_list_open_without_matches(
        self, searching, type_text
    ):
        # Given
        searching.set_footer(echo)
        # When
        type_text("zzz")
        # Then
        popup = searching.popup_view()
        assert popup.isVisible()
        assert popup.sizeHintForRow(0) == 0
        assert popup.height() == footer_of(searching).height() + 2 * popup.frameWidth()

    def test_footer_text_is_plain_text(self, searching, type_text):
        # Given
        searching.set_footer(echo)
        # When
        type_text("<b>")
        # Then
        assert footer_of(searching).textFormat() == Qt.TextFormat.PlainText

    def test_footer_follows_the_palette(self, searching, type_text):
        # Given
        searching.set_footer(echo)
        # When
        searching.set_palette(replace(searching.palette, text_muted=QColor("#123456")))
        type_text("tab")
        # Then
        color = footer_of(searching).palette().color(QPalette.ColorRole.WindowText)
        assert color.name() == "#123456"

    def test_long_footer_wraps(self, searching, type_text):
        # Given
        searching.set_footer(lambda text, count: "curto")
        type_text("tab")
        single = footer_of(searching).height()
        searching.set_footer(lambda text, count: "muitas palavras " * 20)
        # When
        type_text("tab")
        # Then
        assert footer_of(searching).height() > 2 * single

    def test_list_grows_back_once_the_footer_is_hidden(self, searching, type_text):
        # Given
        searching.set_footer(lambda text, count: "x" if count <= 1 else None)
        type_text("trufado")
        # When
        type_text("tab")
        # Then
        popup = searching.popup_view()
        for row in range(3):
            rect = popup.visualRect(popup.model().index(row, 0))
            assert popup.viewport().rect().contains(rect)

    def test_cta_row_stays_visible_above_the_footer(self, searching, type_text):
        # Given
        searching.set_footer(echo)
        searching.set_ctas([DSSelectCTA("add", add_label)])
        # When
        type_text("zzz")
        # Then
        popup = searching.popup_view()
        rect = popup.visualRect(popup.model().index(0, 0))
        assert rect.height() > 0
        assert popup.viewport().rect().contains(rect)

    def test_scrollbar_ends_above_the_footer(self, searching, type_text):
        # Given
        searching.set_options(MANY)
        searching.set_search_max_items(4)
        searching.set_footer(echo)
        type_text("item")
        popup = searching.popup_view()
        # When
        popup.scrollToBottom()
        # Then
        bar = popup.verticalScrollBar()
        option = QStyleOptionSlider()
        bar.initStyleOption(option)
        handle = bar.style().subControlRect(
            QStyle.ComplexControl.CC_ScrollBar,
            option,
            QStyle.SubControl.SC_ScrollBarSlider,
            bar,
        )
        assert bar.isVisible()
        assert bar.mapTo(popup, handle.bottomLeft()).y() < footer_of(searching).y()

    @pytest.mark.parametrize("footer", [None, echo])
    @pytest.mark.parametrize(("before", "after"), [(6, 1), (1, 3)])
    def test_list_height_follows_set_options_while_open(
        self, searching, type_text, footer, before, after
    ):
        # Given
        searching.set_options(MANY[:before])
        searching.set_footer(footer)
        type_text("item")
        # When
        searching.set_options(MANY[:after])
        # Then
        popup = searching.popup_view()
        row = popup.sizeHintForRow(0)
        assert after * row <= popup.viewport().height() < (after + 1) * row

    def test_set_options_without_any_match_closes_the_open_list(
        self, searching, type_text
    ):
        # Given
        type_text("tab")
        # When
        searching.set_options([DSOption("z", "Bombom")])
        # Then
        assert not searching.popup_view().isVisible()

    def test_set_options_refreshes_the_footer_of_an_open_list(
        self, searching, type_text
    ):
        # Given
        searching.set_footer(echo)
        type_text("tab")
        # When
        searching.set_options(PRODUCTS[:2])
        # Then
        assert searching.popup_view().isVisible()
        assert footer_of(searching).text() == "[tab] 2"
        assert shown(searching) == ["Mini tabletinho no card", "Tablete 100g"]

    @pytest.mark.parametrize("room", [150, 20])
    def test_footer_stays_on_the_screen_when_the_list_does_not_fit(
        self, searching, type_text, qtbot, room
    ):
        # Given
        screen = searching.screen().availableGeometry()
        searching.set_options(MANY)
        searching.set_footer(echo)
        host = searching.host
        bottom = searching.mapTo(host, searching.rect().bottomLeft()).y()
        host.move(host.x(), screen.bottom() - bottom - room)
        # When
        type_text("item")
        # Then
        popup = searching.popup_view()
        footer = footer_of(searching)
        row = searching.option_rect(0).height()
        assert popup.viewport().height() >= row
        assert popup.viewport().geometry().bottom() < footer.geometry().top()
        if room == 150:
            end = footer.mapToGlobal(footer.rect().bottomLeft()).y()
            assert end <= screen.bottom()
            # When
            popup.scrollToBottom()
            # Then
            last = popup.model().index(popup.model().rowCount() - 1, 0)
            assert popup.viewport().rect().contains(popup.visualRect(last))

    @pytest.mark.parametrize(
        ("typed", "rows"),
        [("tab", None), ("zzz", ["Adicionar <zzz>"])],
    )
    def test_set_options_while_typing_keeps_the_text_the_list_and_the_selection(
        self, searching, type_text, picked, requested, typed, rows
    ):
        # Given
        searching.set_current("bm1")
        seen = []

        def spy(text, count):
            seen.append(searching.current_key)
            return echo(text, count)

        searching.set_footer(spy)
        names = type_text(typed)
        total = footer_of(searching).text()
        seen.clear()
        # When
        searching.set_options(PRODUCTS)
        # Then
        assert searching._combo.lineEdit().text() == typed
        assert shown(searching) == names
        assert footer_of(searching).text() == total
        if rows is not None:
            assert [row_label(searching)] == rows
        assert searching.current_key == "bm1"
        assert set(seen) == {"bm1"}
        assert picked == ["bm1"]

    def test_footer_that_raises_on_set_options_does_not_lose_the_typed_term(
        self, searching, type_text
    ):
        # Given
        searching.set_current("bm1")
        names = type_text("tab")

        def fail(text, count):
            raise RuntimeError("footer")

        searching._footer = fail
        # When
        with pytest.raises(RuntimeError, match="footer"):
            searching.set_options(PRODUCTS)
        searching.set_footer(echo)
        # Then
        assert shown(searching) == names
        assert footer_of(searching).text().startswith("[tab]")

    def test_options_renamed_while_browsing_keep_the_selection(self, searching, picked):
        # Given
        searching.set_current("bm1")
        searching.open_popup()
        # When
        searching.set_options([DSOption("bm1", "Novo nome"), DSOption("x", "Outro")])
        # Then
        assert searching._combo.lineEdit().text() == "Novo nome"
        assert shown(searching) == ["Novo nome", "Outro"]
        # When
        focus_out(searching)
        # Then
        assert searching.current_key == "bm1"
        assert picked == ["bm1"]

    def test_footer_changed_while_the_list_is_open_is_applied(
        self, searching, type_text
    ):
        # Given
        type_text("tab")
        # When
        searching.set_footer(echo)
        # Then
        assert footer_of(searching).isVisible()
        # When
        searching.set_footer(None)
        # Then
        assert not footer_of(searching).isVisible()

    def test_set_options_does_not_open_a_closed_list(self, searching):
        # Given
        searching.set_footer(echo)
        # When
        searching.set_options(PRODUCTS[:2])
        # Then
        assert not searching.popup_view().isVisible()


class TestSelectInputCTA:
    @pytest.mark.parametrize(
        ("typed", "expected"),
        [
            ("zzz", "Adicionar <zzz>"),
            ("  Ovo de colher  ", "Adicionar <Ovo de colher>"),
        ],
    )
    def test_label_gets_the_stripped_typed_text(
        self, searching, type_text, requested, typed, expected
    ):
        # When
        type_text(typed)
        # Then
        assert searching.popup_view().isVisible()
        assert len(shown(searching)) == 1
        assert row_label(searching) == expected
        index = searching.popup_view().model().index(0, 0)
        assert index.flags() & Qt.ItemFlag.ItemIsEnabled

    @pytest.mark.parametrize(
        ("typed", "names"),
        [
            ("trufado", ["Bombom trufado"]),
            ("cx01", ["Caixa presente"]),
            ("desativado", ["Tablete desativado"]),
        ],
    )
    def test_cta_never_appears_with_results(self, type_text, requested, typed, names):
        # When / Then
        assert type_text(typed) == names

    @pytest.mark.parametrize("typed", ["trufado ", "  trufado", " TRUFADO ", "  cx01"])
    def test_spaces_around_an_existing_term_do_not_offer_it(
        self, searching, type_text, requested, qtbot, typed
    ):
        # Given
        searching.set_empty_message("Nada")
        type_text(typed)
        # When
        qtbot.keyClick(searching.popup_view(), Qt.Key.Key_Return)
        # Then
        assert row_label(searching) == "Nada"
        assert requested == []

    def test_cta_never_appears_with_blank_text(self, type_text, requested):
        # When / Then
        assert type_text("     ") == []

    def test_cta_never_appears_with_empty_text(self, searching, requested):
        # Given
        searching.set_options([])
        # When
        searching.open_popup()
        # Then
        assert shown(searching) == []

    def test_cta_replaces_the_empty_message(self, searching, type_text, requested):
        # Given
        searching.set_empty_message("Nada")
        # When
        type_text("zzz")
        # Then
        assert shown(searching) == [None]
        assert row_label(searching) == "Adicionar <zzz>"

    def test_blank_text_falls_back_to_the_empty_message(
        self, searching, type_text, requested, qtbot
    ):
        # Given
        searching.set_empty_message("Nada")
        type_text("     ")
        # When
        qtbot.keyClick(searching.popup_view(), Qt.Key.Key_Return)
        # Then
        assert row_label(searching) == "Nada"
        assert requested == []

    def test_cta_row_follows_the_typed_text(
        self, searching, type_text, requested, qtbot
    ):
        # Given
        type_text("zzz")
        # When
        qtbot.keyClick(searching._combo.lineEdit(), Qt.Key.Key_Backspace)
        # Then
        assert shown(searching) == [None]
        assert row_label(searching) == "Adicionar <zz>"

    @pytest.mark.parametrize(
        ("setter", "value"),
        [("set_empty_message", "Nada"), ("set_ctas", [DSSelectCTA("add", add_label)])],
    )
    def test_no_extra_row_once_there_are_results_again(
        self, searching, type_text, qtbot, setter, value
    ):
        # Given
        getattr(searching, setter)(value)
        type_text("trufadoz")
        # When
        qtbot.keyClick(searching._combo.lineEdit(), Qt.Key.Key_Backspace)
        # Then
        assert shown(searching) == ["Bombom trufado"]

    def test_empty_message_is_not_listed_with_results(self, searching, type_text):
        # Given
        searching.set_empty_message("Nada")
        # When
        names = type_text("tab")
        # Then
        assert names == [
            "Mini tabletinho no card",
            "Tablete 100g",
            "Tablete desativado",
        ]

    @pytest.mark.parametrize("how", ["click", Qt.Key.Key_Return, Qt.Key.Key_Enter])
    @pytest.mark.parametrize(
        ("typed", "text"), [("zzz", "zzz"), ("  Ovo de colher ", "Ovo de colher")]
    )
    def test_triggering_emits_the_stripped_text_once(
        self, searching, type_text, requested, qtbot, how, typed, text
    ):
        # Given
        searching.set_current("tb1")
        picked = SignalRecorderMock(searching.current_changed)
        type_text(typed)
        popup = searching.popup_view()
        returned = []
        searching._combo.lineEdit().returnPressed.connect(lambda: returned.append(1))
        # When
        if how == "click":
            row = popup.visualRect(popup.model().index(0, 0)).center()
            qtbot.mouseClick(popup.viewport(), Qt.MouseButton.LeftButton, pos=row)
        else:
            qtbot.keyClick(popup, how)
        # Then
        assert requested == [("add", text)]
        assert returned == []
        assert not popup.isVisible()
        assert searching._combo.lineEdit().text() == typed
        assert searching.current_key == "tb1"
        assert picked == []

    def test_clicking_an_option_does_not_emit(
        self, searching, type_text, requested, qtbot
    ):
        # Given
        type_text("trufado")
        popup = searching.popup_view()
        # When
        row = popup.visualRect(popup.model().index(0, 0)).center()
        qtbot.mouseClick(popup.viewport(), Qt.MouseButton.LeftButton, pos=row)
        # Then
        assert searching.current_key == "bm1"
        assert requested == []

    def test_escape_on_the_cta_does_not_emit(
        self, searching, type_text, requested, qtbot
    ):
        # Given
        type_text("zzz")
        # When
        qtbot.keyClick(searching.popup_view(), Qt.Key.Key_Escape)
        # Then
        assert not searching.popup_view().isVisible()
        assert requested == []

    def test_removed_cta_leaves_the_list_without_it(
        self, searching, type_text, requested, qtbot
    ):
        # Given
        type_text("zzz")
        # When
        searching.set_ctas([])
        names = type_text("yyy")
        qtbot.keyClick(searching._combo.lineEdit(), Qt.Key.Key_Return)
        # Then
        assert names == []
        assert requested == []

    def test_cta_removed_while_shown_is_no_longer_offered(
        self, searching, type_text, requested, qtbot
    ):
        # Given
        type_text("zzz")
        popup = searching.popup_view()
        # When
        searching.set_ctas([])
        qtbot.keyClick(popup, Qt.Key.Key_Return)
        # Then
        assert not popup.isVisible()
        assert requested == []

    @pytest.mark.parametrize("label", ["", None])
    def test_empty_label_leaves_the_message_and_the_footer(
        self, searching, type_text, label
    ):
        # Given
        searching.set_ctas([DSSelectCTA("add", lambda text: label)])
        searching.set_footer(echo)
        # When
        type_text("zzz")
        # Then
        assert searching.popup_view().isVisible()
        assert footer_of(searching).text() == "[zzz] 0"
        # When
        searching.set_empty_message("Nada")
        type_text("yyy")
        # Then
        assert row_label(searching) == "Nada"

    def test_empty_label_offers_nothing(self, searching, type_text, qtbot):
        # Given
        searching.set_ctas([DSSelectCTA("add", lambda text: "")])
        requested = record_ctas(searching)
        # When
        names = type_text("zzz")
        qtbot.keyClick(searching._combo.lineEdit(), Qt.Key.Key_Return)
        # Then
        assert names == []
        assert requested == []

    def test_set_options_removes_the_cta_once_there_is_a_match(
        self, searching, type_text, requested
    ):
        # Given
        type_text("zzz")
        # When
        searching.set_options([DSOption("z", "zzz novo")])
        # Then
        assert shown(searching) == ["zzz novo"]

    def test_set_options_brings_the_cta_when_the_match_goes_away(
        self, searching, type_text, requested
    ):
        # Given
        type_text("trufado")
        # When
        searching.set_options(PRODUCTS[:2])
        # Then
        assert shown(searching) == [None]
        assert row_label(searching) == "Adicionar <trufado>"


class TestSelectInputManyCTAs:
    """Order: "add" and "ask" only without results, "catalog" always."""

    @pytest.fixture
    def pressed(self, searching):
        searching.set_ctas(
            [
                DSSelectCTA("catalog", "Ver catálogo", always_shown=True),
                DSSelectCTA("add", add_label),
                DSSelectCTA("ask", "Pedir ajuda"),
            ]
        )
        return record_ctas(searching)

    @staticmethod
    def rows(select):
        model = select.popup_view().model()
        return [
            model.index(row, 0).data(EMPTY_ROLE)
            or model.index(row, 0).data(Qt.ItemDataRole.DisplayRole)
            for row in range(model.rowCount())
        ]

    @staticmethod
    def click(select, qtbot, row):
        popup = select.popup_view()
        center = popup.visualRect(popup.model().index(row, 0)).center()
        qtbot.mouseClick(popup.viewport(), Qt.MouseButton.LeftButton, pos=center)

    def test_every_cta_is_a_visible_row_without_results(
        self, searching, type_text, pressed
    ):
        # When
        type_text("zzz")
        # Then
        assert self.rows(searching) == [
            "Ver catálogo",
            "Adicionar <zzz>",
            "Pedir ajuda",
        ]
        popup = searching.popup_view()
        for row in range(3):
            rect = popup.visualRect(popup.model().index(row, 0))
            assert popup.viewport().rect().contains(rect)

    def test_only_always_shown_comes_after_the_results(
        self, searching, type_text, pressed
    ):
        # When
        type_text("trufado")
        # Then
        assert self.rows(searching) == ["Bombom trufado", "Ver catálogo"]
        # When
        searching.popup_view().hide()
        searching._combo.lineEdit().clear()
        searching.open_popup()
        # Then
        assert self.rows(searching)[-1] == "Ver catálogo"
        assert len(self.rows(searching)) == len(PRODUCTS) + 1

    def test_always_shown_opens_the_list_without_options(self, searching, pressed):
        # Given
        searching.set_options([])
        # When
        searching.open_popup()
        # Then
        assert searching.popup_view().isVisible()
        assert self.rows(searching) == ["Ver catálogo"]

    @pytest.mark.parametrize("row", [0, 1, 2])
    def test_click_emits_the_key_of_the_row(
        self, searching, type_text, pressed, qtbot, row
    ):
        # Given
        type_text("zzz")
        # When
        self.click(searching, qtbot, row)
        # Then
        assert pressed == [(["catalog", "add", "ask"][row], "zzz")]
        assert searching._combo.lineEdit().text() == "zzz"

    def test_enter_without_highlight_skips_always_shown(
        self, searching, type_text, pressed, qtbot
    ):
        # Given
        type_text("zzz")
        # When
        qtbot.keyClick(searching.popup_view(), Qt.Key.Key_Return)
        # Then
        assert pressed == [("add", "zzz")]

    @pytest.mark.parametrize(("downs", "key"), [(1, "catalog"), (2, "add"), (3, "ask")])
    def test_arrows_choose_the_cta_that_enter_triggers(
        self, searching, type_text, pressed, qtbot, downs, key
    ):
        # Given
        type_text("zzz")
        popup = searching.popup_view()
        # When
        for _ in range(downs):
            qtbot.keyClick(popup, Qt.Key.Key_Down)
        # Then
        assert searching._combo.lineEdit().text() == "zzz"
        # When
        qtbot.keyClick(popup, Qt.Key.Key_Return)
        # Then
        assert pressed == [(key, "zzz")]

    def test_enter_never_triggers_always_shown_on_its_own(
        self, searching, type_text, qtbot
    ):
        # Given
        searching.set_ctas([DSSelectCTA("catalog", "Ver", always_shown=True)])
        pressed = record_ctas(searching)
        type_text("zzz")
        # When
        qtbot.keyClick(searching.popup_view(), Qt.Key.Key_Return)
        # Then
        assert pressed == []

    @pytest.mark.parametrize("how", ["click", "enter"])
    def test_cta_while_browsing_keeps_the_selection(
        self, searching, pressed, qtbot, how
    ):
        # Given
        searching.set_current("bm1")
        picked = SignalRecorderMock(searching.current_changed)
        searching.open_popup()
        popup = searching.popup_view()
        last = popup.model().rowCount() - 1
        # When
        if how == "click":
            self.click(searching, qtbot, last)
        else:
            qtbot.keyClick(popup, Qt.Key.Key_Up)
            qtbot.keyClick(popup, Qt.Key.Key_Return)
        # Then
        assert pressed == [("catalog", "")]
        assert searching._combo.lineEdit().text() == "Bombom trufado"
        assert searching.current_key == "bm1"
        assert picked == []

    @pytest.mark.parametrize("refresh", [False, True])
    def test_passing_by_a_cta_while_browsing_keeps_the_field(
        self, searching, pressed, qtbot, refresh
    ):
        # Given
        searching.set_current("bm1")
        picked = SignalRecorderMock(searching.current_changed)
        line = searching._combo.lineEdit()
        # The field only listens to the highlighted row after a real focus in.
        line.clearFocus()
        line.setFocus()
        searching.open_popup()
        popup = searching.popup_view()
        # When
        qtbot.keyClick(popup, Qt.Key.Key_Up)
        # Then
        assert popup.currentIndex().data(EMPTY_ROLE) == "Ver catálogo"
        assert line.text() == "Bombom trufado"
        # When
        if refresh:
            searching.set_footer(echo)
        qtbot.keyClick(popup, Qt.Key.Key_Escape)
        focus_out(searching)
        # Then
        assert line.text() == "Bombom trufado"
        assert searching.current_key == "bm1"
        assert picked == []

    def test_always_shown_and_footer_need_no_extra_row(self, searching, type_text):
        # Given
        searching.set_footer(echo)
        searching.set_ctas([DSSelectCTA("catalog", "Ver", always_shown=True)])
        # When
        type_text("zzz")
        # Then
        assert searching.popup_view().model().rowCount() == 1
        assert self.rows(searching) == ["Ver"]

    def test_always_shown_keeps_the_empty_message_above_it(self, searching, type_text):
        # Given
        searching.set_empty_message("Nada")
        searching.set_ctas([DSSelectCTA("catalog", "Ver", always_shown=True)])
        # When
        type_text("zzz")
        # Then
        assert self.rows(searching) == ["Nada", "Ver"]

    def test_ctas_changed_while_the_list_is_open(self, searching, type_text, pressed):
        # Given
        type_text("zzz")
        # When
        searching.set_ctas(searching.ctas[1:2])
        # Then
        assert [cta.key for cta in searching.ctas] == ["add"]
        assert self.rows(searching) == ["Adicionar <zzz>"]

    def test_empty_label_hides_only_its_cta(self, searching, type_text):
        # Given
        searching.set_ctas(
            [DSSelectCTA("a", lambda text: None), DSSelectCTA("b", "Pedir ajuda")]
        )
        # When
        type_text("zzz")
        # Then
        assert self.rows(searching) == ["Pedir ajuda"]

    def test_repeated_keys_raise_and_keep_the_previous_ctas(self, searching, pressed):
        # Given
        before = searching.ctas
        # When
        with pytest.raises(ValueError, match="Duplicate CTA keys"):
            searching.set_ctas([DSSelectCTA("a", "A"), DSSelectCTA("a", "B")])
        # Then
        assert searching.ctas == before

    def test_ctas_set_before_the_search_mode_are_used(self, search_host, qtbot):
        # Given
        search_host.set_ctas([DSSelectCTA("a", "A", always_shown=True)])
        # When
        search_host.set_searchable(True)
        search_host.open_popup()
        # Then
        assert self.rows(search_host)[-1] == "A"
        search_host.popup_view().hide()


class TestSelectInputIcon:
    def test_chevron_is_the_default_icon(self, make, drawn_icons):
        # Given
        select = make()
        # When
        select.grab()
        # Then
        assert drawn_icons == [DSIcon.CHEVRON_DOWN]

    @pytest.mark.parametrize("icon", [DSIcon.SEARCH, DSIcon.PLUS])
    def test_set_icon_repaints_the_field(self, make, qtbot, drawn_icons, icon):
        # Given
        select = make()
        with qtbot.waitExposed(select):
            select.show()
        QApplication.processEvents()
        drawn_icons.clear()
        # When
        select.set_icon(icon)
        # Then
        qtbot.waitUntil(lambda: icon in drawn_icons, timeout=500)
        assert set(drawn_icons) == {icon}

    @pytest.mark.parametrize("searchable", [False, True])
    def test_click_on_the_icon_opens_the_list(self, search_host, qtbot, searchable):
        # Given
        search_host.set_searchable(searchable)
        search_host.set_icon(DSIcon.SEARCH)
        combo = search_host.findChild(QComboBox)
        # When
        qtbot.mouseClick(
            combo,
            Qt.MouseButton.LeftButton,
            pos=QPoint(combo.width() - 10, combo.height() // 2),
        )
        opened = search_host.popup_view().isVisible()
        search_host.close_popup()
        search_host.popup_view().hide()
        # Then
        assert opened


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
