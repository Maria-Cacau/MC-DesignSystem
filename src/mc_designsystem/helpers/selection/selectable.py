from collections.abc import Hashable, Iterable, Sequence
from dataclasses import replace
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from mc_designsystem.components.types import DSOption


class DSSelectable:
    """Mixin de componentes com opções selecionáveis: o host chama `_init_selectable` no `__init__`."""

    def _init_selectable(
        self, options: Sequence["DSOption"], multiple: bool, allow_empty: bool
    ) -> None:
        self._options = list(options)
        self._selected: set[Hashable] = set()
        self._multiple = multiple
        self._allow_empty = allow_empty

    @property
    def options(self) -> tuple["DSOption", ...]:
        return tuple(self._options)

    @property
    def selected_options(self) -> tuple["DSOption", ...]:
        chosen = self._selected
        return tuple(option for option in self.options if option.key in chosen)

    @property
    def multiple(self) -> bool:
        return self._multiple

    @property
    def allow_empty(self) -> bool:
        return self._allow_empty

    def set_options(self, options: Sequence["DSOption"]) -> None:
        keys = [option.key for option in options]
        if len(set(keys)) != len(keys):
            raise ValueError(f"Duplicate option keys: {keys!r}")
        previous = self.selected_options
        self._options = list(options)
        self._selected = set()
        self._on_options_changed()
        if previous:
            self.selection_changed.emit(())

    def is_selected(self, option: "DSOption | Hashable") -> bool:
        key = self._option_key(option)
        self._option_index(key)
        return key in self._selected

    def is_enabled(self, option: "DSOption | Hashable") -> bool:
        key = self._option_key(option)
        return self._options[self._option_index(key)].enabled

    def toggle(self, option: "DSOption | Hashable") -> None:
        key = self._option_key(option)
        if not self.is_enabled(key):
            return
        chosen = self._selected_keys()
        if key in chosen:
            self._apply_selection(chosen - {key})
        elif self.multiple:
            self._apply_selection(chosen | {key})
        else:
            self._apply_selection({key})

    def set_selected(self, options: Iterable["DSOption | Hashable"]) -> None:
        requested = [
            key for key in map(self._option_key, options) if self.is_enabled(key)
        ]
        if not self.multiple:
            requested = requested[:1]
        self._apply_selection(set(requested))

    def set_option_enabled(self, option: "DSOption | Hashable", enabled: bool) -> None:
        index = self._option_index(self._option_key(option))
        self._options[index] = replace(self._options[index], enabled=enabled)
        self._on_options_changed()

    def set_multiple(self, multiple: bool) -> None:
        self._multiple = multiple
        if not multiple:
            self._apply_selection(
                {option.key for option in self.selected_options[:1]},
                enforce_empty=False,
            )

    def set_allow_empty(self, allow_empty: bool) -> None:
        self._allow_empty = allow_empty

    def _on_selection_changed(self) -> None:
        pass

    def _on_options_changed(self) -> None:
        pass

    @staticmethod
    def _option_key(option: "DSOption | Hashable") -> Hashable:
        return getattr(option, "key", option)

    def _selected_keys(self) -> set[Hashable]:
        return set(self._selected)

    def _apply_selection(
        self, chosen: set[Hashable], enforce_empty: bool = True
    ) -> None:
        if enforce_empty and not chosen and not self.allow_empty:
            return
        if chosen == self._selected_keys():
            return
        self._selected = chosen
        self._on_selection_changed()
        self.selection_changed.emit(self.selected_options)

    def _option_index(self, key: Hashable) -> int:
        for index, option in enumerate(self._options):
            if option.key == key:
                return index
        raise ValueError(f"Unknown option key: {key!r}")
