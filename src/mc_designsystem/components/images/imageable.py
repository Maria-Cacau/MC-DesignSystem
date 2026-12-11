from .image import DSImage


class DSImageable:
    """Mixin de componentes que exibem um DSImage opcional: guarda a imagem e chama `_apply_image` ao trocá-la."""

    def _init_imageable(self, image: DSImage | None) -> None:
        self._image = image

    @property
    def image(self) -> DSImage | None:
        return self._image

    def set_image(self, image: DSImage | None) -> None:
        self._image = image
        self._apply_image()

    def _apply_image(self) -> None:
        pass
