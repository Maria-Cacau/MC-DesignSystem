"""Avatar com título e subtítulo ao lado."""

from PyQt6.QtWidgets import QHBoxLayout, QVBoxLayout, QWidget

from mc_designsystem.helpers import (
    DSIdentifiable,
    DSIdentifierPart,
    ds_part_name,
)
from mc_designsystem.tokens import LAYOUT, DSLabelStyle, DSPalette

from ..images.image import DSImage
from ..images.imageable import DSImageable
from ..label import DSLabel
from ..palette import DSPaletteable
from .avatar import DSAvatar

_GAP = LAYOUT.space10


class DSAvatarProfile(DSPaletteable, DSImageable, DSIdentifiable, QWidget):
    """Avatar com título e subtítulo ao lado, na horizontal.

    O subtítulo é opcional. Sem margens próprias: quem hospeda define o espaçamento.

    Quando usar:
        - Para identificar a pessoa ou loja com nome, como no topo da `DSSidebar`.

    Quando evitar:
        - Quando o nome já está ao lado: use `DSAvatar`.

    Acessibilidade:
        - O leitor de tela fala o título e o subtítulo; a imagem é só visual.

    Args:
        initials: Iniciais do avatar sem `image`; sem elas, valem as derivadas do título.

    ```python
    profile = DSAvatarProfile("Maria Cacau", subtitle="Consultas")
    ```
    """

    _IDENTIFIER_PARTS = (
        DSIdentifierPart.AVATAR,
        DSIdentifierPart.TITLE,
        DSIdentifierPart.SUBTITLE,
    )

    def __init__(
        self,
        title: str,
        subtitle: str | None = None,
        initials: str | None = None,
        image: DSImage | None = None,
        palette: DSPalette | None = None,
        parent=None,
        *,
        identifier: str | None = None,
    ) -> None:
        super().__init__(parent)
        self._setup_palette(palette)
        self._init_imageable(image)
        self._title = title
        self._subtitle = subtitle

        self._avatar = DSAvatar(
            initials=initials, name=title, image=image, palette=self.palette
        )
        self._title_label = DSLabel(
            title, DSLabelStyle.body_strong, palette=self.palette
        )
        self._subtitle_label = DSLabel(
            subtitle or "", DSLabelStyle.overline_sm_subtle, palette=self.palette
        )
        self._subtitle_label.setVisible(subtitle is not None)

        texts = QVBoxLayout()
        texts.setContentsMargins(0, 0, 0, 0)
        texts.setSpacing(0)
        texts.addWidget(self._title_label)
        texts.addWidget(self._subtitle_label)

        self._layout = QHBoxLayout(self)
        self._layout.setContentsMargins(0, 0, 0, 0)
        self._layout.setSpacing(_GAP)
        self._layout.addWidget(self._avatar)
        self._layout.addLayout(texts, 1)
        self._init_identifier(identifier)

    # ── API pública ──────────────────────────────────────────────────────────

    @property
    def title(self) -> str:
        """Título exibido ao lado do avatar."""
        return self._title

    @property
    def subtitle(self) -> str | None:
        """Subtítulo exibido sob o título; `None` quando oculto."""
        return self._subtitle

    @property
    def avatar(self) -> DSAvatar:
        """Avatar interno, para ajustes que o perfil não repassa."""
        return self._avatar

    def set_title(self, title: str) -> None:
        """Atualiza o título e o nome de que o avatar deriva as iniciais."""
        self._title = title
        self._title_label.setText(title)
        self._avatar.set_name(title)

    def set_subtitle(self, subtitle: str | None) -> None:
        """Atualiza o subtítulo; `None` oculta a linha."""
        self._subtitle = subtitle
        self._subtitle_label.setText(subtitle or "")
        self._subtitle_label.setVisible(subtitle is not None)

    def set_initials(self, initials: str | None) -> None:
        """Define as iniciais do avatar."""
        self._avatar.set_initials(initials)

    # ── Interno ──────────────────────────────────────────────────────────────

    def _apply_identifier(self, identifier: str | None) -> None:
        super()._apply_identifier(identifier)
        for child, part in (
            (self._avatar, DSIdentifierPart.AVATAR),
            (self._title_label, DSIdentifierPart.TITLE),
            (self._subtitle_label, DSIdentifierPart.SUBTITLE),
        ):
            child.set_identifier(ds_part_name(identifier, part))

    def _apply_image(self) -> None:
        self._avatar.set_image(self.image)

    def _apply_palette(self) -> None:
        for child in (self._avatar, self._title_label, self._subtitle_label):
            child.set_palette(self.palette)
