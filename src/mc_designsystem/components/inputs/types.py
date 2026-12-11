from collections.abc import Hashable
from dataclasses import dataclass, field
from enum import Enum

from maria_cacau.design_system.v6.helpers import DSInputValidator


class DSInputType(Enum):
    TEXT    = "text"
    INTEGER = "integer"
    DECIMAL = "decimal"

    @property
    def validator(self) -> DSInputValidator | None:
        return _VALIDATORS.get(self)


_VALIDATORS = {
    DSInputType.INTEGER: DSInputValidator.INTEGER,
    DSInputType.DECIMAL: DSInputValidator.DECIMAL,
}


@dataclass(frozen=True)
class DSSelectOption:
    key:     Hashable
    text:    str
    enabled: bool = True
    code:    str | None = None


@dataclass(frozen=True)
class DSCheckboxOption:
    key:     Hashable
    text:    str = field(compare=False)
    enabled: bool = field(default=True, compare=False)
