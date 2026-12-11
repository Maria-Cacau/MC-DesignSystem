from collections.abc import Hashable, Sequence

from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QFont, QStandardItemModel
from PyQt6.QtWidgets import QComboBox, QListView, QWidget

from maria_cacau.design_system.v6.tokens import (COLORS, TYPOGRAPHY,
                                                 qss_color)

from ._chevron import DROP_DOWN_W, paint_chevron
from .base import DSInputBase
from .style import DSInputStyle
from .types import DSSelectOption

_PLACEHOLDER = "— Selecione —"
_ITEM_PADDING = "6px 9px"
_BOLD = 700


class _Combo(QComboBox):

    def __init__(self, arrow_color, parent=None) -> None:
        super().__init__(parent)
        self.arrow_color = arrow_color

    def paintEvent(self, event) -> None:
        super().paintEvent(event)
        paint_chevron(self, self.arrow_color)


class DSSelectInput(DSInputBase):

    current_changed = pyqtSignal(object)

    def __init__(
        self,
        options: Sequence[DSSelectOption] = (),
        label: str | None = None,
        placeholder: str = _PLACEHOLDER,
        current: Hashable | None = None,
        required: bool = False,
        style: DSInputStyle | None = None,
        parent=None,
    ) -> None:
        super().__init__(label, required, style, parent)
        self._combo: _Combo = self._editor
        self._combo.setFont(TYPOGRAPHY.body.to_qfont())
        self._combo.setPlaceholderText(placeholder)
        self._model = QStandardItemModel(self._combo)
        self._combo.setModel(self._model)
        self._keys: list[Hashable] = []
        self._fill(options)
        self._select(current)
        self._combo.currentIndexChanged.connect(self._on_index_changed)

    def _create_editor(self) -> QWidget:
        combo = _Combo(self._style.text)
        combo.setView(QListView())
        combo.setFrame(False)
        return combo

    def _supports_placeholder(self) -> bool:
        return True

    def _editor_qss(self, style: DSInputStyle) -> str:
        return (
            "QComboBox::drop-down { subcontrol-origin: padding; subcontrol-position: center right; "
            f"width: {DROP_DOWN_W}px; border: none; background: transparent; }}"
            "QComboBox::down-arrow { image: none; width: 0; height: 0; }"
            f"#DSInputEditor[empty=\"true\"]:enabled {{ color: {qss_color(style.placeholder)}; }}"
            f"QComboBox QAbstractItemView {{ background: {qss_color(COLORS.bg_surface)}; "
            f"border: 1px solid {qss_color(COLORS.border_default)}; outline: 0; "
            f"color: {qss_color(COLORS.fg_default)}; }}"
            f"QComboBox QAbstractItemView::item {{ padding: {_ITEM_PADDING}; "
            f"color: {qss_color(COLORS.fg_default)}; background: transparent; }}"
            f"QComboBox QAbstractItemView::item:selected {{ background: {qss_color(COLORS.bg_surface_subtle)}; "
            f"color: {qss_color(COLORS.fg_default)}; }}"
            f"QComboBox QAbstractItemView::item:disabled {{ color: {qss_color(COLORS.fg_subtle)}; }}"
        )

    # ── API pública ──────────────────────────────────────────────────────────

    @property
    def current_key(self) -> Hashable | None:
        index = self._combo.currentIndex()
        return self._keys[index] if index >= 0 else None

    def set_current(self, key: Hashable | None) -> None:
        self._select(key)

    def set_options(self, options: Sequence[DSSelectOption], keep_current: bool = True) -> None:
        previous = self.current_key
        self._combo.blockSignals(True)
        try:
            self._fill(options)
            self._select(previous if keep_current and previous in self._keys else None)
        finally:
            self._combo.blockSignals(False)
        if self.current_key != previous:
            self.current_changed.emit(self.current_key)

    def set_option_enabled(self, key: Hashable, enabled: bool) -> None:
        self._model.item(self._index_of(key)).setEnabled(enabled)

    def set_style(self, style: DSInputStyle) -> None:
        super().set_style(style)
        self._combo.arrow_color = style.text
        self._combo.update()

    # ── Internos ─────────────────────────────────────────────────────────────

    def _index_of(self, key: Hashable) -> int:
        if key not in self._keys:
            raise ValueError(f"Unknown option key: {key!r}")
        return self._keys.index(key)

    def _fill(self, options: Sequence[DSSelectOption]) -> None:
        keys = [option.key for option in options]
        if len(set(keys)) != len(keys):
            raise ValueError("Duplicate option keys")
        self._model.clear()
        self._keys = keys
        for option in options:
            self._combo.addItem(option.text)
            self._model.item(self._model.rowCount() - 1).setEnabled(option.enabled)

    def _select(self, key: Hashable | None) -> None:
        self._combo.setCurrentIndex(-1 if key is None else self._index_of(key))
        self._mark_current()

    def _mark_current(self) -> None:
        current = self._combo.currentIndex()
        self._combo.setProperty("empty", current < 0)
        self._combo.style().unpolish(self._combo)
        self._combo.style().polish(self._combo)
        for row in range(self._model.rowCount()):
            font = QFont(self._combo.font())
            font.setWeight(_BOLD if row == current else self._combo.font().weight())
            self._model.item(row).setFont(font)

    def _on_index_changed(self, index: int) -> None:
        self._mark_current()
        self.current_changed.emit(self.current_key)
