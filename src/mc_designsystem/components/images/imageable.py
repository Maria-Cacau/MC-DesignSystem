from .image import DSImage


class DSImageable:
    """Mixin de componentes que exibem um DSImage opcional: guarda a imagem e chama `_apply_image` ao trocá-la."""

    @property
    def image(self) -> DSImage | None:
        return getattr(self, "_ds_image", None)

    def set_image(self, image: DSImage | None) -> None:
        self._ds_image = image
        self._apply_image()

    def _apply_image(self) -> None:
        pass
