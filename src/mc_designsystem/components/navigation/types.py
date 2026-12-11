from collections.abc import Hashable, Sequence
from dataclasses import dataclass

from PyQt6.QtGui import QColor

from maria_cacau.design_system.v6.tokens import DSIcon


@dataclass(frozen=True)
class DSNavItem:
    """Descrição de um item da sidebar. `key` é qualquer hashável (ex.: membro de Enum)."""

    key:       Hashable
    text:      str
    icon:      DSIcon | None = None
    tag:       str | None = None
    tag_color: QColor | None = None
    enabled:   bool = True


@dataclass(frozen=True)
class DSNavGroup:
    """Grupo de itens. `title=None` agrupa sem rótulo."""

    title: str | None
    items: Sequence[DSNavItem]
