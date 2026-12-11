from PyQt6.QtWidgets import QLineEdit

from .handler import DSMaskHandler
from .types import DSInputMask


class DSMaskable:

    def _mask_target(self) -> QLineEdit:
        raise NotImplementedError

    @property
    def mask(self) -> DSInputMask | None:
        handler = self.mask_handler
        return handler.mask if handler else None

    @property
    def mask_handler(self) -> DSMaskHandler | None:
        return getattr(self, "_ds_mask_handler", None)

    @property
    def raw_text(self) -> str:
        handler = self.mask_handler
        if handler is None:
            return self._mask_target().text()
        return handler.raw_text

    @property
    def is_complete(self) -> bool:
        handler = self.mask_handler
        if handler is None:
            return bool(self._mask_target().text())
        return handler.is_complete

    def set_mask(self, mask: DSInputMask | None) -> None:
        edit = self._mask_target()
        handler = self.mask_handler
        if handler is not None:
            handler.detach()
            handler.deleteLater()
            self._ds_mask_handler = None
            edit.setValidator(self._ds_saved_validator)
            if getattr(self, "_ds_placeholder_from_mask", False):
                edit.setPlaceholderText(self._ds_saved_placeholder)
            self._ds_placeholder_from_mask = False
        if mask is None:
            return
        self._ds_saved_validator = edit.validator()
        edit.setValidator(None)
        self._ds_saved_placeholder = edit.placeholderText()
        self._ds_mask_handler = DSMaskHandler(mask, edit)
        if not self._ds_saved_placeholder:
            edit.setPlaceholderText(self._ds_mask_handler.placeholder)
            self._ds_placeholder_from_mask = True

    def _format_through_mask(self, text: str) -> str:
        handler = self.mask_handler
        return handler.format(text) if handler else text

    def _release_mask_placeholder(self) -> None:
        self._ds_placeholder_from_mask = False
