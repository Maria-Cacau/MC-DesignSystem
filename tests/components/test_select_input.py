import pytest
from PyQt6.QtCore import QEvent, Qt
from PyQt6.QtGui import QFocusEvent
from PyQt6.QtWidgets import QApplication, QVBoxLayout, QWidget

from mc_designsystem.components import DSInputBase, DSOption, DSSelectInput
from mc_designsystem.tokens import DSStatusType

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
    values = []
    select.current_changed.connect(values.append)
    return values


def test_is_input_base(select):
    assert isinstance(select, DSInputBase)


def test_empty_select_shows_placeholder(select):
    assert select.current_key is None
    assert select._combo.placeholderText() == "— Selecione —"
    assert select._combo.currentIndex() == -1
    assert select._combo.count() == 3


def test_placeholder_is_not_an_item(select):
    assert all(
        select._combo.itemText(row) != "— Selecione —"
        for row in range(select._combo.count())
    )


def test_custom_placeholder(make):
    assert make(placeholder="Escolha")._combo.placeholderText() == "Escolha"


def test_duplicate_keys_in_constructor(qtbot):
    with pytest.raises(ValueError):
        DSSelectInput([DSOption("a", "x"), DSOption("a", "y")])


def test_duplicate_keys_in_set_options_keep_previous_options(select):
    with pytest.raises(ValueError):
        select.set_options([DSOption(1, "x"), DSOption(1, "y")])
    assert select._combo.count() == 3


def test_initial_current(make):
    select = make(current=2)
    assert select.current_key == 2
    assert select._combo.currentText() == "Two"


def test_unknown_initial_current_raises(qtbot):
    with pytest.raises(ValueError):
        DSSelectInput(OPTIONS, current="zz")


def test_set_current_emits_key_including_non_string(select, emitted):
    select.set_current("a")
    select.set_current(2)
    assert emitted == ["a", 2]
    assert select.current_key == 2


def test_set_current_to_same_key_does_not_emit(select, emitted):
    select.set_current(2)
    select.set_current(2)
    assert emitted == [2]


def test_set_current_unknown_key_raises(select):
    with pytest.raises(ValueError):
        select.set_current("nope")


def test_set_current_none_emits_none(select, emitted):
    select.set_current("a")
    select.set_current(None)
    assert emitted[-1] is None
    assert select.current_key is None


def test_set_options_keeps_current_when_still_present(select, emitted):
    select.set_current("a")
    emitted.clear()
    select.set_options([DSOption("x", "X"), DSOption("a", "A2")])
    assert select.current_key == "a"
    assert select._combo.currentText() == "A2"
    assert emitted == []


def test_set_options_emits_none_when_current_disappears(select, emitted):
    select.set_current("a")
    emitted.clear()
    select.set_options([DSOption("x", "X")])
    assert select.current_key is None
    assert emitted == [None]


def test_set_options_without_keep_current_resets(select, emitted):
    select.set_current("a")
    emitted.clear()
    select.set_options(OPTIONS, keep_current=False)
    assert select.current_key is None
    assert emitted == [None]


def test_set_option_enabled_toggles_item(select):
    select.set_option_enabled("a", False)
    assert not select._model.item(0).isEnabled()
    select.set_option_enabled("a", True)
    assert select._model.item(0).isEnabled()


def test_option_disabled_by_data_is_disabled_item(select):
    assert not select._model.item(2).isEnabled()


def test_set_option_enabled_unknown_key_raises(select):
    with pytest.raises(ValueError):
        select.set_option_enabled("q", True)


def test_base_features(make):
    select = make(label="L", required=True)
    select.show()
    select.set_status(DSStatusType.ERROR, "msg")
    assert select._message.text() == "msg"
    assert not select._message.isHidden()
    assert not select._mark.isHidden()
    assert select._label.text() == "L"
    assert select._frame.height() == 34
    select.set_enabled(False)
    assert not select.isEnabled()
    select.set_enabled(True)
    assert select.isEnabled()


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
    return search_host


