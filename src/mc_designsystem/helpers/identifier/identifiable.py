"""Mixin de identificador: nome estável do componente e das suas partes para testes de interface."""

import re
from collections.abc import Hashable
from enum import Enum
from typing import ClassVar

from PyQt6.QtWidgets import QWidget

from .part import DSIdentifierPart

_SEPARATOR = "."
_FORMAT = re.compile(r"[a-z0-9_]+(\.[a-z0-9_]+)*")
_INVALID_CHARACTERS = re.compile(r"[^a-z0-9_]")


def ds_key_segment(key: Hashable) -> str:
    """Segmento de nome de uma chave de coleção.

    `Enum` vira o nome do membro em minúsculas, `str` é reduzida a `[a-z0-9_]` (o que sobra vira `_`)
    e `int` vira o próprio número. Qualquer outro tipo, ou uma `str` vazia, levanta `ValueError`:
    o design system não inventa nome para o que não sabe nomear.
    """
    if isinstance(key, Enum):
        return key.name.lower()
    if isinstance(key, str):
        if not key:
            raise ValueError("No identifier segment for an empty key")
        return _INVALID_CHARACTERS.sub("_", key.lower())
    if isinstance(key, int) and not isinstance(key, bool):
        return str(key)
    raise ValueError(f"No identifier segment for key {key!r} ({type(key).__name__})")


def ds_part_name(identifier: str | None, *segments: Hashable) -> str | None:
    """Nome de uma parte: `identifier` e os `segments` unidos por `.`; sem identificador, `None`.

    Cada segmento é um `DSIdentifierPart` ou a chave de um elemento de coleção.
    """
    if identifier is None:
        return None
    return _SEPARATOR.join((identifier, *(ds_key_segment(s) for s in segments)))


def ds_apply_part_name(
    widget: QWidget, identifier: str | None, *segments: Hashable
) -> None:
    """Dá ao widget o nome da parte (`objectName` e `accessibleIdentifier`); sem identificador, limpa."""
    name = ds_part_name(identifier, *segments) or ""
    widget.setObjectName(name)
    widget.setAccessibleIdentifier(name)


def ds_unique_segments(keys: list[Hashable]) -> list[str]:
    """Segmentos das chaves, na mesma ordem; dois segmentos iguais levantam `ValueError`."""
    segments = [ds_key_segment(key) for key in keys]
    if len(set(segments)) != len(segments):
        raise ValueError(f"Keys collide as identifier segments: {keys!r}")
    return segments


class DSIdentifiable:
    """Mixin de componentes com identificador para testes de interface.

    O identificador é a raiz do nome (`customer`); cada parte interna leva um sufixo de
    `DSIdentifierPart` (`customer.field`, `customer.error`) e as partes de coleção, a chave do
    elemento (`orders_nav.item.orders`). O formato é `[a-z0-9_]` em segmentos separados por `.`.

    O componente chama `_init_identifier` no fim do construtor, depois de criar as partes (sem
    identificador, nada é nomeado), e um componente com partes próprias não repassa o identificador
    à classe base, que as aplicaria antes de existirem. Ele declara em
    `_IDENTIFIER_PARTS` os sufixos que nomeia e sobrescreve `_apply_identifier` para nomeá-las,
    chamando `super()` para nomear a raiz. `set_identifier` troca o identificador (`None` remove
    todos os nomes) e reaplica; componentes cujas partes mudam com o conteúdo reaplicam também ao
    reconstruí-las. O nome só aparece no `objectName` e no `accessibleIdentifier`: o `accessibleName`
    fica livre para o texto que o leitor de tela fala.
    """

    _IDENTIFIER_PARTS: ClassVar[tuple[DSIdentifierPart, ...]] = ()
    _identifier: str | None = None

    def _init_identifier(self, identifier: str | None) -> None:
        if identifier is not None:
            self.set_identifier(identifier)

    @property
    def identifier(self) -> str | None:
        """Identificador do componente, ou `None` quando não há."""
        return self._identifier

    def set_identifier(self, identifier: str | None) -> None:
        """Define o identificador e renomeia o componente e as partes; `None` remove os nomes.

        Levanta `ValueError` se o formato for inválido ou se duas chaves gerarem o mesmo nome.
        """
        if identifier is not None and not _FORMAT.fullmatch(identifier):
            raise ValueError(
                f"Invalid identifier {identifier!r}: use [a-z0-9_] segments separated by '.'"
            )
        self._identifier = identifier
        self._apply_identifier(identifier)

    def _apply_identifier(self, identifier: str | None) -> None:
        ds_apply_part_name(self, identifier)
