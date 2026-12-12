from mc_designsystem.tokens import DSPalette


class DSPaletteable:
    """Mixin de componentes coloridos por paleta: guarda a paleta e chama `_apply_palette` ao trocá-la."""

    @property
    def palette(self) -> DSPalette:
        return self._palette

    def set_palette(self, palette: DSPalette | None) -> None:
        """`None` volta à paleta padrão do componente."""
        self._palette = palette or self._default_palette()
        self._apply_palette()

    def _setup_palette(self, palette: DSPalette | None) -> None:
        self._palette = palette or self._default_palette()

    def _default_palette(self) -> DSPalette:
        return DSPalette()

    def _apply_palette(self) -> None:
        pass
