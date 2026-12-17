"""Mixin de arredondamento dos componentes."""

from mc_designsystem.tokens import DSCorner


class DSRoundable:
    """Mixin de componentes com cantos arredondados.

    O componente chama `_setup_corner` no construtor e sobrescreve `_apply_radius` para redesenhar.
    `set_corner` usa um dos níveis de `DSCorner`; `set_radius` aceita qualquer valor, como
    `LAYOUT.radius8`. O desenho limita o raio à metade da altura.
    """

    @property
    def radius(self) -> int:
        """Raio em uso, em px."""
        return self._radius

    def set_corner(self, corner: DSCorner) -> None:
        """Usa o raio de um nível de `DSCorner`."""
        self.set_radius(corner.radius)

    def set_radius(self, radius: int) -> None:
        """Usa um raio livre, em px; negativo vira 0."""
        self._radius = max(0, radius)
        self._apply_radius()

    def _setup_corner(self, corner: DSCorner) -> None:
        self._radius = corner.radius

    def _apply_radius(self) -> None:
        pass
