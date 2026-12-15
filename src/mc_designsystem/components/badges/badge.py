"""Badge em pílula com texto e dot."""

from typing import override

from PyQt6.QtCore import QPointF, Qt
from PyQt6.QtGui import QColor, QFontMetricsF, QPainter, QPalette
from PyQt6.QtWidgets import QFrame, QHBoxLayout, QLabel

from mc_designsystem.helpers import DSIdentifiable
from mc_designsystem.tokens import LAYOUT, DSPalette, DSStatusType, qss_color

from ..indicators.circle import DSCircle
from ..palette import DSPaletteable
from .types import DSBadgeSize

_GAP = LAYOUT.space4


class _DSCapCenteredLabel(QLabel):
    def paintEvent(self, event) -> None:  # noqa: ARG002  # assinatura do Qt
        painter = QPainter(self)
        painter.setFont(self.font())
        painter.setPen(self.palette().color(QPalette.ColorRole.WindowText))
        baseline = (self.height() + QFontMetricsF(self.font()).capHeight()) / 2
        painter.drawText(QPointF(0, baseline), self.text())


class DSBadge(DSPaletteable, DSIdentifiable, QFrame):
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

    ```python
    badge = DSBadge("Entregue", status=DSStatusType.SUCCESS)
    badge.set_status(DSStatusType.WARNING)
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
        identifier: str | None = None,
    ) -> None:
        super().__init__(parent)
        self._border = border
        self._status = status
        self._accent = accent
        self._custom_palette = palette is not None
        self._setup_palette(palette or self._derived_palette())
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)

        self._label = _DSCapCenteredLabel()
        self._size = size
        self._label.setFont(size.font.to_qfont())

        layout = QHBoxLayout(self)
        layout.setContentsMargins(
            size.padding_h, size.padding_v, size.padding_h, size.padding_v
        )
        layout.setSpacing(_GAP)

        self._dot = DSCircle(size.dot_size, self.palette.on_tint)

        layout.addWidget(self._dot)
        layout.addWidget(self._label, 0, Qt.AlignmentFlag.AlignVCenter)

        self._radius = -1
        self._label.setText(text)
        self._dot.setVisible(dot)
        self._apply_palette()
        self._init_identifier(identifier)

    @property
    def size(self) -> DSBadgeSize:
        """Tamanho do badge."""
        return self._size

    @property
    def text(self) -> str:
        """Texto exibido."""
        return self._label.text()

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
        return not self._dot.isHidden()

    def set_text(self, text: str) -> None:
        """Atualiza o texto."""
        self._label.setText(text)

    @property
    def has_border(self) -> bool:
        """Se a borda `border_subtle` aparece: a escolha de `border` ou, sem ela, só no badge neutro."""
        return self._is_neutral() if self._border is None else self._border

    def set_border(self, border: bool | None) -> None:
        """Liga (`True`) ou desliga (`False`) a borda; `None` volta à regra padrão (só no neutro)."""
        self._border = border
        self._apply_container_style()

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
        self._dot.setVisible(dot)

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
        self._apply_container_style()
        self._dot.set_color(self.palette.on_tint)
        self._label.setStyleSheet(
            f"color: {qss_color(self.palette.on_tint)}; background: transparent;"
        )

    @override
    def resizeEvent(self, event) -> None:
        super().resizeEvent(event)
        if self._pill_radius() != self._radius:
            self._apply_container_style()

    # Antes do primeiro layout a altura ainda é a padrão do QWidget (480).
    def _pill_radius(self) -> int:
        return min(self.height(), self.sizeHint().height()) // 2

    # O Qt ignora border-radius maior que metade do widget, então o pill
    # exige o raio exato (metade da altura) em vez de um valor "infinito".
    def _apply_container_style(self) -> None:
        self._radius = self._pill_radius()
        background = self.palette.surface if self._is_neutral() else self.palette.tint
        border = (
            f"1px solid {qss_color(self.palette.border_subtle)}"
            if self.has_border
            else "none"
        )
        self.setStyleSheet(
            "DSBadge {"
            f"  background-color: {qss_color(background)};"
            f"  border-radius: {self._radius}px;"
            f"  border: {border};"
            "}"
        )

    def _is_neutral(self) -> bool:
        return (
            self._status is None and self._accent is None and not self._custom_palette
        )
