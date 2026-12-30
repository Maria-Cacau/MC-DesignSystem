"""Tipos usados pelos campos: conteúdo aceito e botões da lista de busca."""

from collections.abc import Callable, Hashable
from dataclasses import dataclass
from enum import Enum

from mc_designsystem.helpers import DSInputValidator

from ..images import DSImage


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


@dataclass(frozen=True)
class DSSelectCTA:
    """Botão exibido como linha na lista de busca do `DSSelectInput`, identificado por `key`.

    `text` é o rótulo ou uma função que o monta com o texto digitado, sem espaços nas pontas; rótulo
    vazio ou `None` esconde o botão. Por padrão ele só aparece quando a busca não encontra nada; com
    `always_shown`, aparece sempre que a lista abre, depois dos resultados.
    """

    key: Hashable
    text: str | Callable[[str], str | None]
    image: DSImage | None = None
    always_shown: bool = False

    def label(self, typed: str) -> str | None:
        """Rótulo do botão para o texto digitado, ou `None` quando ele não deve aparecer."""
        text = self.text if isinstance(self.text, str) else self.text(typed)
        return text or None
