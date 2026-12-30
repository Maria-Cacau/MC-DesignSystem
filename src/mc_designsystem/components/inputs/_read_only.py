"""Modo somente leitura dos campos de texto."""


class _DSReadOnly:
    """Mixin dos campos de texto que podem ser só para leitura.

    O texto segue na cor normal, selecionável e copiável; a moldura usa o fundo `surface_subtle` e
    não destaca o foco.
    """

    @property
    def read_only(self) -> bool:
        """Se a pessoa não pode editar o texto; o código continua podendo."""
        return self._editor.isReadOnly()

    def set_read_only(self, read_only: bool) -> None:
        """Liga ou desliga o modo somente leitura."""
        self._editor.setReadOnly(read_only)
        self._frame.set_read_only(read_only)
