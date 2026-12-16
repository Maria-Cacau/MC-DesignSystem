"""Mixin de paleta dos componentes."""

from mc_designsystem.tokens import DSPalette

_DEFAULT_PALETTE = DSPalette()


class DSPaletteable:
    """Mixin de componentes coloridos por uma `DSPalette`.

    O componente chama `_setup_palette` no construtor, sobrescreve `_apply_palette` para recolorir
    o que desenha e, se tiver paleta padrão própria, `_default_palette`. `set_palette` troca a paleta
    e dispara `_apply_palette`.
    """

    @property
    def palette(self) -> DSPalette:
        """Paleta em uso."""
        return self._palette

    def set_palette(self, palette: DSPalette | None) -> None:
        """Troca a paleta e recolore o componente; `None` volta à paleta padrão dele."""
        self._palette = palette or self._default_palette()
        self._apply_palette()

    def _setup_palette(self, palette: DSPalette | None) -> None:
        self._palette = palette or self._default_palette()

    def _default_palette(self) -> DSPalette:
        return _DEFAULT_PALETTE

    def _apply_palette(self) -> None:
        pass
