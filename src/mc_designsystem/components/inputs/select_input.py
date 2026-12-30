"""Campo de seleção com lista suspensa e busca opcional."""

from collections.abc import Callable, Hashable, Sequence
from typing import override

from PyQt6.QtCore import QEvent, QModelIndex, QPoint, QRect, Qt, pyqtSignal
from PyQt6.QtGui import QFont, QStandardItem, QStandardItemModel
from PyQt6.QtWidgets import QComboBox, QCompleter, QListView, QWidget

from mc_designsystem.components.images import DSImage
from mc_designsystem.components.scroll.scroll_bar import (
    ds_scrollbar_setup,
    ds_scrollbar_style,
)
from mc_designsystem.components.types import DSOption
from mc_designsystem.helpers import (
    DSIdentifierPart,
    DSStyleRole,
    ds_apply_part_name,
    ds_style_selector,
)
from mc_designsystem.tokens import TYPOGRAPHY, DSIcon, DSIconSize, DSPalette, qss_color

from ._drop_icon import DROP_DOWN_W, paint_drop_icon
from ._internal.search import (
    ACTION_ROLE,
    CODE_ROLE,
    EMPTY_ROLE,
    ROW_ROLE,
    SEARCH_ROLE,
    TRAILING_ROLE,
    _DSCompleter,
    _DSSearchDelegate,
    _DSSearchPopup,
)
from .base import _RING, DSInputBase

_PLACEHOLDER = "— Selecione —"
_ITEM_PADDING = "6px 9px"
_BOLD = 700
_POPUP_GAP = 2
_BROWSE_MAX_ITEMS = 10
_SEARCH_MAX_ITEMS = 15
_NAVIGATION_KEYS = (
    Qt.Key.Key_Up,
    Qt.Key.Key_Down,
    Qt.Key.Key_PageUp,
    Qt.Key.Key_PageDown,
)
_IGNORED_FOCUS_OUT = (
    Qt.FocusReason.PopupFocusReason,
    Qt.FocusReason.ActiveWindowFocusReason,
)


class _DSCombo(QComboBox):
    def __init__(self, arrow_color, parent=None) -> None:
        super().__init__(parent)
        self.arrow_color = arrow_color
        self.icon = DSIcon.CHEVRON_DOWN
        self.on_show_popup = None

    def showPopup(self) -> None:
        if self.on_show_popup is not None:
            self.on_show_popup()
        else:
            super().showPopup()

    def keyPressEvent(self, event) -> None:
        if self.isEditable() and event.key() in _NAVIGATION_KEYS:
            event.accept()
            return
        super().keyPressEvent(event)

    def paintEvent(self, event) -> None:
        super().paintEvent(event)
        paint_drop_icon(self, self.icon, self.arrow_color)