@pytest.fixture
def picked(searching):
    values = []
    searching.current_changed.connect(values.append)
    return values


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


def test_search_defaults(search_host):
    assert not search_host.searchable
    assert not search_host._combo.isEditable()
    assert search_host.browse_max_items == 10
    assert search_host.search_max_items == 15
    assert search_host.empty_message is None


def test_code_defaults_to_none():
    assert DSOption("a", "A").code is None


def test_enabling_search_makes_combo_editable_with_placeholder(searching):
    line = searching._combo.lineEdit()
    assert searching.searchable
    assert searching._combo.isEditable()
    assert line.placeholderText() == "Buscar produto…"


def test_completer_matches_contains_case_insensitive(searching):
    completer = searching._completer
    assert completer.filterMode() == Qt.MatchFlag.MatchContains
    assert completer.caseSensitivity() == Qt.CaseSensitivity.CaseInsensitive


def test_filter_by_name_matches_inside_words(type_text):
    names = type_text("tab")
    assert "Mini tabletinho no card" in names
    assert "Tablete 100g" in names
    assert "Bombom trufado" not in names


def test_filter_by_code(type_text):
    assert type_text("TB02") == ["Tablete 100g"]


def test_filter_by_code_is_case_insensitive(type_text):
    names = type_text("tb0")
    assert "Mini tabletinho no card" in names
    assert "Bombom trufado" not in names


def test_filter_by_name_only(type_text):
    assert type_text("trufado") == ["Bombom trufado"]


def test_max_visible_items_while_typing_uses_search_limit(searching, type_text):
    type_text("trufado")
    assert searching._completer.maxVisibleItems() == 15


def test_no_match_shows_nothing_by_default(type_text):
    assert type_text("zzz") == []


def test_no_match_shows_disabled_message_row(searching, type_text):
    searching.set_empty_message("Nenhum resultado")
    assert len(type_text("zzz")) == 1
    index = searching._completer.completionModel().index(0, 0)
    assert not index.flags() & Qt.ItemFlag.ItemIsEnabled
    assert index.data(Qt.ItemDataRole.UserRole + 3) == "Nenhum resultado"


def test_message_row_disappears_when_there_is_a_match(searching, type_text):
    searching.set_empty_message("Nenhum resultado")
    type_text("zzz")
    names = type_text("tab")
    assert len(names) >= 2
    assert "" not in names


def activate_first(select):
    completer = select._completer
    completer.complete()
    index = completer.completionModel().index(0, 0)
    completer.activated[type(index)].emit(index)


def test_pick_by_activation_sets_current_once(searching, type_text, picked):
    type_text("tablete 1")
    activate_first(searching)
    assert picked == ["tb2"]
    assert searching.current_key == "tb2"
    assert searching._combo.lineEdit().text() == "Tablete 100g"


def test_exact_text_on_focus_out_selects_option(searching, picked):
    searching._combo.lineEdit().setText("Caixa presente")
    focus_out(searching)
    assert searching.current_key == "cx1"
    assert picked == ["cx1"]


def test_text_of_current_option_does_not_emit_again(searching, picked):
    searching._combo.lineEdit().setText("Caixa presente")
    focus_out(searching)
    picked.clear()
    focus_out(searching)
    assert picked == []
    assert searching.current_key == "cx1"


def test_text_of_disabled_option_does_not_select(searching):
    searching._combo.lineEdit().setText("Tablete desativado")
    focus_out(searching)
    assert searching.current_key is None


def test_focus_out_with_non_matching_text_clears_current(searching, picked):
    searching.set_current("tb1")
    picked.clear()
    searching._combo.lineEdit().setText("Bombom tru")
    focus_out(searching)
    assert searching.current_key is None
    assert searching._combo.lineEdit().text() == ""
    assert picked == [None]


def test_focus_out_with_junk_and_no_current_clears_without_emitting(searching, picked):
    searching._combo.lineEdit().setText("junk")
    focus_out(searching)
    assert searching._combo.lineEdit().text() == ""
    assert picked == []


