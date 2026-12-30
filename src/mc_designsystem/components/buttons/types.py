"""Tipos visuais e regras de largura do `DSButton`."""

from enum import Enum


class DSButtonType(Enum):
    """Aparência do botão: define altura, cores e largura mínima.

    `TEXT` é só o texto (e o ícone, se houver), sem fundo, borda, respiro nem largura mínima.
    """

    PRIMARY = "primary"
    SECONDARY = "secondary"
    DESTRUCTIVE = "destructive"
    ICON = "icon"
    TEXT = "text"

    @property
    def height(self) -> int:
        """Altura fixa, em pixels."""
        match self:
            case (
                DSButtonType.PRIMARY | DSButtonType.SECONDARY | DSButtonType.DESTRUCTIVE
            ):
                return 30
            case DSButtonType.ICON:
                return 30  # quadrado: height == width
            case DSButtonType.TEXT:
                return 20

    @property
    def is_square(self) -> bool:
        """Se o botão é quadrado (largura igual à altura), como o de ícone."""
        return self is DSButtonType.ICON

    @property
    def min_width(self) -> int | None:
        """Largura mínima no modo `DSButtonWidth.DEFAULT`."""
        match self:
            case DSButtonType.ICON:
                return self.height
            case DSButtonType.TEXT:
                return None
            case _:
                return 120  # mínimo recomendado pra botões de comando (Fluent/WinUI3)


class DSButtonWidth(Enum):
    """Regra de largura do botão.

    `DEFAULT` respeita a largura mínima do `DSButtonType`; `AUTO` ajusta a largura ao texto, com um
    piso menor — o modo para botões lado a lado, como a faixa de um diálogo. `DSButtonType.TEXT`
    ignora os dois: a largura dele é sempre a do conteúdo.
    """

    DEFAULT = "default"
    AUTO = "auto"

    @property
    def min_width(self) -> int | None:
        """Piso próprio do modo; `None` quando o piso vem do `DSButtonType`."""
        match self:
            case DSButtonWidth.DEFAULT:
                return None  # piso vem do DSButtonType
            case DSButtonWidth.AUTO:
                return 64

    @property
    def fits_text(self) -> bool:
        """Se a largura acompanha o texto."""
        return self is DSButtonWidth.AUTO
