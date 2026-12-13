from collections.abc import Hashable

from PyQt6.QtWidgets import QLabel, QWidget

from mc_designsystem.helpers import (
    DSIdentifiable,
    DSIdentifierPart,
    ds_apply_part_name,
    ds_unique_segments,
)


class IdentifiableHostMock(DSIdentifiable, QWidget):
    """Minimal DSIdentifiable host: one field part and one item per key, named on every apply."""

    _IDENTIFIER_PARTS = (DSIdentifierPart.FIELD, DSIdentifierPart.ITEM)

    def __init__(self, keys: tuple[Hashable, ...] = (), identifier: str | None = None):
        super().__init__()
        self.field = QLabel(self)
        self.keys = keys
        self.items = {key: QLabel(self) for key in keys}
        self._init_identifier(identifier)

    def _apply_identifier(self, identifier):
        super()._apply_identifier(identifier)
        ds_apply_part_name(self.field, identifier, DSIdentifierPart.FIELD)
        if identifier is not None:
            ds_unique_segments(list(self.keys))
        for key in self.keys:
            ds_apply_part_name(self.items[key], identifier, DSIdentifierPart.ITEM, key)
