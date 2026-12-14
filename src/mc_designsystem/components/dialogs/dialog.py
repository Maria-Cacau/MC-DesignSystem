"""Diálogo modal do design system."""

from dataclasses import replace
from typing import override

from PyQt6.QtCore import QEvent, Qt
from PyQt6.QtWidgets import (
    QApplication,
    QDialog,
    QFrame,
    QHBoxLayout,
    QVBoxLayout,
    QWidget,
)

from mc_designsystem.helpers import (
    DSIdentifiable,
    DSIdentifierPart,
    DSStyleRole,
    ds_part_name,
    ds_set_style_role,
    ds_style_selector,
    ds_unique_segments,
)
from mc_designsystem.tokens import (
    LAYOUT,
    DSIcon,
    DSIconSize,
    DSLabelStyle,
    DSPalette,
    DSStatusType,
    qss_color,
)

from ..buttons import DSButton, DSButtonType, DSButtonWidth
from ..images._image_label import DSImageLabel
from ..images.image import DSImage
from ..indicators import DSCircle
from ..label.label import DSLabel
from ..palette import DSPaletteable
from .types import (
    DSDialogAction,
    DSDialogActionRole,
    DSDialogModel,
)

_DIALOG_WIDTH = 400
_PADDING = LAYOUT.space24
_ICON_GAP = LAYOUT.space16
_TEXT_GAP = LAYOUT.space4
_BODY_GAP = LAYOUT.space16
_STATUS_CIRCLE = 32
_STATUS_GLYPH = 20
_BAND_PADDING_V = LAYOUT.space12
_BAND_PADDING_H = LAYOUT.space24
_BUTTON_GAP = LAYOUT.space8
_BUTTON_MIN_WIDTH = 88
_BUTTON_HEIGHT = 32
_DEFAULT_ACTION = "OK"
_CANCEL_TEXT = "Cancelar"
_BUTTON_TYPES = {
    DSDialogActionRole.PRIMARY: DSButtonType.PRIMARY,
    DSDialogActionRole.SECONDARY: DSButtonType.SECONDARY,
    DSDialogActionRole.CANCEL: DSButtonType.SECONDARY,
    DSDialogActionRole.DESTRUCTIVE: DSButtonType.DESTRUCTIVE,
}


