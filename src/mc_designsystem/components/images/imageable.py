"""Mixin dos componentes que exibem uma imagem."""

from .image import DSImage


class DSImageable:
    """Mixin de componentes que exibem uma `DSImage` opcional.

    O componente chama `_init_imageable` no construtor e sobrescreve `_apply_image` para redesenhar
    quando a imagem muda. `set_image` troca a imagem e dispara `_apply_image`.
    """

    def _init_imageable(self, image: DSImage | None) -> None:
        self._image = image

    @property
    def image(self) -> DSImage | None:
        """Imagem exibida; `None` quando não há."""
        return self._image

    def set_image(self, image: DSImage | None) -> None:
        """Troca a imagem e reaplica a exibição; `None` a remove."""
        self._image = image
        self._apply_image()

    def _apply_image(self) -> None:
        pass