class DSSelectInput(DSInputBase):
    """Campo de seleção única, com lista suspensa.

    Com `set_searchable(True)` o campo vira digitável: filtra as opções pelo texto e pelo `code`, e ao
    perder o foco só mantém um texto que corresponda a uma opção habilitada. `current_changed` emite a
    chave escolhida, ou `None` quando a seleção é limpa.

    Na busca, o trecho do nome que casa com o texto digitado sai em negrito e o `trailing` da opção
    fica no fim da linha. `set_footer` fixa um rodapé na lista e `set_empty_action` oferece uma linha
    de ação quando nada casa, avisada por `empty_action_triggered`.

    Quando usar:
        - Para escolher uma opção de uma lista conhecida.
        - Com `set_searchable(True)`, quando a lista é longa.

    Quando evitar:
        - Para até quatro opções curtas: use `DSSegmented`.
        - Para marcar várias: use `DSCheckbox`.

    Acessibilidade:
        - As setas trocam a opção sem abrir a lista, e Espaço abre.
        - Informe `label`: sem ele, o campo só mostra o valor.

    Args:
        options: Opções da lista, na ordem em que aparecem.
        placeholder: Texto exibido enquanto nada está escolhido.
        current: Chave da opção escolhida no início.

    ```python
    state = DSSelectInput(
        [DSOption("sp", "São Paulo", code="SP"), DSOption("rj", "Rio de Janeiro", code="RJ")],
        label="Estado",
    )
    state.set_searchable(True)
    state.set_footer(lambda text, count: f"{count} estados")
    state.set_empty_action(lambda text: f"Adicionar {text}")
    state.empty_action_triggered.connect(on_add)
    state.current_changed.connect(on_state)
    ```
    """

    _IDENTIFIER_PARTS = (
        DSIdentifierPart.FIELD,
        DSIdentifierPart.LABEL,
        DSIdentifierPart.ERROR,
        DSIdentifierPart.POPUP,
    )

    current_changed = pyqtSignal(object)
    empty_action_triggered = pyqtSignal(str)

    def __init__(
        self,
        options: Sequence[DSOption] = (),
        label: str | None = None,
        placeholder: str = _PLACEHOLDER,
        current: Hashable | None = None,
        required: bool = False,
        palette: DSPalette | None = None,
        parent=None,
        *,
        identifier: str | None = None,
    ) -> None:
        super().__init__(label, required, palette, parent=parent)
        self._combo: _DSCombo = self._editor
        self._combo.setFont(TYPOGRAPHY.body.to_qfont())
        self._combo.setPlaceholderText(placeholder)
        self._model = QStandardItemModel(self._combo)
        self._combo.setModel(self._model)
        self._keys: list[Hashable] = []
        self._options: list[DSOption] = []
        self._searchable = False
        self._browse_max_items = _BROWSE_MAX_ITEMS
        self._search_max_items = _SEARCH_MAX_ITEMS
        self._empty_message: str | None = None
        self._empty_action: Callable[[str], str] | None = None
        self._empty_image: DSImage | None = None
        self._footer: Callable[[str, int], str | None] | None = None
        self._search_model = QStandardItemModel(self._combo)
        self._typed = ""
        self._completer: _DSCompleter | None = None
        self._delegate: _DSSearchDelegate | None = None
        self._fill(options)
        self._select(current)
        self._combo.currentIndexChanged.connect(self._on_index_changed)
        self._init_identifier(identifier)

    def _create_editor(self) -> QWidget:
        combo = _DSCombo(self.palette.text)
        combo.setView(QListView())
        combo.setFrame(False)
        return combo

    def _supports_placeholder(self) -> bool:
        return True

    def _editor_qss(self, palette: DSPalette) -> str:
        editor = ds_style_selector(DSStyleRole.INPUT_EDITOR)
        return (
            "QComboBox::drop-down { subcontrol-origin: padding; subcontrol-position: center right; "
            f"width: {DROP_DOWN_W}px; border: none; background: transparent; }}"
            "QComboBox::down-arrow { image: none; width: 0; height: 0; }"
            f'{editor}[empty="true"]:enabled {{ color: {qss_color(palette.text_subtle)}; }}'
            f"QComboBox QAbstractItemView {{ background: {qss_color(palette.surface)}; "
            f"border: 1px solid {qss_color(palette.border)}; outline: 0; "
            f"color: {qss_color(palette.text)}; }}"
            f"QComboBox QAbstractItemView::item {{ padding: {_ITEM_PADDING}; "
            f"color: {qss_color(palette.text)}; background: transparent; }}"
            f"QComboBox QAbstractItemView::item:selected {{ background: {qss_color(palette.surface_subtle)}; "
            f"color: {qss_color(palette.text)}; }}"
            f"QComboBox QAbstractItemView::item:disabled {{ color: {qss_color(palette.text_subtle)}; }}"
            f"{editor} QLineEdit {{ background: transparent; border: none; padding: 0; "
            f"color: {qss_color(palette.text)}; }}"
            f"{editor} QLineEdit:disabled {{ color: {qss_color(palette.text_disabled)}; }}"
        )

    # ── API pública ──────────────────────────────────────────────────────────

    @property
    def current_key(self) -> Hashable | None:
        """Chave da opção selecionada, ou `None` quando não há seleção."""
        index = self._combo.currentIndex()
        return self._keys[index] if index >= 0 else None

    def set_current(self, key: Hashable | None) -> None:
        """Seleciona a opção de `key`; `None` limpa a seleção. Chave desconhecida levanta `ValueError`."""
        self._select(key)

    def set_options(
        self, options: Sequence[DSOption], keep_current: bool = True
    ) -> None:
        """Substitui as opções; `keep_current` preserva a seleção se a chave ainda existir.

        Chaves repetidas levantam `ValueError`. `current_changed` emite uma vez, só se a seleção mudou.
        """
        previous = self.current_key
        # Lido antes: escolher de novo a opção atual troca o termo do completer pelo nome dela.
        term = self._open_term()
        self._combo.blockSignals(True)
        try:
            self._fill(options)
            self._select(previous if keep_current and previous in self._keys else None)
        finally:
            self._combo.blockSignals(False)
        if self.current_key != previous:
            self.current_changed.emit(self.current_key)
        self._refresh_open_list(term)

    def set_option_enabled(self, key: Hashable, enabled: bool) -> None:
        """Habilita ou desabilita uma opção; chave desconhecida levanta `ValueError`."""
        index = self._index_of(key)
        self._model.item(index).setEnabled(enabled)
        if self._searchable:
            self._search_model.item(index).setEnabled(enabled)

    @property
    def searchable(self) -> bool:
        """Se o campo aceita digitação para filtrar as opções."""
        return self._searchable

    def set_searchable(self, searchable: bool) -> None:
        """Liga ou desliga o modo de busca."""
        if searchable == self._searchable:
            return
        self._searchable = searchable
        if searchable:
            self._enter_search()
        else:
            self._leave_search()

    @property
    def browse_max_items(self) -> int:
        """Máximo de sugestões visíveis ao abrir a lista sem digitar."""
        return self._browse_max_items

    def set_browse_max_items(self, count: int) -> None:
        """Define o máximo de sugestões visíveis ao abrir a lista sem digitar."""
        self._browse_max_items = count

    @property
    def search_max_items(self) -> int:
        """Máximo de sugestões visíveis enquanto há texto digitado."""
        return self._search_max_items

    def set_search_max_items(self, count: int) -> None:
        """Define o máximo de sugestões visíveis enquanto há texto digitado."""
        self._search_max_items = count

    @property
    def empty_message(self) -> str | None:
        """Mensagem exibida quando a busca não encontra nada; `None` não mostra aviso."""
        return self._empty_message

    def set_empty_message(self, message: str | None) -> None:
        """Define a mensagem exibida quando a busca não encontra nada."""
        self._empty_message = message

    def set_empty_action(
        self, label: Callable[[str], str] | None, image: DSImage | None = None
    ) -> None:
        """Define a linha de ação da busca sem resultado, que tem precedência sobre `empty_message`.

        `label` recebe o texto digitado, sem espaços nas pontas, e devolve o rótulo da linha. Clique ou
        Enter emite `empty_action_triggered` com esse texto e fecha a lista; `None` remove a ação.
        """
        self._empty_action = label
        # Reduzida uma vez só: `sized` devolve uma imagem nova, que recarregaria a cada pintura.
        self._empty_image = (
            image.sized(DSIconSize.MD, DSIconSize.MD)
            if image is not None and not image.is_icon
            else image
        )
        self._refresh_open_list(self._open_term())

    def set_footer(self, footer: Callable[[str, int], str | None] | None) -> None:
        """Define o rodapé fixo da lista de busca.

        `footer` recebe o texto digitado e o total de opções que casam com ele, e devolve o texto do
        rodapé, ou `None` para escondê-lo.
        """
        self._footer = footer
        self._refresh_open_list(self._open_term())

    def set_icon(self, icon: DSIcon) -> None:
        """Troca o ícone à direita do campo; o clique nele continua abrindo a lista."""
        self._combo.icon = icon
        self._combo.update()

    def _apply_identifier(self, identifier: str | None) -> None:
        super()._apply_identifier(identifier)
        view = self._combo.view()
        ds_apply_part_name(view, identifier, DSIdentifierPart.POPUP)
        ds_apply_part_name(
            view.window(), identifier, DSIdentifierPart.POPUP, DSIdentifierPart.WINDOW
        )
        if self._completer is not None:
            ds_apply_part_name(
                self._completer.popup(), identifier, DSIdentifierPart.POPUP
            )

    def open_popup(self) -> None:
        """Abre a lista de opções, como o clique no campo; depois dela, `option_rect` localiza cada opção."""
        self._combo.showPopup()

    def close_popup(self) -> None:
        """Fecha a lista de opções, se estiver aberta."""
        self._combo.hidePopup()

    def option_index(self, key: Hashable) -> QModelIndex:
        """Índice da opção de `key` na lista aberta; inválido se a busca a filtrou fora.

        Chave desconhecida levanta `ValueError`. Com a busca ligada, a lista é a de sugestões e só
        tem as opções que a lista mostra no momento.
        """
        row = self._index_of(key)
        if self._completer is None:
            return self._model.index(row, 0)
        suggestions = self._completer.popup().model()
        for position in range(suggestions.rowCount()):
            index = suggestions.index(position, 0)
            if index.data(ROW_ROLE) == row:
                return index
        return QModelIndex()

    def option_rect(self, key: Hashable) -> QRect:
        """Retângulo da opção de `key` na lista, nas coordenadas do viewport dela; vazio se não está visível.

        Serve para clicar na opção por `popup_view().viewport()`; chave desconhecida levanta `ValueError`.
        """
        index = self.option_index(key)
        if not index.isValid():
            return QRect()
        return self.popup_view().visualRect(index)

    def popup_view(self) -> QListView:
        """Lista de opções em uso: a do combo ou, com a busca ligada, a de sugestões."""
        if self._completer is not None:
            return self._completer.popup()
        return self._combo.view()

    def _apply_palette(self) -> None:
        super()._apply_palette()
        self._combo.arrow_color = self.palette.text
        if self._searchable:
            self._paint_placeholder()
            self._style_search_popup()
            self._delegate.set_palette(self.palette)
        self._combo.update()

    @override
    def eventFilter(self, watched, event) -> bool:
        if self._completer is not None and watched is self._completer.popup():
            if event.type() in (QEvent.Type.Show, QEvent.Type.Move):
                self._place_popup(watched)
            elif (
                event.type() == QEvent.Type.KeyPress
                and event.key() in (Qt.Key.Key_Return, Qt.Key.Key_Enter)
                and watched.model().index(0, 0).data(ACTION_ROLE)
            ):
                self._trigger_empty_action()
                return True
            return super().eventFilter(watched, event)
        if (
            self._searchable
            and watched is self._combo.lineEdit()
            and event.type() == QEvent.Type.FocusOut
            and event.reason() not in _IGNORED_FOCUS_OUT
        ):
            self._commit_text()
        return super().eventFilter(watched, event)

    # ── Internos ─────────────────────────────────────────────────────────────

    def _index_of(self, key: Hashable) -> int:
        if key not in self._keys:
            raise ValueError(f"Unknown option key: {key!r}")
        return self._keys.index(key)

    def _fill(self, options: Sequence[DSOption]) -> None:
        keys = [option.key for option in options]
        if len(set(keys)) != len(keys):
            raise ValueError("Duplicate option keys")
        self._model.clear()
        self._keys = keys
        self._options = list(options)
        for option in options:
            self._combo.addItem(option.text)
            self._model.item(self._model.rowCount() - 1).setEnabled(option.enabled)
        if self._searchable:
            self._fill_search()

    def _select(self, key: Hashable | None) -> None:
        self._combo.setCurrentIndex(-1 if key is None else self._index_of(key))
        self._mark_current()

    def _mark_current(self) -> None:
        current = self._combo.currentIndex()
        self._combo.setProperty("empty", current < 0 and not self._searchable)
        self._combo.style().unpolish(self._combo)
        self._combo.style().polish(self._combo)
        for row in range(self._model.rowCount()):
            font = QFont(self._combo.font())
            font.setWeight(_BOLD if row == current else self._combo.font().weight())
            self._model.item(row).setFont(font)

    def _on_index_changed(self, index: int) -> None:  # noqa: ARG002  # assinatura do Qt
        self._mark_current()
        self.current_changed.emit(self.current_key)

    # ── Modo de busca ────────────────────────────────────────────────────────

    def _enter_search(self) -> None:
        combo = self._combo
        current = combo.currentIndex()
        placeholder = combo.placeholderText()
        combo.setEditable(True)
        combo.setInsertPolicy(QComboBox.InsertPolicy.NoInsert)
        combo.setCompleter(None)
        combo.on_show_popup = self._show_all_suggestions

        line = combo.lineEdit()
        line.setFont(combo.font())
        line.setPlaceholderText(placeholder)
        line.installEventFilter(self._frame)
        line.installEventFilter(self)
        line.textEdited.connect(self._on_text_edited)
        self._paint_placeholder()

        completer = _DSCompleter(self._search_model, combo)
        completer.setFilterMode(Qt.MatchFlag.MatchContains)
        completer.setCaseSensitivity(Qt.CaseSensitivity.CaseInsensitive)
        completer.setCompletionMode(QCompleter.CompletionMode.PopupCompletion)
        completer.setCompletionRole(SEARCH_ROLE)
        completer.activated[QModelIndex].connect(self._on_suggestion_activated)
        completer.setPopup(_DSSearchPopup())
        popup = completer.popup()
        popup.installEventFilter(self)
        # Conectado depois do completer: a ação roda quando ele já terminou de escrever no campo.
        popup.clicked.connect(self._on_popup_clicked)
        self._delegate = _DSSearchDelegate(self.palette, completer, popup)
        popup.setItemDelegate(self._delegate)
        self._completer = completer
        ds_apply_part_name(popup, self._identifier, DSIdentifierPart.POPUP)
        self._style_search_popup()
        line.setCompleter(completer)
        completer.highlighted[str].connect(self._restore_typed)

        self._fill_search()
        combo.setCurrentIndex(current)
        self._frame.sync_focus()
        self._mark_current()

    def _leave_search(self) -> None:
        self._commit_text()
        combo = self._combo
        current = combo.currentIndex()
        combo.on_show_popup = None
        combo.lineEdit().setCompleter(None)
        self._completer.deleteLater()
        self._completer = None
        self._delegate = None
        combo.setEditable(False)
        combo.setCurrentIndex(current)
        self._search_model.clear()
        self._frame.sync_focus()
        self._mark_current()

    def _style_search_popup(self) -> None:
        palette = self.palette
        ds_scrollbar_setup(self._completer.popup())
        self._completer.popup().set_palette(palette)
        self._completer.popup().setStyleSheet(
            f"QListView {{ background: {qss_color(palette.surface)}; "
            f"border: 1px solid {qss_color(palette.border)}; outline: 0; }}"
            + ds_scrollbar_style(palette)
        )

    def _paint_placeholder(self) -> None:
        line = self._combo.lineEdit()
        line.setStyleSheet(
            f"placeholder-text-color: {qss_color(self.palette.text_subtle)};"
        )

    def _fill_search(self) -> None:
        self._search_model.clear()
        for row, option in enumerate(self._options):
            item = QStandardItem(option.text)
            item.setEditable(False)
            item.setEnabled(option.enabled)
            item.setData(option.code, CODE_ROLE)
            item.setData(
                f"{option.code} {option.text}" if option.code else option.text,
                SEARCH_ROLE,
            )
            item.setData(row, ROW_ROLE)
            item.setData(option.trailing, TRAILING_ROLE)
            self._search_model.appendRow(item)

    def _open_term(self) -> str | None:
        """Termo da lista de busca aberta, vazio ao navegar sem digitar; `None` com ela fechada."""
        if self._completer is None or not self._completer.popup().isVisible():
            return None
        return self._completer.completionPrefix()

    def _refresh_open_list(self, term: str | None) -> None:
        if term is None or self._open_term() is None:
            return
        line = self._combo.lineEdit()
        if term:
            # Trocar as opções reescreve o campo; quem estava digitando continua de onde parou.
            line.setText(self._typed)
        else:
            self._typed = line.text()
        self._completer.setCompletionPrefix(term)
        self._prepare_suggestions(term)
        self._completer.complete()

    def _popup_position(self) -> QPoint:
        field = self._frame.rect().adjusted(_RING, _RING, -_RING, -_RING)
        return self._frame.mapToGlobal(field.bottomLeft() + QPoint(0, 1 + _POPUP_GAP))

    def _place_popup(self, popup: QWidget) -> None:
        popup.setFixedWidth(self._frame.width() - 2 * _RING)
        target = self._popup_position()
        if popup.pos() != target:
            popup.move(target)

    def _prepare_suggestions(self, text: str) -> None:
        model = self._search_model
        last = model.rowCount() - 1
        extra = (
            model.item(last)
            if last >= 0 and model.item(last).data(EMPTY_ROLE) is not None
            else None
        )
        limit = self._search_max_items if text else self._browse_max_items
        self._completer.setMaxVisibleItems(limit)
        names = [
            model.item(row).data(SEARCH_ROLE).lower()
            for row in range(model.rowCount() - (extra is not None))
        ]
        needle = text.lower()
        matches = sum(needle in name for name in names)
        footer = None if self._footer is None else self._footer(text, matches)
        # Um espaço sobrando no fim não pode oferecer a criação do que já existe.
        term = needle.strip()
        message = None
        if (
            self._empty_action is not None
            and term
            and not any(term in name for name in names)
        ):
            message = self._empty_action(text.strip()) or None
        action = message is not None
        if not action and not matches:
            if text and self._empty_message is not None:
                message = self._empty_message
            elif footer is not None:
                message = ""
        rows = min(limit, matches or int(bool(message)))
        self._completer.popup().set_footer(
            footer,
            self._frame.width() - 2 * _RING,
            rows * self._delegate.row_height,
            self._delegate.row_height,
            self.screen().availableGeometry().bottom() - self._popup_position().y(),
        )
        self._delegate.action_image = self._empty_image

        if message is None:
            if extra is not None:
                model.removeRow(last)
            return
        item = extra or QStandardItem()
        item.setEditable(False)
        item.setEnabled(action)
        item.setData(message, EMPTY_ROLE)
        item.setData(action, ACTION_ROLE)
        item.setData(text, SEARCH_ROLE)
        if extra is None:
            model.appendRow(item)

    def _on_text_edited(self, text: str) -> None:
        self._typed = text
        self._prepare_suggestions(text)

    def _restore_typed(self, _text: str) -> None:
        self._combo.lineEdit().setText(self._typed)

    def _show_all_suggestions(self) -> None:
        self._typed = self._combo.lineEdit().text()
        self._prepare_suggestions("")
        self._completer.setCompletionPrefix("")
        self._completer.complete()

    def _on_suggestion_activated(self, index: QModelIndex) -> None:
        row = index.data(ROW_ROLE)
        if row is None:
            return
        self._combo.setCurrentIndex(row)
        self._combo.lineEdit().setText(self._options[row].text)

    def _on_popup_clicked(self, index: QModelIndex) -> None:
        if index.data(ACTION_ROLE):
            self._trigger_empty_action()

    def _trigger_empty_action(self) -> None:
        self._completer.popup().hide()
        self.empty_action_triggered.emit(self._typed.strip())

    def _commit_text(self) -> None:
        line = self._combo.lineEdit()
        text = line.text()
        current = self._combo.currentIndex()
        match = next(
            (
                row
                for row, option in enumerate(self._options)
                if option.enabled and option.text == text
            ),
            -1,
        )
        if match != current:
            self._combo.setCurrentIndex(match)
        if match < 0:
            line.clear()
