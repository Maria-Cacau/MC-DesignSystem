from maria_cacau.design_system.v6.tokens import DSPalette


class DSPaletteable:
    """Mixin de componentes coloridos por paleta: guarda a paleta e chama `_apply_palette` ao trocá-la."""

    @property
    def palette(self) -> DSPalette:
        return self._ds_palette

    def set_palette(self, palette: DSPalette | None) -> None:
        """`None` volta à paleta padrão do app."""
        self._ds_palette = palette or DSPalette()
        self._apply_palette()

    def _setup_palette(self, palette: DSPalette | None) -> None:
        self._ds_palette = palette or DSPalette()

    def _apply_palette(self) -> None:
        pass
