"""Barra de status com dot e texto."""

from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QFrame, QHBoxLayout, QLabel, QWidget

from mc_designsystem.components.indicators import DSCircle
from mc_designsystem.helpers import (
    DSIdentifiable,
    DSIdentifierPart,
    DSStyleRole,
    ds_apply_part_name,
    ds_set_style_role,
    ds_style_selector,
)
from mc_designsystem.tokens import (
    LAYOUT,
    TYPOGRAPHY,
    DSPalette,
    DSStatusType,
    qss_color,
)

from .._widget_slot import _DSWidgetSlot
from ..palette import DSPaletteable

_HEIGHT = 28
_DOT_DIAMETER = 6
_PADDING_H = LAYOUT.space14
_GAP = LAYOUT.space8
_RADIUS = LAYOUT.radius8


class DSStatusBar(DSPaletteable, DSIdentifiable, QFrame):
    """Barra de status de 28px com dot colorido, texto e um texto final opcional.

    A cor do dot vem do `status`; `blinking` faz o dot piscar. `trailing` aparece à direita, em fonte
    monoespaçada, e some quando é `None`. A barra tem borda superior e cantos inferiores arredondados,
    para fechar a janela.

    `accessory` é um widget livre entre o texto e o `trailing`, centralizado na vertical (um botão, uma
    barra de progresso, uma linha com os dois). A altura da barra não muda: ele precisa caber em 27px.
    A barra assume a posse dele: ao trocar ou remover (`None`), o anterior é destruído, então não o
    reutilize.

    Quando usar:
        - Para o estado geral do app, no rodapé da janela, visível em todas as telas.
        - Com `accessory`, para uma tarefa em segundo plano.

    Quando evitar:
        - Para uma mensagem que pede ação na tela: use `DSNotice`.

    Acessibilidade:
        - O texto precisa dizer o estado sozinho: o dot só reforça com a cor.
        - Um botão em `accessory` entra na ordem do Tab.

    Args:
        dot: Mostra o dot de status.

    ```python
    bar = DSStatusBar("Conectado", DSStatusType.SUCCESS, trailing="v6.0")
    bar.set_status(DSStatusType.ERROR)
    bar.set_accessory(DSProgressBar(35))
    ```
    """

    _IDENTIFIER_PARTS = (
        DSIdentifierPart.TEXT,
        DSIdentifierPart.ACCESSORY,
        DSIdentifierPart.TRAILING,
    )

    def __init__(
        self,
        text: str = "",
        status: DSStatusType = DSStatusType.SUCCESS,
        trailing: str | None = None,
        dot: bool = True,
        blinking: bool = False,
        palette: DSPalette | None = None,
        parent=None,
        *,
        accessory: QWidget | None = None,
        identifier: str | None = None,
    ) -> None:
        super().__init__(parent)
        self._setup_palette(palette)
        ds_set_style_role(self, DSStyleRole.STATUS_BAR)
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        self.setFixedHeight(_HEIGHT)

        self._dot = DSCircle(_DOT_DIAMETER, status.color, parent=self)

        self._text_label = QLabel(text)
        ds_set_style_role(self._text_label, DSStyleRole.STATUS_BAR_TEXT)
        self._text_label.setFont(TYPOGRAPHY.caption_muted.to_qfont())

        self._accessory_slot = _DSWidgetSlot()

        self._trailing_label = QLabel()
        ds_set_style_role(self._trailing_label, DSStyleRole.STATUS_BAR_TRAILING)
        self._trailing_label.setFont(TYPOGRAPHY.mono_muted.to_qfont())

        layout = QHBoxLayout(self)
        layout.setContentsMargins(_PADDING_H, 0, _PADDING_H, 0)
        layout.setSpacing(_GAP)
        layout.addWidget(self._dot)
        layout.addWidget(self._text_label, 1)
        layout.addWidget(self._accessory_slot, 0, Qt.AlignmentFlag.AlignVCenter)
        layout.addWidget(self._trailing_label)

        self._status = status
        self._apply_palette()
        self.set_status(status)
        self.set_accessory(accessory)
        self.set_trailing(trailing)
        self.set_dot_visible(dot)
        self.set_blinking(blinking)
        self._init_identifier(identifier)

    # ── API pública ──────────────────────────────────────────────────────────

    @property
    def text(self) -> str:
        """Texto principal."""
        return self._text_label.text()

    @property
    def status(self) -> DSStatusType:
        """Status que define a cor do dot."""
        return self._status

    @property
    def trailing(self) -> str | None:
        """Texto à direita; `None` quando oculto."""
        return (
            self._trailing_label.text() if not self._trailing_label.isHidden() else None
        )

    @property
    def accessory(self) -> QWidget | None:
        """Widget livre à direita, antes do `trailing`, ou `None`."""
        return self._accessory_slot.widget

    @property
    def dot_visible(self) -> bool:
        """Se o dot está visível."""
        return not self._dot.isHidden()

    @property
    def blinking(self) -> bool:
        """Se o dot está piscando."""
        return self._dot.blink.enabled

    def set_text(self, text: str) -> None:
        """Atualiza o texto principal."""
        self._text_label.setText(text)

    def set_status(self, status: DSStatusType) -> None:
        """Define o status e recolore o dot."""
        self._status = status
        self._dot.set_color(status.color)

    def set_trailing(self, text: str | None) -> None:
        """Atualiza o texto à direita; `None` o oculta."""
        self._trailing_label.setText(text or "")
        self._trailing_label.setVisible(text is not None)

    def set_accessory(self, widget: QWidget | None) -> None:
        """Troca o widget livre; `None` remove. A barra assume a posse e destrói o anterior."""
        self._accessory_slot.set_widget(widget)

    def set_dot_visible(self, visible: bool) -> None:
        """Mostra ou oculta o dot."""
        self._dot.setVisible(visible)

    def set_blinking(self, blinking: bool) -> None:
        """Liga ou desliga o piscar do dot."""
        self._dot.blink.set_enabled(blinking)

    # ── Interno ──────────────────────────────────────────────────────────────

    def _apply_identifier(self, identifier: str | None) -> None:
        super()._apply_identifier(identifier)
        ds_apply_part_name(self._text_label, identifier, DSIdentifierPart.TEXT)
        ds_apply_part_name(self._accessory_slot, identifier, DSIdentifierPart.ACCESSORY)
        ds_apply_part_name(self._trailing_label, identifier, DSIdentifierPart.TRAILING)

    def _apply_palette(self) -> None:
        text = qss_color(self.palette.text_subtle)
        self.setStyleSheet(
            f"{ds_style_selector(DSStyleRole.STATUS_BAR)} {{"
            f"  background-color: {qss_color(self.palette.surface)};"
            "  border: none;"
            f"  border-top: 1px solid {qss_color(self.palette.border_subtle)};"
            "  border-top-left-radius: 0px;"
            "  border-top-right-radius: 0px;"
            f"  border-bottom-left-radius: {_RADIUS}px;"
            f"  border-bottom-right-radius: {_RADIUS}px;"
            "}"
            f"{ds_style_selector(DSStyleRole.STATUS_BAR_TEXT)}, "
            f"{ds_style_selector(DSStyleRole.STATUS_BAR_TRAILING)} "
            f"{{ color: {text}; background: transparent; border: none; }}"
        )
