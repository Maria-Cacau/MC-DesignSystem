"""Identificador de componente para testes de interface: mixin, sufixos das partes e nomes derivados."""

from .identifiable import (
    DSIdentifiable,
    ds_key_segment,
    ds_name_part,
    ds_part_name,
    ds_unique_segments,
)
from .part import DSIdentifierPart

__all__ = [
    "DSIdentifiable",
    "DSIdentifierPart",
    "ds_key_segment",
    "ds_name_part",
    "ds_part_name",
    "ds_unique_segments",
]
