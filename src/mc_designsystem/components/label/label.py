"""Rótulo de texto com tipografia do design system."""

from typing import override

from PyQt6.QtCore import QSize, Qt
from PyQt6.QtGui import QColor, QResizeEvent
from PyQt6.QtWidgets import QLabel

from mc_designsystem.helpers import DSIdentifiable
from mc_designsystem.shared import DSTextColorable
from mc_designsystem.tokens import DSLabelStyle, DSPalette

from ..palette import DSPaletteable

_DEFAULT_ALIGNMENT = Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter


class DSLabel(DSPaletteable, DSIdentifiable, DSTextColorable, QLabel):
    """Rótulo de texto com tipografia e cor definidas por um `DSLabelStyle`.

    A cor sai do papel do estilo na paleta; atribuir `color` a sobrescreve (chame `set_palette` ou
    recrie o rótulo para reaplicar). Com `number_of_lines=1` o texto é cortado com "…" ao faltar
    espaço; com outro valor o texto quebra linha, hoje sem limite de linhas. Estilos em maiúsculas
    convertem o texto na exibição.

    Quando usar:
        - Para qualquer texto da tela, com um estilo pronto.

    Quando evitar:
        - Para o rótulo de um campo: use o `label` do próprio campo.
        - Para texto com fundo de status: use `DSBadge` ou `DSNotice`.

    Acessibilidade:
        - Cortado com "…", o leitor de tela fala só o que aparece: dê `setAccessibleName` com o texto
          inteiro.

    Args:
        number_of_lines: `1` corta o texto com "…"; outro valor quebra a linha, sem limite.

    ```python
    title = DSLabel("Pedidos", DSLabelStyle.body_strong)
    ```
    """

    def __init__(
        self,
        text: str,
        style: DSLabelStyle = DSLabelStyle.body,
        number_of_lines: int = 1,
        palette: DSPalette | None = None,
        parent=None,
        *,
        identifier: str | None = None,
    ) -> None:
        super().__init__(parent)
        self._setup_palette(palette)
        self._full_text = text
        self._style = style
        self._number_of_lines = number_of_lines
        self.setWordWrap(number_of_lines != 1)

        self.color: QColor | None = None

        self.setFont(style.text_style.to_qfont())
        self.setAlignment(_DEFAULT_ALIGNMENT)
        self._apply_color()
        self._update_text()
        self._init_identifier(identifier)

    # ── API pública ──────────────────────────────────────────────────────────

    @override
    def setText(self, text: str) -> None:
        self._full_text = text
        self._update_text()

    @property
    def alignment_flag(self) -> Qt.AlignmentFlag:
        """Alinhamento do texto."""
        return super().alignment()

    @alignment_flag.setter
    def alignment_flag(self, value: Qt.AlignmentFlag) -> None:
        self.setAlignment(value)

    # ── Interno ──────────────────────────────────────────────────────────────

    def _apply_palette(self) -> None:
        self._apply_color()

    def _apply_color(self) -> None:
        color = self.color or self.palette.color(self._style.text_style.role)
        self._set_text_color(color)

    def _update_text(self) -> None:
        text = (
            self._full_text.upper()
            if self._style.text_style.uppercase
            else self._full_text
        )
        if self._number_of_lines != 1:
            # TODO: analisar texto com número de linhas configurado — hoje quebra
            # sem limite de linhas e sem "…" na última.
            super().setText(text)
            return
        metrics = self.fontMetrics()
        elided = metrics.elidedText(text, Qt.TextElideMode.ElideRight, self.width())
        super().setText(elided)

    @override
    def resizeEvent(self, event: QResizeEvent) -> None:
        super().resizeEvent(event)
        self._update_text()

    @override
    def minimumSizeHint(self) -> QSize:
        # QLabel calcula o sizeHint a partir do texto completo — sem isso, o
        # layout nunca aperta o widget o suficiente pra disparar o elide.
        if self._number_of_lines != 1:
            return super().minimumSizeHint()
        return QSize(0, self.fontMetrics().height())
