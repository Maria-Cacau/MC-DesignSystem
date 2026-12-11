from decimal import Decimal

from PyQt6.QtCore import QEvent, QObject, Qt
from PyQt6.QtWidgets import QLineEdit

from .types import DSInputMask, only_digits


class DSMaskHandler(QObject):
    def __init__(self, mask: DSInputMask, line_edit: QLineEdit) -> None:
        super().__init__(line_edit)
        self._mask = mask
        self._edit = line_edit
        self._key: int | None = None
        self._last = ""
        self._attached = True
        self._edit.installEventFilter(self)
        self._edit.textEdited.connect(self._on_text_edited)
        self._apply(self._edit.text(), None)

    # ── API pública ──────────────────────────────────────────────────────────

    @property
    def mask(self) -> DSInputMask:
        return self._mask

    @property
    def placeholder(self) -> str:
        return self._mask.placeholder

    @property
    def raw_text(self) -> str:
        return self._mask.digits(self._edit.text())

    @property
    def value(self) -> Decimal | None:
        return self._mask.to_decimal(self._edit.text())

    @property
    def is_complete(self) -> bool:
        return self._mask.is_complete(self._edit.text())

    def format(self, text: str) -> str:
        return self._mask.format(text)

    def detach(self) -> None:
        if not self._attached:
            return
        self._attached = False
        self._edit.removeEventFilter(self)
        self._edit.textEdited.disconnect(self._on_text_edited)

    # ── Internos ─────────────────────────────────────────────────────────────

    def eventFilter(self, watched, event) -> bool:
        if event.type() == QEvent.Type.KeyPress:
            self._key = event.key()
        return False

    def _on_text_edited(self, text: str) -> None:
        key, self._key = self._key, None
        self._apply(text, key)

    def _apply(self, text: str, key: int | None) -> None:
        digits = only_digits(text)
        before = len(only_digits(text[: self._edit.cursorPosition()]))
        if (
            key is not None
            and not self._mask.is_currency
            and digits == only_digits(self._last)
        ):
            digits, before = self._drop_digit_next_to_separator(digits, before, key)
        formatted = self._mask.format(digits)
        if formatted != self._edit.text():
            self._edit.setText(formatted)
        self._last = formatted
        self._edit.setCursorPosition(self._position_after(formatted, before))

    @staticmethod
    def _drop_digit_next_to_separator(
        digits: str, before: int, key: int
    ) -> tuple[str, int]:
        if key == Qt.Key.Key_Backspace and before > 0:
            return digits[: before - 1] + digits[before:], before - 1
        if key == Qt.Key.Key_Delete and before < len(digits):
            return digits[:before] + digits[before + 1 :], before
        return digits, before

    def _position_after(self, formatted: str, digit_count: int) -> int:
        if self._mask.is_currency:
            return len(formatted)
        if digit_count <= 0:
            return 0
        seen = 0
        for index, char in enumerate(formatted):
            if char.isdigit():
                seen += 1
                if seen == digit_count:
                    return index + 1
        return len(formatted)