def test_set_current_shows_name_in_the_field(searching):
    searching.set_current("tb1")
    assert searching._combo.lineEdit().text() == "Mini tabletinho no card"


def test_arrows_with_popup_closed_do_not_select(searching, type_text, qtbot, picked):
    searching.set_current("tb1")
    picked.clear()
    type_text("tab")
    searching._completer.popup().hide()
    line = searching._combo.lineEdit()
    qtbot.keyClick(line, Qt.Key.Key_Down)
    qtbot.keyClick(line, Qt.Key.Key_Up)
    assert searching.current_key == "tb1"
    assert picked == []
    assert line.text() == "tab"


def test_arrows_in_popup_keep_typed_text_and_escape_restores_it(
    searching, type_text, qtbot, picked
):
    searching.set_current("tb1")
    picked.clear()
    type_text("tab")
    popup = searching._completer.popup()
    for _ in range(2):
        qtbot.keyClick(popup, Qt.Key.Key_Down)
    qtbot.keyClick(popup, Qt.Key.Key_Escape)
    assert searching._combo.lineEdit().text() == "tab"
    assert searching.current_key == "tb1"
    assert picked == []


def test_focus_out_after_arrows_without_enter_clears_current(
    searching, type_text, qtbot, picked
):
    type_text("tab")
    popup = searching._completer.popup()
    for _ in range(2):
        qtbot.keyClick(popup, Qt.Key.Key_Down)
    focus_out(searching)
    assert searching.current_key is None
    assert searching._combo.lineEdit().text() == ""
    assert picked == []


def test_enter_after_arrows_selects_and_emits_once(searching, type_text, qtbot, picked):
    type_text("tablete 1")
    popup = searching._completer.popup()
    qtbot.keyClick(popup, Qt.Key.Key_Down)
    qtbot.keyClick(popup, Qt.Key.Key_Return)
    assert picked == ["tb2"]
    assert searching._combo.lineEdit().text() == "Tablete 100g"


def test_mouse_click_on_suggestion_selects_and_emits_once(
    searching, type_text, qtbot, picked
):
    type_text("caixa")
    view = searching._completer.popup()
    first = view.visualRect(view.model().index(0, 0)).center()
    qtbot.mouseClick(view.viewport(), Qt.MouseButton.LeftButton, pos=first)
    assert picked == ["cx1"]
    assert searching._combo.lineEdit().text() == "Caixa presente"


def test_limit_setters_update_properties_and_completer(searching):
    searching.set_browse_max_items(4)
    searching.set_search_max_items(7)
    assert searching.browse_max_items == 4
    assert searching.search_max_items == 7
    searching._show_all_suggestions()
    assert searching._completer.maxVisibleItems() == 4
    searching._completer.popup().hide()


def test_browse_lists_every_option(searching):
    searching._show_all_suggestions()
    assert len(shown(searching)) == len(PRODUCTS)
    searching._completer.popup().hide()


def test_set_options_refills_search_model(searching):
    searching.set_options(PRODUCTS[:3])
    assert searching._search_model.rowCount() == 3


def test_set_option_enabled_reaches_search_model(searching):
    searching.set_option_enabled("tb2", False)
    assert not searching._search_model.item(1).isEnabled()
    searching.set_option_enabled("tb2", True)
    assert searching._search_model.item(1).isEnabled()


def test_disabling_search_keeps_current_and_placeholder(searching):
    searching.set_current("bm1")
    searching.set_searchable(False)
    assert not searching._combo.isEditable()
    assert searching._completer is None
    assert searching.current_key == "bm1"
    assert searching._combo.currentText() == "Bombom trufado"
    assert searching._combo.placeholderText() == "Buscar produto…"


def test_non_searchable_select_ignores_code(make):
    select = make(PRODUCTS, "Produto", current="tb2")
    assert select._combo.itemText(1) == "Tablete 100g"