class DSDialog(DSPaletteable, DSIdentifiable, QDialog):
    """Diálogo modal com cabeçalho, conteúdo livre e faixa de botões, montado uma vez no construtor.

    O corpo mostra, na ordem: cabeçalho (`model`: ícone de status, título e mensagem), conteúdo livre
    (`content`, qualquer QWidget, exibido como está) e a faixa de botões (`actions`). A altura acompanha
    o corpo, inclusive quando o conteúdo cresce (por exemplo, um campo que mostra um erro).

    `exec()` devolve a `DSDialogAction` escolhida, ou `None` quando o diálogo fecha por uma ação `CANCEL`
    (botão, Esc ou fechar da janela) ou sem ação nenhuma; por isso `if dialog.exec():` só é verdadeiro
    quando uma ação de confirmação fechou o diálogo.

    A validação mora na ação: `DSDialogAction.on_trigger` recebe o diálogo, valida o conteúdo e devolve
    `False` para manter o diálogo aberto.

    Quando usar:
        - Para confirmar o que não dá para desfazer.
        - Para pedir poucos dados antes de seguir.

    Quando evitar:
        - Para uma informação que não exige decisão: use `DSNotice`.
        - Para um formulário longo: use uma tela.

    Acessibilidade:
        - Esc e o fechar da janela acionam a ação `CANCEL`.
        - Quando a ação apaga algo, deixe `Cancelar` como padrão do Enter, como faz `confirm`.

    Args:
        window_title: Título da janela; sem ele, vale `title`.
        width: Largura fixa da janela, em pixels.

    ```python
    link = DSTextInput(label="Link da planilha", placeholder="https://docs.google.com/spreadsheets/...")
    name = DSTextInput(label="Nome", placeholder="Ex.: Maria Cacau")
    form = QWidget()
    stack = QVBoxLayout(form)
    stack.addWidget(link)
    stack.addWidget(name)

    def connect(dialog: DSDialog) -> bool:
        if not link.text.startswith(SHEETS_URL):
            link.set_status(DSStatusType.ERROR, "Link inválido: use o endereço da planilha do Google")
            return False
        return True

    dialog = DSDialog(parent, title="Conectar com planilha", content=form, actions=[
        DSDialogAction("Conectar", DSDialogActionRole.PRIMARY, default=True, on_trigger=connect),
        DSDialogAction("Cancelar", DSDialogActionRole.CANCEL),
    ])
    ```

    Os atalhos `message` e `confirm` montam os avisos e perguntas comuns.
    """

    _IDENTIFIER_PARTS = (
        DSIdentifierPart.TITLE,
        DSIdentifierPart.MESSAGE,
        DSIdentifierPart.DETAIL,
        DSIdentifierPart.ACTION,
    )

    def __init__(
        self,
        parent=None,
        *,
        title: str,
        window_title: str | None = None,
        palette: DSPalette | None = None,
        width: int = _DIALOG_WIDTH,
        model: DSDialogModel | None = None,
        content: QWidget | None = None,
        actions: list[DSDialogAction] | None = None,
        identifier: str | None = None,
    ) -> None:
        super().__init__(parent)
        self._setup_palette(palette)
        actions = actions or []
        if sum(action.default for action in actions) > 1:
            raise ValueError("Only one action can be the default.")
        self._title = title
        self._width = width
        self._model = model
        self._content = content
        self._actions = tuple(actions)
        self._chosen: DSDialogAction | None = None
        self._header_labels: dict[DSIdentifierPart, DSLabel] = {}

        ds_set_style_role(self, DSStyleRole.DIALOG)
        self.setModal(True)
        self.setWindowTitle(window_title or title)
        self.setWindowFlag(Qt.WindowType.WindowContextHelpButtonHint, False)
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        self.setFixedWidth(width)

        self._body = QVBoxLayout()
        self._body.setContentsMargins(_PADDING, _PADDING, _PADDING, _PADDING)
        self._body.setSpacing(_BODY_GAP)
        if model is not None:
            self._body.addWidget(self._build_header(model))
        if content is not None:
            self._body.addWidget(content)

        self._buttons = tuple(self._build_button(a) for a in self._actions)
        self._band = self._build_band()

        root = QVBoxLayout(self)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(0)
        root.addLayout(self._body)
        root.addWidget(self._band)

        self._apply_style()
        self._fit_height()
        self._init_identifier(identifier)

    # ── API pública ──────────────────────────────────────────────────────────

    @property
    def title(self) -> str:
        """Título do diálogo; vira o da janela quando não há `window_title`."""
        return self._title

    @property
    def model(self) -> DSDialogModel | None:
        """Cabeçalho exibido, ou `None` quando não há."""
        return self._model

    @property
    def content(self) -> QWidget | None:
        """Widget livre entre o cabeçalho e os botões."""
        return self._content

    @property
    def actions(self) -> tuple[DSDialogAction, ...]:
        """Ações da faixa de botões, na ordem de exibição."""
        return self._actions

    @property
    def buttons(self) -> tuple[DSButton, ...]:
        """Botões da faixa, na mesma ordem de `actions`."""
        return self._buttons

    @property
    def chosen(self) -> DSDialogAction | None:
        """Ação que fechou o diálogo; `None` se foi cancelado ou ainda está aberto."""
        return self._chosen

    @override
    def exec(self) -> DSDialogAction | None:
        """Abre o diálogo e devolve a ação escolhida, ou `None` se foi cancelado."""
        self._chosen = None
        super().exec()
        return self._chosen

    @classmethod
    def message(
        cls,
        parent,
        model: DSDialogModel,
        *,
        action_text: str = _DEFAULT_ACTION,
        window_title: str | None = None,
    ) -> None:
        """Mostra um aviso com um único botão, e espera ele ser fechado."""
        dialog = cls._for_model(
            parent,
            model,
            window_title,
            [DSDialogAction(action_text, DSDialogActionRole.PRIMARY, default=True)],
        )
        dialog.exec()
        dialog.deleteLater()

    @classmethod
    def confirm(
        cls,
        parent,
        model: DSDialogModel,
        action: str,
        *,
        destructive: bool = False,
        window_title: str | None = None,
    ) -> bool:
        """Pergunta se a ação deve seguir; `True` só quando ela é escolhida.

        O diálogo mostra a ação e `Cancelar`, e o Enter aciona `Cancelar` — confirmar exige escolha
        explícita. `destructive` pinta a ação com a cor de erro.
        """
        role = (
            DSDialogActionRole.DESTRUCTIVE
            if destructive
            else DSDialogActionRole.PRIMARY
        )
        confirm = DSDialogAction(action, role)
        cancel = DSDialogAction(_CANCEL_TEXT, DSDialogActionRole.CANCEL, default=True)
        dialog = cls._for_model(parent, model, window_title, [confirm, cancel])
        chosen = dialog.exec()
        dialog.deleteLater()
        return chosen is confirm

    # ── Fechamento ───────────────────────────────────────────────────────────

    @override
    def reject(self) -> None:
        cancel = next((a for a in self._actions if a.role.cancels), None)
        if cancel is None:
            self.done(QDialog.DialogCode.Rejected)
            return
        self._choose(cancel)

    def _choose(self, action: DSDialogAction) -> None:
        if action.on_trigger is not None and not action.on_trigger(self):
            return
        cancels = action.role.cancels
        self._chosen = None if cancels else action
        self.done(
            QDialog.DialogCode.Rejected if cancels else QDialog.DialogCode.Accepted
        )

    # ── Cabeçalho ────────────────────────────────────────────────────────────

    def _build_header(self, model: DSDialogModel) -> QWidget:
        header = QWidget()
        row = QHBoxLayout(header)
        row.setContentsMargins(0, 0, 0, 0)
        row.setSpacing(_ICON_GAP)
        if model.status is not None:
            row.addWidget(
                self._status_circle(model.status, model.icon),
                0,
                Qt.AlignmentFlag.AlignTop,
            )

        texts = QVBoxLayout()
        texts.setContentsMargins(0, 0, 0, 0)
        texts.setSpacing(_TEXT_GAP)
        for part, text, style in (
            (DSIdentifierPart.TITLE, model.title, DSLabelStyle.body_strong),
            (DSIdentifierPart.MESSAGE, model.message, DSLabelStyle.body),
            (DSIdentifierPart.DETAIL, model.detail, DSLabelStyle.body),
        ):
            if part is DSIdentifierPart.TITLE or text:
                label = DSLabel(text, style, number_of_lines=0, palette=self.palette)
                self._header_labels[part] = label
                texts.addWidget(label)
        row.addLayout(texts, 1)
        return header

    def _status_circle(self, status: DSStatusType, icon: DSIcon | None) -> DSCircle:
        tint = status.palette
        glyph = DSImageLabel(
            DSImage.from_icon(icon or _status_icon(status), size=_STATUS_GLYPH),
            DSIconSize.MD,
            tint.on_tint,
        )
        return DSCircle(_STATUS_CIRCLE, tint.tint, glyph)

    # ── Botões ───────────────────────────────────────────────────────────────

    def _build_band(self) -> QFrame:
        band = QFrame()
        ds_set_style_role(band, DSStyleRole.DIALOG_BAND)
        band.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        layout = QHBoxLayout(band)
        layout.setContentsMargins(
            _BAND_PADDING_H, _BAND_PADDING_V, _BAND_PADDING_H, _BAND_PADDING_V
        )
        layout.setSpacing(_BUTTON_GAP)
        layout.addStretch(1)
        for button in self._buttons:
            layout.addWidget(button)
        return band

    def _build_button(self, action: DSDialogAction) -> DSButton:
        button = DSButton(
            action.text,
            _BUTTON_TYPES[action.role],
            DSButtonWidth.AUTO,
            palette=self._button_palette(action),
        )
        button.setMinimumWidth(_BUTTON_MIN_WIDTH)
        button.setFixedHeight(_BUTTON_HEIGHT)
        button.setAutoDefault(action.default)
        button.setDefault(action.default)
        button.clicked.connect(lambda _=False, a=action: self._choose(a))
        return button

    def _button_palette(self, action: DSDialogAction) -> DSPalette:
        base = self.palette
        if action.palette is not None:
            return action.palette
        match action.role:
            case DSDialogActionRole.PRIMARY:
                return base
            case DSDialogActionRole.DESTRUCTIVE:
                return base
            case DSDialogActionRole.SECONDARY | DSDialogActionRole.CANCEL:
                return replace(
                    base,
                    surface_subtle=base.surface,
                    border=base.fill if action.default else base.border,
                )

    # ── Identificador ────────────────────────────────────────────────────────

    def _apply_identifier(self, identifier: str | None) -> None:
        super()._apply_identifier(identifier)
        for part, label in self._header_labels.items():
            label.set_identifier(ds_part_name(identifier, part))
        keys = [
            action.role if action.key is None else action.key
            for action in self._actions
        ]
        if identifier is not None:
            ds_unique_segments(keys)
        for button, key in zip(self._buttons, keys, strict=False):
            button.set_identifier(
                ds_part_name(identifier, DSIdentifierPart.ACTION, key)
            )

    # ── Estilo e geometria ───────────────────────────────────────────────────

    def _apply_palette(self) -> None:
        self._apply_style()

    def _apply_style(self) -> None:
        self.setStyleSheet(
            f"{ds_style_selector(DSStyleRole.DIALOG)} {{ background-color: {qss_color(self.palette.surface)}; }}"
            f"{ds_style_selector(DSStyleRole.DIALOG_BAND)} {{"
            f"  background-color: {qss_color(self.palette.surface_subtle)};"
            "  border: none;"
            f"  border-top: 1px solid {qss_color(self.palette.border)};"
            "}"
        )

    @override
    def event(self, event: QEvent) -> bool:
        handled = super().event(event)
        if event.type() == QEvent.Type.LayoutRequest:
            self._fit_height()
        return handled

    def _fit_height(self) -> None:
        body = self._body.totalHeightForWidth(self._width)
        if body < 0:
            body = self._body.sizeHint().height()
        height = body + self._band.sizeHint().height()
        if height != self.height() or height != self.minimumHeight():
            self.setFixedHeight(height)

    @classmethod
    def _for_model(
        cls,
        parent,
        model: DSDialogModel,
        window_title: str | None,
        actions: list[DSDialogAction],
    ) -> "DSDialog":
        app_name = QApplication.applicationDisplayName()
        return cls(
            parent,
            title=model.title,
            window_title=window_title or app_name or None,
            model=model,
            actions=actions,
        )


def _status_icon(status: DSStatusType) -> DSIcon:
    match status:
        case DSStatusType.SUCCESS:
            return DSIcon.CHECK_CIRCLE
        case DSStatusType.ERROR:
            return DSIcon.X_CIRCLE
        case DSStatusType.WARNING:
            return DSIcon.WARNING
        case DSStatusType.INFO:
            return DSIcon.INFO
