from dataclasses import dataclass
from decimal import Decimal
from enum import Enum

_SLOT = "0"


@dataclass(frozen=True)
class DSDigitSpec:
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
class DSCurrencySpec:
    symbol:     str
    thousands:  str
    decimal:    str
    decimals:   int
    max_digits: int = 12

    @property
    def placeholder(self) -> str:
        return f"{self.symbol} 0{self.decimal}{'0' * self.decimals}"


@dataclass(frozen=True)
class DSComposedSpec:
    members: tuple[str, ...]


class DSInputMask(Enum):
    CPF          = DSDigitSpec(("000.000.000-00",), "000.000.000-00")
    CNPJ         = DSDigitSpec(("00.000.000/0000-00",), "00.000.000/0000-00")
    CEP          = DSDigitSpec(("00000-000",), "00000-000")
    PHONE        = DSDigitSpec(("(00) 0000-0000", "(00) 00000-0000"), "(00) 00000-0000")
    CURRENCY_BRL = DSCurrencySpec("R$", ".", ",", 2)
    CPF_CNPJ     = DSComposedSpec(("CPF", "CNPJ"))

    @property
    def spec(self) -> DSDigitSpec | DSCurrencySpec | DSComposedSpec:
        return self.value

    @property
    def is_composed(self) -> bool:
        return isinstance(self.value, DSComposedSpec)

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
        return isinstance(self.value, DSCurrencySpec)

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


def _format_currency(digits: str, spec: DSCurrencySpec) -> str:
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
