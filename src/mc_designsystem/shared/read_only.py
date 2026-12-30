"""Mixin do modo somente leitura."""


class DSReadOnly:
    """Mixin de componentes que a pessoa pode só ler, sem editar.

    O host sobrescreve `_on_read_only_changed`, chamado a cada mudança, para bloquear a edição e
    ajustar a aparência; por padrão o gancho só redesenha o widget. O código continua podendo mudar
    o valor. É diferente de desabilitar: o conteúdo segue legível e pode receber foco.
    O host lista o mixin antes da classe Qt nas bases.
    """

    _read_only = False

    @property
    def read_only(self) -> bool:
        """Se a pessoa não pode editar o conteúdo; o código continua podendo."""
        return self._read_only

    def set_read_only(self, read_only: bool) -> None:
        """Liga ou desliga o modo somente leitura."""
        if read_only == self._read_only:
            return
        self._read_only = read_only
        self._on_read_only_changed()

    def _on_read_only_changed(self) -> None:
        self.update()
