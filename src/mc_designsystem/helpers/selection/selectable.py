from collections.abc import Hashable, Iterable, Sequence
from dataclasses import replace

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from maria_cacau.design_system.v6.components.types import DSOption


class DSSelectable:

    @property
    def options(self) -> tuple["DSOption", ...]:
        return tuple(getattr(self, "_ds_options", ()))

    @property
    def selected_options(self) -> tuple["DSOption", ...]:
        chosen = getattr(self, "_ds_selected", set())
        return tuple(option for option in self.options if option.key in chosen)

    @property
    def multiple(self) -> bool:
        return getattr(self, "_ds_multiple", True)

    @property
    def allow_empty(self) -> bool:
        return getattr(self, "_ds_allow_empty", True)

    def set_options(self, options: Sequence["DSOption"]) -> None:
        keys = [option.key for option in options]
        if len(set(keys)) != len(keys):
            raise ValueError(f"Duplicate option keys: {keys!r}")
        previous = self.selected_options
        self._ds_options = list(options)
        self._ds_selected = set()
        self._on_options_changed()
        if previous:
            self.selection_changed.emit(())

    def is_selected(self, option: "DSOption | Hashable") -> bool:
        key = self._ds_key(option)
        self._ds_index_of(key)
        return key in getattr(self, "_ds_selected", set())

    def is_enabled(self, option: "DSOption | Hashable") -> bool:
        key = self._ds_key(option)
        return self._ds_options[self._ds_index_of(key)].enabled

    def toggle(self, option: "DSOption | Hashable") -> None:
        key = self._ds_key(option)
        if not self.is_enabled(key):
            return
        chosen = self._ds_selected_set()
        if key in chosen:
            self._ds_apply(chosen - {key})
        elif self.multiple:
            self._ds_apply(chosen | {key})
        else:
            self._ds_apply({key})

    def set_selected(self, options: Iterable["DSOption | Hashable"]) -> None:
        requested = [key for key in map(self._ds_key, options) if self.is_enabled(key)]
        if not self.multiple:
            requested = requested[:1]
        self._ds_apply(set(requested))

    def set_option_enabled(self, option: "DSOption | Hashable", enabled: bool) -> None:
        index = self._ds_index_of(self._ds_key(option))
        self._ds_options[index] = replace(self._ds_options[index], enabled=enabled)
        self._on_options_changed()

    def set_multiple(self, multiple: bool) -> None:
        self._ds_multiple = multiple
        if not multiple:
            self._ds_apply({option.key for option in self.selected_options[:1]}, enforce_empty=False)

    def set_allow_empty(self, allow_empty: bool) -> None:
        self._ds_allow_empty = allow_empty

    def _on_selection_changed(self) -> None:
        pass

    def _on_options_changed(self) -> None:
        pass

    @staticmethod
    def _ds_key(option: "DSOption | Hashable") -> Hashable:
        return getattr(option, "key", option)

    def _ds_selected_set(self) -> set[Hashable]:
        return set(getattr(self, "_ds_selected", set()))

    def _ds_apply(self, chosen: set[Hashable], enforce_empty: bool = True) -> None:
        if enforce_empty and not chosen and not self.allow_empty:
            return
        if chosen == self._ds_selected_set():
            return
        self._ds_selected = chosen
        self._on_selection_changed()
        self.selection_changed.emit(self.selected_options)

    def _ds_index_of(self, key: Hashable) -> int:
        for index, option in enumerate(getattr(self, "_ds_options", ())):
            if option.key == key:
                return index
        raise ValueError(f"Unknown option key: {key!r}")
