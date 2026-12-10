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


class DSAreaHeight(Enum):
    AUTO  = "auto"
    FIXED = "fixed"
