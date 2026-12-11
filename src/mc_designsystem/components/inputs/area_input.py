from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtWidgets import QPlainTextEdit, QWidget

from maria_cacau.design_system.v6.components.types import DSSizeMode
from maria_cacau.design_system.v6.tokens import (TYPOGRAPHY, DSPalette,
                                                 qss_color)

from .base import DSInputBase

_DEFAULT_MIN_HEIGHT = 58
_PADDING_V          = 7
_BORDER             = 1
_SCROLLBAR_W        = 6


def _check_mode(mode: DSSizeMode) -> None:
    if mode is DSSizeMode.FILL:
        raise ValueError("DSAreaInput does not support DSSizeMode.FILL; use FIT or FIXED")


class _DSAreaEdit(QPlainTextEdit):

    resized = pyqtSignal()

    def resizeEvent(self, event) -> None:
        super().resizeEvent(event)
        self.resized.emit()


class DSAreaInput(DSInputBase):

    text_changed = pyqtSignal(str)

    def __init__(
        self,
        label: str | None = None,
        placeholder: str = "",
        text: str = "",
        required: bool = False,
        height_mode: DSSizeMode = DSSizeMode.FIT,
        min_height: int = _DEFAULT_MIN_HEIGHT,
        max_height: int | None = None,
        palette: DSPalette | None = None,
        parent=None,
    ) -> None:
        _check_mode(height_mode)
        super().__init__(label, required, palette, parent)
        self._edit = self._editor
        self._height_mode = height_mode
        self._min_height = min_height
        self._max_height = max_height

        self._edit.setFont(TYPOGRAPHY.body.to_qfont())
        self._edit.document().setDocumentMargin(0)
        self._edit.setPlaceholderText(placeholder)
        self._edit.resized.connect(self._update_height)
        self._edit.document().contentsChanged.connect(self._update_height)
        self._edit.textChanged.connect(lambda: self.text_changed.emit(self._edit.toPlainText()))

        if text:
            self._edit.setPlainText(text)
        self._update_height()

    def _create_editor(self) -> QWidget:
        editor = _DSAreaEdit()
        editor.setFrameShape(QPlainTextEdit.Shape.NoFrame)
        editor.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        editor.setLineWrapMode(QPlainTextEdit.LineWrapMode.WidgetWidth)
        return editor

    def _supports_placeholder(self) -> bool:
        return True

    def _editor_qss(self, palette: DSPalette) -> str:
        handle = qss_color(palette.border)
        return (
            f"#DSInputEditor {{ padding: {_PADDING_V}px 0; }}"
            f"QScrollBar:vertical {{ background: transparent; width: {_SCROLLBAR_W}px; margin: 0; }}"
            f"QScrollBar::handle:vertical {{ background: {handle}; border-radius: {_SCROLLBAR_W // 2}px; min-height: 20px; }}"
            "QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical { height: 0; }"
            "QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical { background: transparent; }"
        )

    # ── API pública ──────────────────────────────────────────────────────────

    @property
    def text(self) -> str:
        return self._edit.toPlainText()

    def set_text(self, text: str) -> None:
        self._edit.setPlainText(text)

    def set_placeholder(self, placeholder: str) -> None:
        self._edit.setPlaceholderText(placeholder)

    @property
    def height_mode(self) -> DSSizeMode:
        return self._height_mode

    def set_height_mode(self, mode: DSSizeMode) -> None:
        _check_mode(mode)
        self._height_mode = mode
        self._update_height()

    def set_min_height(self, min_height: int) -> None:
        self._min_height = min_height
        self._update_height()

    def set_max_height(self, max_height: int | None) -> None:
        self._max_height = max_height
        self._update_height()

    # ── Internos ─────────────────────────────────────────────────────────────

    def _content_height(self) -> int:
        layout = self._edit.document().documentLayout()
        block = self._edit.document().begin()
        total = 0.0
        while block.isValid():
            total += layout.blockBoundingRect(block).height()
            block = block.next()
        return round(total)

    def _update_height(self) -> None:
        field = self._min_height
        needs_scroll = False
        if self._height_mode is DSSizeMode.FIT:
            wanted = self._content_height() + 2 * (_PADDING_V + _BORDER)
            field = max(self._min_height, wanted)
            if self._max_height is not None and field > self._max_height:
                field = max(self._min_height, self._max_height)
            needs_scroll = wanted > field
        else:
            needs_scroll = self._content_height() + 2 * (_PADDING_V + _BORDER) > field
        self._edit.setVerticalScrollBarPolicy(
            Qt.ScrollBarPolicy.ScrollBarAsNeeded if needs_scroll else Qt.ScrollBarPolicy.ScrollBarAlwaysOff
        )
        self._frame.set_field_height(field)
