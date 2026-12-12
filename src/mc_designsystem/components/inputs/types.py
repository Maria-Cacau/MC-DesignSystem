"""Tipos de conteúdo aceitos por um campo de texto."""

from enum import Enum

from mc_designsystem.helpers import DSInputValidator


class DSInputType(Enum):
    """Tipo de conteúdo do `DSTextInput`; `INTEGER` e `DECIMAL` restringem o que pode ser digitado."""

    TEXT = "text"
    INTEGER = "integer"
    DECIMAL = "decimal"

    @property
    def validator(self) -> DSInputValidator | None:
        """Validador que restringe a digitação, ou `None` para texto livre."""
        return _VALIDATORS.get(self)


_VALIDATORS = {
    DSInputType.INTEGER: DSInputValidator.INTEGER,
    DSInputType.DECIMAL: DSInputValidator.DECIMAL,
}
