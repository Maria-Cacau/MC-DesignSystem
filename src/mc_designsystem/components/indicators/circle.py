"""Círculo preenchido, usado como ponto de status."""

from typing import override

from PyQt6.QtCore import QRectF, QSize, Qt
from PyQt6.QtGui import QColor, QPainter
from PyQt6.QtWidgets import QHBoxLayout, QSizePolicy, QWidget

from mc_designsystem.helpers import DSIdentifiable
from mc_designsystem.motion import DSBlinkAnimation
from mc_designsystem.tokens import DSPalette, with_alpha

from ..palette import DSPaletteable


class DSCircle(DSPaletteable, DSIdentifiable, QWidget):
    """Círculo preenchido, com um widget opcional centralizado. Sem `color`, usa `palette.fill`.

    Sem `content` ocupa só a largura do diâmetro e centraliza na vertical (ponto de status);
    com `content` vira um quadrado fixo do tamanho do diâmetro. O atributo `blink` pisca o círculo.

    Quando usar:
        - Para um ponto de status ao lado de um texto.
        - Com `content`, para destacar um ícone.

    Quando evitar:
        - Para um estado com texto: use `DSBadge`.

    Acessibilidade:
        - Não diz nada sozinho: o texto ao lado precisa explicar o estado.

    ```python
    dot = DSCircle(6, QColor("#2F7D4F"))
    dot.blink.set_enabled(True)
    ```
    """

    def __init__(
        self,
        diameter: int,
        color: QColor | None = None,
        content: QWidget | None = None,
        palette: DSPalette | None = None,
        parent=None,
        *,
        identifier: str | None = None,
    ) -> None:
        super().__init__(parent)
        self._setup_palette(palette)
        self._explicit_color = color
        self._diameter = diameter
        self._content = content
        self._alpha = 1.0
        self.blink = DSBlinkAnimation(self, self._set_alpha)
        if content is not None:
            layout = QHBoxLayout(self)
            layout.setContentsMargins(0, 0, 0, 0)
            layout.addWidget(content, 0, Qt.AlignmentFlag.AlignCenter)
        self._apply_size()
        self._init_identifier(identifier)

    # ── API pública ──────────────────────────────────────────────────────────

    @property
    def color(self) -> QColor:
        """Cor em uso: a explícita ou, na falta dela, `palette.fill`."""
        return self._explicit_color or self.palette.fill

    @property
    def diameter(self) -> int:
        """Diâmetro, em pixels."""
        return self._diameter

    @property
    def content(self) -> QWidget | None:
        """Widget centralizado dentro do círculo, quando houver."""
        return self._content

    def set_color(self, color: QColor | None) -> None:
        """`None` volta a `palette.fill`."""
        self._explicit_color = color
        self.update()

    def set_diameter(self, diameter: int) -> None:
        """Altera o diâmetro e reajusta o tamanho do widget."""
        self._diameter = diameter
        self._apply_size()
        self.updateGeometry()
        self.update()

    @override
    def sizeHint(self) -> QSize:
        return QSize(self._diameter, self._diameter)

    @override
    def paintEvent(self, event) -> None:
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(with_alpha(self.color, self._alpha))
        top = (self.height() - self._diameter) / 2
        painter.drawEllipse(QRectF(0, top, self._diameter, self._diameter))

    # ── Interno ──────────────────────────────────────────────────────────────

    def _apply_palette(self) -> None:
        self.update()

    def _apply_size(self) -> None:
        if self._content is not None:
            self.setFixedSize(self._diameter, self._diameter)
            return
        self.setFixedWidth(self._diameter)
        self.setSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Ignored)

    def _set_alpha(self, value: float) -> None:
        self._alpha = value
        self.update()
