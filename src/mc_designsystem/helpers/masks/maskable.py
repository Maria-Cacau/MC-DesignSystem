from PyQt6.QtWidgets import QLineEdit

from .handler import DSMaskHandler
from .types import DSInputMask


class DSMaskable:
    """Mixin de campos com máscara: o host chama `_init_maskable` no `__init__`."""

    def _init_maskable(self) -> None:
        self._mask_handler: DSMaskHandler | None = None
        self._saved_validator = None
        self._saved_placeholder = ""
        self._placeholder_from_mask = False

    def _mask_target(self) -> QLineEdit:
        raise NotImplementedError

    @property
    def mask(self) -> DSInputMask | None:
        handler = self.mask_handler
        return handler.mask if handler else None

    @property
    def mask_handler(self) -> DSMaskHandler | None:
        return self._mask_handler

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
            self._mask_handler = None
            edit.setValidator(self._saved_validator)
            if self._placeholder_from_mask:
                edit.setPlaceholderText(self._saved_placeholder)
            self._placeholder_from_mask = False
        if mask is None:
            return
        self._saved_validator = edit.validator()
        edit.setValidator(None)
        self._saved_placeholder = edit.placeholderText()
        self._mask_handler = DSMaskHandler(mask, edit)
        if not self._saved_placeholder:
            edit.setPlaceholderText(self._mask_handler.placeholder)
            self._placeholder_from_mask = True

    def _format_through_mask(self, text: str) -> str:
        handler = self.mask_handler
        return handler.format(text) if handler else text

    def _release_mask_placeholder(self) -> None:
        self._placeholder_from_mask = False
