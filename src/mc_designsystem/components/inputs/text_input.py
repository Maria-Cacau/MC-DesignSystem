from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QFont
from PyQt6.QtWidgets import QLineEdit, QWidget

from maria_cacau.design_system.v6.helpers import DSInputMask, DSMaskHandler
from maria_cacau.design_system.v6.tokens import TYPOGRAPHY

from .base import DSInputBase
from .style import DSInputStyle
from .types import DSInputType

_MONO_SPACING = 0.5


class DSTextInput(DSInputBase):

    text_changed = pyqtSignal(str)
    submitted    = pyqtSignal(str)

    def __init__(
        self,
        label: str | None = None,
        placeholder: str = "",
        text: str = "",
        required: bool = False,
        input_type: DSInputType = DSInputType.TEXT,
        mono: bool = False,
        alignment: Qt.AlignmentFlag = Qt.AlignmentFlag.AlignLeft,
        style: DSInputStyle | None = None,
        parent=None,
    ) -> None:
        super().__init__(label, required, style, parent)
        self._mask_handler: DSMaskHandler | None = None
        self._saved_validator = None
        self._saved_placeholder = ""
        self._placeholder_from_mask = False
        self._edit = self._editor
        self._edit.setFont(self._field_font(mono))
        self._edit.setAlignment(alignment)
        self._edit.setPlaceholderText(placeholder)
        self._edit.setText(text)
        self._apply_input_type(input_type)

        self._edit.textChanged.connect(self.text_changed)
        self._edit.returnPressed.connect(lambda: self.submitted.emit(self._edit.text()))

    def _create_editor(self) -> QWidget:
        editor = QLineEdit()
        editor.setFrame(False)
        return editor

    def _supports_placeholder(self) -> bool:
        return True

    def _supports_mask(self) -> bool:
        return True

    def _apply_mask(self, mask: DSInputMask | None) -> None:
        if self._mask_handler is not None:
            self._mask_handler.detach()
            self._mask_handler.deleteLater()
            self._mask_handler = None
            self._edit.setValidator(self._saved_validator)
            if self._placeholder_from_mask:
                self._edit.setPlaceholderText(self._saved_placeholder)
            self._placeholder_from_mask = False
        if mask is None:
            return
        self._saved_validator = self._edit.validator()
        self._edit.setValidator(None)
        self._saved_placeholder = self._edit.placeholderText()
        self._mask_handler = DSMaskHandler(mask, self._edit)
        if not self._saved_placeholder:
            self._edit.setPlaceholderText(self._mask_handler.placeholder)
            self._placeholder_from_mask = True

    # ── API pública ──────────────────────────────────────────────────────────

    @property
    def text(self) -> str:
        return self._edit.text()

    @property
    def raw_text(self) -> str:
        if self._mask_handler is None:
            return self.text
        return self._mask_handler.raw_text

    @property
    def is_complete(self) -> bool:
        if self._mask_handler is None:
            return bool(self.text)
        return self._mask_handler.is_complete

    @property
    def mask_handler(self) -> DSMaskHandler | None:
        return self._mask_handler

    def set_text(self, text: str) -> None:
        if self._mask_handler is not None:
            text = self._mask_handler.format(text)
        self._edit.setText(text)

    def set_placeholder(self, placeholder: str) -> None:
        self._placeholder_from_mask = False
        self._edit.setPlaceholderText(placeholder)

    # ── Internos ─────────────────────────────────────────────────────────────

    @staticmethod
    def _field_font(mono: bool) -> QFont:
        if not mono:
            return TYPOGRAPHY.body.to_qfont()
        font = TYPOGRAPHY.mono.to_qfont()
        font.setLetterSpacing(QFont.SpacingType.AbsoluteSpacing, _MONO_SPACING)
        return font

    def _apply_input_type(self, input_type: DSInputType) -> None:
        validator = input_type.validator
        self._edit.setValidator(validator.create(self._edit) if validator else None)
