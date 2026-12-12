"""Stories of DSSectionHeader (components/headers/section_header.py)."""

from PyQt6.QtCore import QSize

from mc_designsystem.components import DSButton, DSButtonType, DSSectionHeader
from tests.support.story import DSStory, DSStoryState

COMPONENT = DSSectionHeader
DECLARED_STATES = frozenset({DSStoryState.DEFAULT})
PENDING = []
_SIZE = QSize(420, 90)
_DEFAULT = DSStoryState.DEFAULT


def _header(with_actions: bool) -> DSSectionHeader:
    header = DSSectionHeader("Pedidos em aberto")
    header.setFixedWidth(380)
    if with_actions:
        header.add_action(DSButton("Exportar", DSButtonType.SECONDARY))
        header.add_action(DSButton("Novo pedido"))
    return header


STORIES = [
    DSStory(DSSectionHeader, "title-only", _DEFAULT, lambda: _header(False), _SIZE),
    DSStory(DSSectionHeader, "with-actions", _DEFAULT, lambda: _header(True), _SIZE),
]
