"""Avatar quadrado com imagem ou iniciais."""

from typing import override

from PyQt6.QtCore import QRectF, Qt
from PyQt6.QtGui import QPainter, QPainterPath, QPaintEvent
from PyQt6.QtWidgets import QWidget

from mc_designsystem.helpers import DSIdentifiable
from mc_designsystem.tokens import LAYOUT, DSLabelStyle, DSPalette

from ..images.image import DSImage
from ..images.imageable import DSImageable
from ..palette import DSPaletteable

_SIZE = 38
_RADIUS = LAYOUT.radius8
_ICON_SIZE = 20
_MAX_LETTERS = 2

_INITIALS_STYLE = DSLabelStyle.avatar_initials.text_style


def initials_from_name(name: str) -> str:
    """Iniciais de `name`: primeira letra da primeira e da última palavra, em maiúsculas."""
    words = name.split()
    if not words:
        return ""
    letters = words[0][0] if len(words) == 1 else words[0][0] + words[-1][0]
    return letters.upper()


class DSAvatar(DSPaletteable, DSImageable, DSIdentifiable, QWidget):
    """Quadrado arredondado de 38px com a imagem ou as iniciais da pessoa.

    A imagem tem precedência. Sem imagem, `initials` explícitas vencem as derivadas de `name`
    ("Maria Cacau" → "MC"). Cores pelos papéis `accent` (fundo) e `on_accent` (iniciais e ícone) da paleta.

    Quando usar:
        - Para identificar uma pessoa ou loja em pouco espaço.

    Quando evitar:
        - Para mostrar também o nome: use `DSAvatarProfile`.

    Acessibilidade:
        - Não tem texto para o leitor de tela: deixe o nome ao lado ou use `setAccessibleName`.

    ```python
    avatar = DSAvatar(name="Maria Cacau")
    avatar.set_image(DSImage.from_file("maria.png"))
    ```
    """

    def __init__(
        self,
        initials: str | None = None,
        name: str | None = None,
        image: DSImage | None = None,
        palette: DSPalette | None = None,
        parent=None,
        *,
        identifier: str | None = None,
    ) -> None:
        super().__init__(parent)
        self._setup_palette(palette)
        self._initials = initials
        self._name = name
        self._init_imageable(image)
        self.setFixedSize(_SIZE, _SIZE)
        self._init_identifier(identifier)

    # ── API pública ──────────────────────────────────────────────────────────

    @property
    def initials(self) -> str:
        """Iniciais exibidas quando não há imagem: as explícitas, senão as derivadas do nome."""
        if self._initials:
            return self._initials[:_MAX_LETTERS].upper()
        return initials_from_name(self._name or "")

    @property
    def name(self) -> str | None:
        """Nome de que as iniciais são derivadas quando `initials` não foi informado."""
        return self._name

    def set_initials(self, initials: str | None) -> None:
        """Define as iniciais explícitas (até duas letras); `None` volta a derivá-las do nome."""
        self._initials = initials
        self.update()

    def set_name(self, name: str | None) -> None:
        """Define o nome de que as iniciais são derivadas."""
        self._name = name
        self.update()

    # ── Interno ──────────────────────────────────────────────────────────────

    def _apply_image(self) -> None:
        self.update()

    def _apply_palette(self) -> None:
        self.update()

    @override
    def paintEvent(self, event: QPaintEvent) -> None:
        painter = QPainter(self)
        painter.setRenderHints(
            QPainter.RenderHint.Antialiasing | QPainter.RenderHint.SmoothPixmapTransform
        )
        rect = QRectF(self.rect())
        shape = QPainterPath()
        shape.addRoundedRect(rect, _RADIUS, _RADIUS)
        painter.fillPath(shape, self.palette.accent)
        if self.image is not None and self.image.has_image:
            painter.setClipPath(shape)
            self._paint_image(painter, rect)
        else:
            self._paint_initials(painter, rect)
        painter.end()

    def _paint_image(self, painter: QPainter, rect: QRectF) -> None:
        image = self.image.resolved(_ICON_SIZE, self.palette.on_accent)
        pixmap = image.pixmap
        ratio = pixmap.devicePixelRatio()
        width, height = pixmap.width() / ratio, pixmap.height() / ratio
        if image.is_icon:
            target = QRectF(0, 0, width, height)
            target.moveCenter(rect.center())
            painter.drawPixmap(target, pixmap, QRectF(pixmap.rect()))
            return
        side = min(width, height)
        source = QRectF(0, 0, side * ratio, side * ratio)
        source.moveCenter(QRectF(pixmap.rect()).center())
        painter.drawPixmap(rect, pixmap, source)

    def _paint_initials(self, painter: QPainter, rect: QRectF) -> None:
        painter.setFont(_INITIALS_STYLE.to_qfont())
        painter.setPen(self.palette.color(_INITIALS_STYLE.role))
        painter.drawText(rect, Qt.AlignmentFlag.AlignCenter, self.initials)
