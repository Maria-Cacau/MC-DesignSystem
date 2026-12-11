from dataclasses import dataclass, field
from enum import Enum

from maria_cacau.design_system.v6.components.types import DSOption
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
class DSSelectOption(DSOption):
    """Opção do `DSSelectInput`, com `code` opcional exibido junto ao texto."""

    code: str | None = field(default=None, compare=False)
