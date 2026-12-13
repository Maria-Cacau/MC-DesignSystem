"""Card de indicador com valor em destaque."""

from dataclasses import replace

from PyQt6.QtGui import QColor
from PyQt6.QtWidgets import QWIDGETSIZE_MAX, QFrame, QSizePolicy, QVBoxLayout, QWidget

from mc_designsystem.helpers import (
    DSIdentifierPart,
    ds_part_name,
)
from mc_designsystem.tokens import LAYOUT, DSLabelStyle, DSPalette, qss_color

from ..containers import DSContainer, DSContainerStyle
from ..label import DSLabel

_DEFAULT_WIDTH = 180
_ACCENT_BAR_HEIGHT = 3
_PADDING_H = LAYOUT.space16
_PADDING_V = LAYOUT.space14
_TITLE_GAP = LAYOUT.space8
_VALUE_GAP = LAYOUT.space4


class DSStatCard(DSContainer):
    """Card de indicador: título, valor em destaque e subtítulo opcional, com barra de acento no topo.

    O card cresce com a linha em que está; com `fixed=True` a largura trava. A barra usa `palette.accent`; `accent`,
    quando informado, aceita qualquer QColor e vale sobre a paleta.
    `accent`, `card_width` e `fixed` também podem ser alterados depois de criado.
    O valor é sempre `str` — a formatação numérica é responsabilidade de quem consome.

    Quando usar:
        - Para um número que a pessoa procura primeiro ao abrir a tela.

    Quando evitar:
        - Para muitos números juntos: use `DSTable`.

    Acessibilidade:
        - O título precisa dizer o que o número conta, sem depender da cor da barra.

    Args:
        width: Largura mínima em pixels, ou a largura exata com `fixed=True`.

    ```python
    card = DSStatCard("Pedidos", "128", subtitle="nos últimos 7 dias")
    card.set_value("131", subtitle="atualizado agora")
    ```
    """

    _IDENTIFIER_PARTS = (
        DSIdentifierPart.TITLE,
        DSIdentifierPart.VALUE,
        DSIdentifierPart.SUBTITLE,
    )

    def __init__(
        self,
        title: str,
        value: str,
        subtitle: str | None = None,
        accent: QColor | None = None,
        width: int = _DEFAULT_WIDTH,
        fixed: bool = False,
        palette: DSPalette | None = None,
        parent=None,
        *,
        identifier: str | None = None,
    ) -> None:
        palette = palette or DSPalette()
        super().__init__(
            DSContainerStyle.PLAIN,
            shadow=True,
            palette=replace(palette, accent=accent) if accent is not None else palette,
            parent=parent,
        )
        self._width = width
        self._fixed = fixed
        self._accent_bar = QFrame()
        self._accent_bar.setFixedHeight(_ACCENT_BAR_HEIGHT)

        self._title_label = DSLabel(
            title, DSLabelStyle.overline_sm, palette=self.palette
        )
        self._value_label = DSLabel(value, DSLabelStyle.numeric, palette=self.palette)
        # Valor vazio não pode colapsar a linha e desalinhar o card dos vizinhos.
        self._value_label.setMinimumHeight(self._value_label.fontMetrics().height())
        self._subtitle_label = DSLabel(
            subtitle or "", DSLabelStyle.caption_muted, palette=self.palette
        )
        self._subtitle_label.setVisible(subtitle is not None)

        self._build_layout()
        self._apply_accent()
        self._apply_width()
        self._init_identifier(identifier)

    # ── API pública ──────────────────────────────────────────────────────────

    @property
    def accent(self) -> QColor:
        """Cor da barra de acento; alterá-la troca o papel `accent` da paleta."""
        return self.palette.accent

    @accent.setter
    def accent(self, color: QColor) -> None:
        self.set_palette(replace(self.palette, accent=color))

    def _apply_identifier(self, identifier: str | None) -> None:
        super()._apply_identifier(identifier)
        for label, part in (
            (self._title_label, DSIdentifierPart.TITLE),
            (self._value_label, DSIdentifierPart.VALUE),
            (self._subtitle_label, DSIdentifierPart.SUBTITLE),
        ):
            label.set_identifier(ds_part_name(identifier, part))

    def _apply_palette(self) -> None:
        super()._apply_palette()
        self._apply_accent()
        for label in (self._title_label, self._value_label, self._subtitle_label):
            label.set_palette(self.palette)

    @property
    def card_width(self) -> int:
        """Largura mínima do card, ou a fixa quando `fixed` está ativo."""
        return self._width

    @card_width.setter
    def card_width(self, width: int) -> None:
        self._width = width
        self._apply_width()

    @property
    def fixed(self) -> bool:
        """Se a largura está travada em `card_width`."""
        return self._fixed

    @fixed.setter
    def fixed(self, fixed: bool) -> None:
        self._fixed = fixed
        self._apply_width()

    def set_value(self, value: str, subtitle: str | None = None) -> None:
        """Atualiza o valor e o subtítulo. `subtitle=None` oculta a linha do subtítulo."""
        self._value_label.setText(value)
        self._subtitle_label.setText(subtitle or "")
        self._subtitle_label.setVisible(subtitle is not None)

    # ── Layout ───────────────────────────────────────────────────────────────

    def _build_layout(self) -> None:
        outer = QVBoxLayout(self)
        outer.setContentsMargins(0, 0, 0, 0)
        outer.setSpacing(0)

        outer.addWidget(self._accent_bar)
        outer.addWidget(self._build_content())

    def _apply_accent(self) -> None:
        self._accent_bar.setStyleSheet(
            f"background-color: {qss_color(self.palette.accent)}; border: none;"
        )

    def _apply_width(self) -> None:
        # Limpa o estado anterior: setFixedWidth trava mínimo e máximo, e voltar
        # pro modo flexível exige soltar o máximo de novo.
        self.setMinimumWidth(self._width)
        if self._fixed:
            self.setMaximumWidth(self._width)
            self.setSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Preferred)
        else:
            self.setMaximumWidth(QWIDGETSIZE_MAX)
            self.setSizePolicy(
                QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Preferred
            )

    def _build_content(self) -> QWidget:
        content = QWidget()
        layout = QVBoxLayout(content)
        layout.setContentsMargins(_PADDING_H, _PADDING_V, _PADDING_H, _PADDING_V)
        layout.setSpacing(0)

        layout.addWidget(self._title_label)
        layout.addSpacing(_TITLE_GAP)
        layout.addWidget(self._value_label)
        layout.addSpacing(_VALUE_GAP)
        layout.addWidget(self._subtitle_label)
        # Cards lado a lado esticam até a altura do mais alto: o stretch mantém o
        # conteúdo colado no topo em vez de espalhar o espaço entre as linhas.
        layout.addStretch()
        return content
