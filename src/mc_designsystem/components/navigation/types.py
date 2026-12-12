"""Tipos que descrevem os itens e grupos do `DSSidebar`."""

from collections.abc import Hashable, Sequence
from dataclasses import dataclass

from PyQt6.QtGui import QColor

from ..images.image import DSImage


@dataclass(frozen=True)
class DSNavItem:
    """Descrição de um item da sidebar. `key` é qualquer hashável (ex.: membro de Enum)."""

    key: Hashable
    text: str
    image: DSImage | None = None
    tag: str | None = None
    tag_color: QColor | None = None
    enabled: bool = True


@dataclass(frozen=True)
class DSNavGroup:
    """Grupo de itens. `title=None` agrupa sem rótulo."""

    title: str | None
    items: Sequence[DSNavItem]
