"""Máscaras, seleção, hover, somente leitura, validadores, papéis de estilo e identificadores compartilhados pelos componentes."""

from .hover import DSHoverable
from .identifier import (
    DSIdentifiable,
    DSIdentifierPart,
    ds_apply_part_name,
    ds_key_segment,
    ds_part_name,
    ds_unique_segments,
)
from .masks import DSInputMask, DSMaskable, DSMaskHandler
from .read_only import DSReadOnly
from .selection import DSSelectable
from .style_role import DSStyleRole, ds_set_style_role, ds_style_selector
from .validators import DSInputValidator

__all__ = [
    "DSHoverable",
    "DSIdentifiable",
    "DSIdentifierPart",
    "DSInputMask",
    "DSInputValidator",
    "DSMaskHandler",
    "DSMaskable",
    "DSReadOnly",
    "DSSelectable",
    "DSStyleRole",
    "ds_apply_part_name",
    "ds_key_segment",
    "ds_part_name",
    "ds_set_style_role",
    "ds_style_selector",
    "ds_unique_segments",
]
