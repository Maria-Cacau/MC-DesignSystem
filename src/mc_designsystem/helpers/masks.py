from dataclasses import dataclass
from decimal import Decimal
from enum import Enum

from PyQt6.QtCore import QEvent, QObject, Qt
from PyQt6.QtWidgets import QLineEdit

_SLOT = "0"


@dataclass(frozen=True)
class DigitSpec:
    patterns:    tuple[str, ...]
    placeholder: str

    @property
    def capacities(self) -> tuple[int, ...]:
        return tuple(pattern.count(_SLOT) for pattern in self.patterns)

    @property
    def max_digits(self) -> int:
        return max(self.capacities)

    def pattern_for(self, digit_count: int) -> str:
        for pattern, capacity in zip(self.patterns, self.capacities):
            if digit_count <= capacity:
                return pattern
        return self.patterns[-1]


@dataclass(frozen=True)
class CurrencySpec:
    symbol:     str
    thousands:  str
    decimal:    str
    decimals:   int
    max_digits: int = 12

    @property
    def placeholder(self) -> str:
        return f"{self.symbol} 0{self.decimal}{'0' * self.decimals}"


@dataclass(frozen=True)
class ComposedSpec:
    members: tuple[str, ...]


class DSInputMask(Enum):
    CPF          = DigitSpec(("000.000.000-00",), "000.000.000-00")
    CNPJ         = DigitSpec(("00.000.000/0000-00",), "00.000.000/0000-00")
    CEP          = DigitSpec(("00000-000",), "00000-000")
    PHONE        = DigitSpec(("(00) 0000-0000", "(00) 00000-0000"), "(00) 00000-0000")
    CURRENCY_BRL = CurrencySpec("R$", ".", ",", 2)
    CPF_CNPJ     = ComposedSpec(("CPF", "CNPJ"))

    @property
    def spec(self) -> DigitSpec | CurrencySpec | ComposedSpec:
        return self.value

    @property
    def is_composed(self) -> bool:
        return isinstance(self.value, ComposedSpec)

    @property
    def members(self) -> tuple["DSInputMask", ...]:
        return tuple(DSInputMask[name] for name in self.value.members)

    def _member_for(self, digit_count: int) -> "DSInputMask":
        members = self.members
        for member in members:
            if digit_count <= member.max_digits:
                return member
        return members[-1]

    @property
    def is_currency(self) -> bool:
        return isinstance(self.value, CurrencySpec)

    @property
    def placeholder(self) -> str:
        if self.is_composed:
            return self.members[0].placeholder
        return self.value.placeholder

    @property
    def max_digits(self) -> int:
        if self.is_composed:
            return max(member.max_digits for member in self.members)
        return self.value.max_digits

    def digits(self, text: str) -> str:
        return only_digits(text)[: self.max_digits]

    def format(self, text: str) -> str:
        digits = self.digits(text)
        if self.is_composed:
            return self._member_for(len(digits)).format(digits)
        if self.is_currency:
            return _format_currency(digits, self.value)
        return _format_pattern(digits, self.value.pattern_for(len(digits)))

    def is_complete(self, text: str) -> bool:
        digits = self.digits(text)
        if self.is_composed:
            return self._member_for(len(digits)).is_complete(digits)
        if self.is_currency:
            return bool(digits.lstrip("0"))
        return len(digits) in self.value.capacities

    def to_decimal(self, text: str) -> Decimal | None:
        if not self.is_currency:
            return None
        digits = self.digits(text)
        if not digits:
            return None
        return Decimal(int(digits)).scaleb(-self.value.decimals)


def only_digits(text: str) -> str:
    return "".join(char for char in text if char.isdigit() and char.isascii())


def _format_pattern(digits: str, pattern: str) -> str:
    result: list[str] = []
    remaining = iter(digits)
    pending = ""
    for char in pattern:
        if char == _SLOT:
            digit = next(remaining, None)
            if digit is None:
                break
            result.append(pending + digit)
            pending = ""
        else:
            pending += char
    return "".join(result)


def _format_currency(digits: str, spec: CurrencySpec) -> str:
    digits = digits.lstrip("0")
    if not digits:
        return ""
    digits = digits.rjust(spec.decimals + 1, "0")
    integer, cents = digits[: -spec.decimals], digits[-spec.decimals:]
    groups = []
    while len(integer) > 3:
        groups.insert(0, integer[-3:])
        integer = integer[:-3]
    groups.insert(0, integer)
    return f"{spec.symbol} {spec.thousands.join(groups)}{spec.decimal}{cents}"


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
        if key is not None and not self._mask.is_currency and digits == only_digits(self._last):
            digits, before = self._drop_digit_next_to_separator(digits, before, key)
        formatted = self._mask.format(digits)
        if formatted != self._edit.text():
            self._edit.setText(formatted)
        self._last = formatted
        self._edit.setCursorPosition(self._position_after(formatted, before))

    @staticmethod
    def _drop_digit_next_to_separator(digits: str, before: int, key: int) -> tuple[str, int]:
        if key == Qt.Key.Key_Backspace and before > 0:
            return digits[: before - 1] + digits[before:], before - 1
        if key == Qt.Key.Key_Delete and before < len(digits):
            return digits[:before] + digits[before + 1:], before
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


class DSMaskable:

    def _mask_target(self) -> QLineEdit:
        raise NotImplementedError

    @property
    def mask(self) -> DSInputMask | None:
        handler = self.mask_handler
        return handler.mask if handler else None

    @property
    def mask_handler(self) -> DSMaskHandler | None:
        return getattr(self, "_ds_mask_handler", None)

    @property
    def raw_text(self) -> str:
        handler = self.mask_handler
        if handler is None:
            return self._mask_target().text()
        return handler.raw_text

    @property
    def is_complete(self) -> bool:
        handler = self.mask_handler
        if handler is None:
            return bool(self._mask_target().text())
        return handler.is_complete

    def set_mask(self, mask: DSInputMask | None) -> None:
        edit = self._mask_target()
        handler = self.mask_handler
        if handler is not None:
            handler.detach()
            handler.deleteLater()
            self._ds_mask_handler = None
            edit.setValidator(self._ds_saved_validator)
            if getattr(self, "_ds_placeholder_from_mask", False):
                edit.setPlaceholderText(self._ds_saved_placeholder)
            self._ds_placeholder_from_mask = False
        if mask is None:
            return
        self._ds_saved_validator = edit.validator()
        edit.setValidator(None)
        self._ds_saved_placeholder = edit.placeholderText()
        self._ds_mask_handler = DSMaskHandler(mask, edit)
        if not self._ds_saved_placeholder:
            edit.setPlaceholderText(self._ds_mask_handler.placeholder)
            self._ds_placeholder_from_mask = True

    def _format_through_mask(self, text: str) -> str:
        handler = self.mask_handler
        return handler.format(text) if handler else text

    def _release_mask_placeholder(self) -> None:
        self._ds_placeholder_from_mask = False
