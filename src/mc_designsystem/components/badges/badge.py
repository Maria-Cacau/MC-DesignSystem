"""Badge em pílula com texto e dot."""

from typing import override

from PyQt6.QtCore import QSize
from PyQt6.QtGui import QColor, QPainter
from PyQt6.QtWidgets import QFrame

from mc_designsystem.helpers import DSIdentifiable
from mc_designsystem.tokens import DSCorner, DSPalette, DSStatusType

from ..palette import DSPaletteable
from ..roundable import DSRoundable
from ._internal.badge_paint import ds_badge_size, ds_paint_badge
from .types import DSBadgeSize


class DSBadge(DSPaletteable, DSRoundable, DSIdentifiable, QFrame):
    """Etiqueta em pílula com texto e dot opcional.

    A paleta vem, nesta precedência, de `palette`, de `status.palette`, de `DSPalette.from_accent(accent)`
    ou da paleta padrão. Tudo pode ser alterado depois de criado, exceto o `size`.

    O badge neutro (sem `status`, `accent` nem `palette`) é pintado com `surface` e contornado por
    `border_subtle`, para se destacar sobre `surface_subtle`, como no cabeçalho de grupo de uma tabela.
    Os demais usam `tint`, sem contorno.

    Quando usar:
        - Para o estado de um item, em uma ou duas palavras, como "Pago".
        - O mesmo status sempre com o mesmo texto.

    Quando evitar:
        - Para uma mensagem: use `DSNotice`.
        - Para algo clicável: use `DSButton`.

    Acessibilidade:
        - O texto precisa dizer o estado sozinho: a cor só reforça.

    Args:
        border: Liga ou desliga a borda em qualquer variante, na cor `border_subtle` da paleta; `None`
            deixa só o badge neutro com borda.
        corner: Arredondamento dos cantos; `PILL` por padrão. Para outro raio, `set_radius`.

    ```python
    badge = DSBadge("Entregue", status=DSStatusType.SUCCESS)
    badge.set_status(DSStatusType.WARNING)
    tag = DSBadge("3", dot=False, corner=DSCorner.SQUARE)
    tag.set_radius(LAYOUT.radius8)
    ```
    """

    def __init__(
        self,
        text: str,
        status: DSStatusType | None = None,
        accent: QColor | None = None,
        dot: bool = True,
        size: DSBadgeSize = DSBadgeSize.MD,
        palette: DSPalette | None = None,
        parent=None,
        *,
        border: bool | None = None,
        corner: DSCorner = DSCorner.PILL,
        identifier: str | None = None,
    ) -> None:
        super().__init__(parent)
        self._border = border
        self._status = status
        self._accent = accent
        self._custom_palette = palette is not None
        self._setup_palette(palette or self._derived_palette())
        self._setup_corner(corner)
        self._size = size
        self._dot = dot
        self._text = ""
        self.set_text(text)
        self._init_identifier(identifier)

    @property
    def size(self) -> DSBadgeSize:
        """Tamanho do badge."""
        return self._size

    @property
    def text(self) -> str:
        """Texto exibido."""
        return self._text

    @property
    def status(self) -> DSStatusType | None:
        """Status que define a paleta, quando houver."""
        return self._status

    @property
    def accent(self) -> QColor | None:
        """Cor de acento de que a paleta é derivada, quando houver."""
        return self._accent

    @property
    def dot(self) -> bool:
        """Se o dot está visível."""
        return self._dot

    def set_text(self, text: str) -> None:
        """Atualiza o texto e, se ele não foi trocado por `setAccessibleName`, o nome acessível."""
        if self.accessibleName() == self._text:
            self.setAccessibleName(text)
        self._text = text
        self._refresh()

    @property
    def has_border(self) -> bool:
        """Se a borda `border_subtle` aparece: a escolha de `border` ou, sem ela, só no badge neutro."""
        return self._is_neutral() if self._border is None else self._border

    def set_border(self, border: bool | None) -> None:
        """Liga (`True`) ou desliga (`False`) a borda; `None` volta à regra padrão (só no neutro)."""
        self._border = border
        self._refresh()

    def set_status(self, status: DSStatusType | None) -> None:
        """Define o status e recalcula a paleta, se ela não foi informada; `None` remove o status."""
        self._status = status
        self._refresh_palette()

    def set_accent(self, accent: QColor | None) -> None:
        """Define o acento e recalcula a paleta, se ela não foi informada; `None` remove o acento."""
        self._accent = accent
        self._refresh_palette()

    def set_dot(self, dot: bool) -> None:
        """Mostra ou oculta o dot."""
        self._dot = dot
        self._refresh()

    @override
    def set_palette(self, palette: DSPalette | None) -> None:
        self._custom_palette = palette is not None
        super().set_palette(palette or self._derived_palette())

    def _derived_palette(self) -> DSPalette:
        if self._status is not None:
            return self._status.palette
        if self._accent is not None:
            return DSPalette.from_accent(self._accent)
        return DSPalette()

    def _refresh_palette(self) -> None:
        if not self._custom_palette:
            self._palette = self._derived_palette()
        self._apply_palette()

    def _apply_palette(self) -> None:
        self._refresh()

    @override
    def _apply_radius(self) -> None:
        self.update()

    def _refresh(self) -> None:
        self.updateGeometry()
        self.update()

    @override
    def sizeHint(self) -> QSize:
        return ds_badge_size(self._text, self._dot, self._size, self.has_border)

    @override
    def minimumSizeHint(self) -> QSize:
        return self.sizeHint()

    def _background(self) -> QColor:
        return self.palette.surface if self._is_neutral() else self.palette.tint

    @override
    def paintEvent(self, event) -> None:  # assinatura do Qt
        painter = QPainter(self)
        painter.setLayoutDirection(self.layoutDirection())
        ds_paint_badge(
            painter,
            self.rect(),
            self._text,
            self._background(),
            self.palette.on_tint,
            self.palette.border_subtle if self.has_border else None,
            self._dot,
            self._size,
            self._radius,
        )

    def _is_neutral(self) -> bool:
        return (
            self._status is None and self._accent is None and not self._custom_palette
        )
