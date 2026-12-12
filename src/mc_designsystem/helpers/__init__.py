"""Máscaras, seleção, validadores, barra de rolagem, papéis de estilo e identificadores compartilhados pelos componentes."""

from .identifier import (
    DSIdentifiable,
    DSIdentifierPart,
    ds_key_segment,
    ds_name_part,
    ds_part_name,
    ds_unique_segments,
)
from .masks import DSInputMask, DSMaskable, DSMaskHandler
from .scrollbar import DSScrollBar, ds_scrollbar_setup, ds_scrollbar_style
from .selection import DSSelectable
from .style_role import DSStyleRole, ds_set_style_role, ds_style_selector
from .validators import DSInputValidator

__all__ = [
    "DSIdentifiable",
    "DSIdentifierPart",
    "DSInputMask",
    "DSInputValidator",
    "DSMaskHandler",
    "DSMaskable",
    "DSScrollBar",
    "DSSelectable",
    "DSStyleRole",
    "ds_key_segment",
    "ds_name_part",
    "ds_part_name",
    "ds_scrollbar_setup",
    "ds_scrollbar_style",
    "ds_set_style_role",
    "ds_style_selector",
    "ds_unique_segments",
]
