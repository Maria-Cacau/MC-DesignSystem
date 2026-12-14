"""Especificações e tipos das máscaras de entrada."""

from dataclasses import dataclass
from decimal import Decimal
from enum import Enum

_SLOT = "0"


@dataclass(frozen=True)
class DSDigitSpec:
    """Máscara de dígitos por padrão, onde cada `0` é um dígito (ex.: `000.000.000-00`).

    Com vários `patterns`, vale o menor que comporta a quantidade digitada (telefone fixo e celular).
    """

    patterns: tuple[str, ...]
    placeholder: str

    @property
    def capacities(self) -> tuple[int, ...]:
        """Quantidade de dígitos que cada padrão comporta."""
        return tuple(pattern.count(_SLOT) for pattern in self.patterns)

    @property
    def max_digits(self) -> int:
        """Maior quantidade de dígitos aceita."""
        return max(self.capacities)

    def pattern_for(self, digit_count: int) -> str:
        """Menor padrão que comporta `digit_count` dígitos; o último se nenhum comportar."""
        for pattern, capacity in zip(self.patterns, self.capacities, strict=False):
            if digit_count <= capacity:
                return pattern
        return self.patterns[-1]


@dataclass(frozen=True)
class DSCurrencySpec:
    """Máscara monetária: símbolo, separadores, casas decimais e limite de dígitos.

    Os dígitos digitados preenchem da direita para a esquerda, como em um terminal de pagamento.
    """

    symbol: str
    thousands: str
    decimal: str
    decimals: int
    max_digits: int = 12

    @property
    def placeholder(self) -> str:
        """Valor zerado no formato da moeda (ex.: `R$ 0,00`)."""
        return f"{self.symbol} 0{self.decimal}{'0' * self.decimals}"


@dataclass(frozen=True)
class DSComposedSpec:
    """Máscara que alterna entre outras pelo tamanho digitado; `members` são os nomes dos membros de `DSInputMask`."""

    members: tuple[str, ...]


class DSInputMask(Enum):
    """Máscara de entrada brasileira, aplicada a um `QLineEdit` por `DSMaskHandler`.

    `CPF_CNPJ` alterna entre as máscaras de CPF e CNPJ conforme a quantidade de dígitos; `CURRENCY_BRL`
    formata valores em reais e permite obter o `Decimal` com `to_decimal`.
    """

    CPF = DSDigitSpec(("000.000.000-00",), "000.000.000-00")
    CNPJ = DSDigitSpec(("00.000.000/0000-00",), "00.000.000/0000-00")
    CEP = DSDigitSpec(("00000-000",), "00000-000")
    PHONE = DSDigitSpec(("(00) 0000-0000", "(00) 00000-0000"), "(00) 00000-0000")
    CURRENCY_BRL = DSCurrencySpec("R$", ".", ",", 2)
    CPF_CNPJ = DSComposedSpec(("CPF", "CNPJ"))

    @property
    def spec(self) -> DSDigitSpec | DSCurrencySpec | DSComposedSpec:
        """Especificação da máscara."""
        return self.value

    @property
    def is_composed(self) -> bool:
        """Se a máscara alterna entre outras (`CPF_CNPJ`)."""
        return isinstance(self.value, DSComposedSpec)

    @property
    def members(self) -> tuple["DSInputMask", ...]:
        """Máscaras que compõem uma máscara composta."""
        return tuple(DSInputMask[name] for name in self.value.members)

    def _member_for(self, digit_count: int) -> "DSInputMask":
        members = self.members
        for member in members:
            if digit_count <= member.max_digits:
                return member
        return members[-1]

    @property
    def is_currency(self) -> bool:
        """Se a máscara é monetária."""
        return isinstance(self.value, DSCurrencySpec)

    @property
    def placeholder(self) -> str:
        """Texto de exemplo da máscara; na composta, o do primeiro membro."""
        if self.is_composed:
            return self.members[0].placeholder
        return self.value.placeholder

    @property
    def max_digits(self) -> int:
        """Maior quantidade de dígitos que a máscara aceita."""
        if self.is_composed:
            return max(member.max_digits for member in self.members)
        return self.value.max_digits

    def digits(self, text: str) -> str:
        """Só os dígitos de `text`, limitados a `max_digits`."""
        return only_digits(text)[: self.max_digits]

    def format(self, text: str) -> str:
        """`text` formatado pela máscara, a partir de seus dígitos."""
        digits = self.digits(text)
        if self.is_composed:
            return self._member_for(len(digits)).format(digits)
        if self.is_currency:
            return _format_currency(digits, self.value)
        return _format_pattern(digits, self.value.pattern_for(len(digits)))

    def is_complete(self, text: str) -> bool:
        """Se `text` tem os dígitos que a máscara exige; na monetária, se o valor é maior que zero."""
        digits = self.digits(text)
        if self.is_composed:
            return self._member_for(len(digits)).is_complete(digits)
        if self.is_currency:
            return bool(digits.lstrip("0"))
        return len(digits) in self.value.capacities

    def to_decimal(self, text: str) -> Decimal | None:
        """Valor de `text` como `Decimal`; `None` se a máscara não é monetária ou não há dígitos."""
        if not self.is_currency:
            return None
        digits = self.digits(text)
        if not digits:
            return None
        return Decimal(int(digits)).scaleb(-self.value.decimals)


def only_digits(text: str) -> str:
    """Só os dígitos ASCII de `text`."""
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
    integer, cents = digits[: -spec.decimals], digits[-spec.decimals :]
    groups = []
    while len(integer) > 3:
        groups.insert(0, integer[-3:])
        integer = integer[:-3]
    groups.insert(0, integer)
    return f"{spec.symbol} {spec.thousands.join(groups)}{spec.decimal}{cents}"
