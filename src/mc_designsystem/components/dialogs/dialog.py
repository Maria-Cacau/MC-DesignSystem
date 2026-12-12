from dataclasses import replace

from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (
    QApplication,
    QDialog,
    QFrame,
    QGridLayout,
    QHBoxLayout,
    QVBoxLayout,
    QWidget,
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

from ..buttons import DSButton, DSButtonState, DSButtonType, DSButtonWidth
from ..images._image_label import DSImageLabel
from ..images.image import DSImage
from ..inputs.text_input import DSTextInput
from ..label.label import DSLabel
from ..palette import DSPaletteable
from .types import (
    DSDialogAction,
    DSDialogActionRole,
    DSDialogField,
    DSDialogModel,
)

_DIALOG_WIDTH = 400
_FORM_WIDTH = 460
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
_LABEL_COLUMN = 112
_FIELD_HEIGHT = 34
_FIELD_COLUMN_GAP = LAYOUT.space16
_ROW_GAP = LAYOUT.space12
_DEFAULT_ACTION = "OK"
_CANCEL_TEXT = "Cancelar"
_OBJECT_NAME = "DSDialog"
_BAND_NAME = "DSDialogBand"
_CIRCLE_NAME = "DSDialogStatus"


class DSDialog(DSPaletteable, QDialog):
    """Diálogo modal com a barra de título do sistema.

    O corpo mostra, na ordem: cabeçalho (`model`: ícone de status, título e mensagem), conteúdo livre
    (`content`, qualquer QWidget) e a faixa de botões (`actions`). Tudo pode ser dado no construtor ou
    depois, por `set_model`, `set_content`, `set_fields` e `set_actions`.

    `exec()` devolve a `DSDialogAction` escolhida, ou `None` quando o diálogo fecha por uma ação `CANCEL`
    (botão, Esc ou fechar da janela) ou sem ação nenhuma; por isso `if dialog.exec():` só é verdadeiro
    quando uma ação de confirmação fechou o diálogo.

    A validação mora na ação: `DSDialogAction.on_trigger` recebe o diálogo, lê `values`, marca os campos
    inválidos com `set_field_error` e devolve `False` para manter o diálogo aberto.

    ```python
    def connect(dialog: DSDialog) -> bool:
        link = dialog.values["link"]
        if not link.startswith("https://docs.google.com/spreadsheets/"):
            dialog.set_field_error("link", "Link inválido: use o endereço da planilha do Google")
            return False
        return True

    dialog = DSDialog(
        parent,
        title="Conectar com planilha",
        fields=[
            DSDialogField("link", "Link da planilha", placeholder="https://docs.google.com/spreadsheets/..."),
            DSDialogField("name", "Nome", placeholder="Ex.: Maria Cacau"),
        ],
        actions=[
            DSDialogAction("Conectar", DSDialogActionRole.PRIMARY, default=True, on_trigger=connect),
            DSDialogAction("Cancelar", DSDialogActionRole.CANCEL),
        ],
    )
    if dialog.exec():
        values = dialog.values
    ```

    Campos `required` mantêm as ações de confirmação desabilitadas até terem valor. Os atalhos `message` e
    `confirm` montam os avisos e perguntas comuns.
    """

    def __init__(
        self,
        parent=None,
        *,
        title: str,
        window_title: str | None = None,
        palette: DSPalette | None = None,
        model: DSDialogModel | None = None,
        content: QWidget | None = None,
        fields: list[DSDialogField] | None = None,
        actions: list[DSDialogAction] | None = None,
    ) -> None:
        super().__init__(parent)
        self._setup_palette(palette)
        self._title = title
        self._model: DSDialogModel | None = None
        self._actions: tuple[DSDialogAction, ...] = ()
        self._buttons: tuple[DSButton, ...] = ()
        self._chosen: DSDialogAction | None = None
        self._fields: tuple[DSDialogField, ...] = ()
        self._inputs: dict[str, DSTextInput] = {}
        self._content: QWidget | None = None

        self.setObjectName(_OBJECT_NAME)
        self.setModal(True)
        self.setWindowTitle(window_title or title)
        self.setWindowFlag(Qt.WindowType.WindowContextHelpButtonHint, False)
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        self._width = _DIALOG_WIDTH
        self.setFixedWidth(self._width)

        self._header: QWidget | None = None
        self._body = QVBoxLayout()
        self._body.setContentsMargins(_PADDING, _PADDING, _PADDING, _PADDING)
        self._body.setSpacing(_BODY_GAP)

        self._band = QFrame()
        self._band.setObjectName(_BAND_NAME)
        self._band.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        self._band_layout = QHBoxLayout(self._band)
        self._band_layout.setContentsMargins(
            _BAND_PADDING_H, _BAND_PADDING_V, _BAND_PADDING_H, _BAND_PADDING_V
        )
        self._band_layout.setSpacing(_BUTTON_GAP)
        self._band_layout.addStretch(1)

        root = QVBoxLayout(self)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(0)
        root.addLayout(self._body)
        root.addWidget(self._band)

        self._apply_style()

        if model is not None:
            self.set_model(model)
        if content is not None:
            self.set_content(content)
        if fields is not None:
            self.set_fields(fields)
        if actions is not None:
            self.set_actions(actions)

    # ── API pública ──────────────────────────────────────────────────────────

    @property
    def title(self) -> str:
        return self._title

    @property
    def model(self) -> DSDialogModel | None:
        return self._model

    @property
    def content(self) -> QWidget | None:
        return self._content

    @property
    def actions(self) -> tuple[DSDialogAction, ...]:
        return self._actions

    @property
    def buttons(self) -> tuple[DSButton, ...]:
        """Botões da faixa, na mesma ordem de `actions`."""
        return self._buttons

    @property
    def chosen(self) -> DSDialogAction | None:
        return self._chosen

    @property
    def fields(self) -> tuple[DSDialogField, ...]:
        return self._fields

    @property
    def inputs(self) -> dict[str, DSTextInput]:
        return self._inputs

    @property
    def values(self) -> dict[str, str]:
        return {key: field.text for key, field in self._inputs.items()}

    def set_model(self, model: DSDialogModel | None) -> None:
        self._model = model
        self._rebuild_header()

    def set_content(self, widget: QWidget | None) -> None:
        if self._content is not None:
            self._body.removeWidget(self._content)
            self._content.setParent(None)
            self._content.deleteLater()
        self._content = widget
        if widget is not None:
            self._body.addWidget(widget)
        self._body_changed()

    def set_actions(self, actions: list[DSDialogAction]) -> None:
        if sum(action.default for action in actions) > 1:
            raise ValueError("Only one action can be the default.")
        self._actions = tuple(actions)
        self._rebuild_buttons()

    def set_fields(self, fields: list[DSDialogField]) -> None:
        """Monta o formulário. As ações que confirmam ficam desabilitadas até os campos obrigatórios terem valor."""
        self._fields = tuple(fields)
        self._inputs = {}
        self._width = _FORM_WIDTH
        self.setFixedWidth(self._width)
        self.set_content(self._build_form())
        self._refresh_submit_state()

    def set_field_error(self, key: str, message: str) -> None:
        """Mostra `message` sob o campo `key`; editar o campo limpa o erro."""
        self._inputs[key].set_status(DSStatusType.ERROR, message)
        self._content.layout().activate()
        self._body_changed()

    def exec(self) -> DSDialogAction | None:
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
        """Aviso com um único botão primário, que é o padrão."""
        dialog = cls._for_model(parent, model, window_title)
        dialog.set_actions(
            [DSDialogAction(action_text, DSDialogActionRole.PRIMARY, default=True)]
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
        """Pergunta com a ação e `Cancelar`; o padrão (Enter) é `Cancelar`. `True` só se a ação foi escolhida."""
        role = (
            DSDialogActionRole.DESTRUCTIVE
            if destructive
            else DSDialogActionRole.PRIMARY
        )
        confirm = DSDialogAction(action, role)
        cancel = DSDialogAction(_CANCEL_TEXT, DSDialogActionRole.CANCEL, default=True)
        dialog = cls._for_model(parent, model, window_title)
        dialog.set_actions([confirm, cancel])
        chosen = dialog.exec()
        dialog.deleteLater()
        return chosen is confirm

    # ── Fechamento ───────────────────────────────────────────────────────────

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

    # ── Formulário ───────────────────────────────────────────────────────────

    def _build_form(self) -> QWidget:
        form = QWidget()
        grid = QGridLayout(form)
        grid.setContentsMargins(0, 0, 0, 0)
        grid.setHorizontalSpacing(_FIELD_COLUMN_GAP)
        grid.setVerticalSpacing(_ROW_GAP)
        grid.setColumnMinimumWidth(0, _LABEL_COLUMN)
        grid.setColumnStretch(1, 1)
        for row, spec in enumerate(self._fields):
            label = DSLabel(spec.label, palette=self.palette)
            label.setFixedSize(_LABEL_COLUMN, _FIELD_HEIGHT)
            field = DSTextInput(
                placeholder=spec.placeholder,
                required=spec.required,
                palette=self.palette,
            )
            if spec.mask is not None:
                field.set_mask(spec.mask)
            field.set_text(spec.value)
            field.text_changed.connect(
                lambda _, key=spec.key: self._on_field_edited(key)
            )
            self._inputs[spec.key] = field
            grid.addWidget(label, row, 0, Qt.AlignmentFlag.AlignTop)
            grid.addWidget(field, row, 1, Qt.AlignmentFlag.AlignTop)
        return form

    def _on_field_edited(self, key: str) -> None:
        self._inputs[key].set_status(None)
        self._content.layout().activate()
        self._body_changed()
        self._refresh_submit_state()

    def _is_complete(self) -> bool:
        return all(
            self._inputs[spec.key].text.strip()
            for spec in self._fields
            if spec.required
        )

    def _refresh_submit_state(self) -> None:
        enabled = self._is_complete()
        for action, button in zip(self._actions, self._buttons):
            if action.role.submits:
                button.update_state(
                    DSButtonState.DEFAULT if enabled else DSButtonState.DISABLED
                )
                button.setGraphicsEffect(None)

    # ── Cabeçalho ────────────────────────────────────────────────────────────

    def _rebuild_header(self) -> None:
        if self._header is not None:
            self._body.removeWidget(self._header)
            self._header.setParent(None)
            self._header.deleteLater()
            self._header = None
        if self._model is not None:
            self._header = self._build_header(self._model)
            self._body.insertWidget(0, self._header)
        self._body_changed()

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
        texts.addWidget(
            DSLabel(
                model.title,
                DSLabelStyle.body_strong,
                number_of_lines=0,
                palette=self.palette,
            )
        )
        for paragraph in (model.message, model.detail):
            if paragraph:
                texts.addWidget(
                    DSLabel(
                        paragraph,
                        DSLabelStyle.body,
                        number_of_lines=0,
                        palette=self.palette,
                    )
                )
        row.addLayout(texts, 1)
        return header

    def _status_circle(self, status: DSStatusType, icon: DSIcon | None) -> QFrame:
        tint = status.palette
        circle = QFrame()
        circle.setObjectName(_CIRCLE_NAME)
        circle.setFixedSize(_STATUS_CIRCLE, _STATUS_CIRCLE)
        circle.setStyleSheet(
            f"#{_CIRCLE_NAME} {{ background-color: {qss_color(tint.tint)};"
            f" border: none; border-radius: {_STATUS_CIRCLE // 2}px; }}"
        )
        glyph = DSImageLabel(
            DSImage.from_icon(icon or _status_icon(status), size=_STATUS_GLYPH),
            DSIconSize.MD,
            tint.on_tint,
            circle,
        )
        layout = QHBoxLayout(circle)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.addWidget(glyph, 0, Qt.AlignmentFlag.AlignCenter)
        return circle

    # ── Botões ───────────────────────────────────────────────────────────────

    def _rebuild_buttons(self) -> None:
        for button in self._buttons:
            self._band_layout.removeWidget(button)
            button.setParent(None)
            button.deleteLater()
        self._buttons = tuple(self._build_button(a) for a in self._actions)
        for button in self._buttons:
            self._band_layout.addWidget(button)
        self._refresh_submit_state()
        self._body_changed()

    def _build_button(self, action: DSDialogAction) -> DSButton:
        filled = action.role is DSDialogActionRole.PRIMARY
        button = DSButton(
            action.text,
            DSButtonType.PRIMARY if filled else DSButtonType.SECONDARY,
            DSButtonWidth.AUTO,
            palette=self._button_palette(action),
        )
        button.setMinimumWidth(_BUTTON_MIN_WIDTH)
        button.setFixedHeight(_BUTTON_HEIGHT)
        button.setAutoDefault(action.default)
        button.setDefault(action.default)
        if action.role.submits:
            button.setStyleSheet(button.styleSheet() + self._disabled_rule())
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
                error = DSStatusType.ERROR
                return replace(
                    base,
                    surface_subtle=base.surface,
                    surface_hover=error.palette.tint,
                    text=error.color,
                    border=error.color,
                )
            case DSDialogActionRole.SECONDARY | DSDialogActionRole.CANCEL:
                return replace(
                    base,
                    surface_subtle=base.surface,
                    border=base.fill if action.default else base.border,
                )

    def _disabled_rule(self) -> str:
        palette = self.palette
        return (
            " QPushButton:disabled {"
            f"  background-color: {qss_color(palette.surface_subtle)};"
            f"  color: {qss_color(palette.text_subtle)};"
            f"  border: 1px solid {qss_color(palette.border)};"
            "}"
        )

    # ── Estilo ───────────────────────────────────────────────────────────────

    def _apply_palette(self) -> None:
        self._apply_style()
        self._rebuild_header()
        self._rebuild_buttons()

    def _apply_style(self) -> None:
        self.setStyleSheet(
            f"#{_OBJECT_NAME} {{ background-color: {qss_color(self.palette.surface)}; }}"
            f"#{_BAND_NAME} {{"
            f"  background-color: {qss_color(self.palette.surface_subtle)};"
            "  border: none;"
            f"  border-top: 1px solid {qss_color(self.palette.border)};"
            "}"
        )

    def _body_changed(self) -> None:
        body = self._body.totalHeightForWidth(self._width)
        if body < 0:
            body = self._body.sizeHint().height()
        self.layout().invalidate()
        self.setFixedHeight(body + self._band.sizeHint().height())

    @classmethod
    def _for_model(
        cls, parent, model: DSDialogModel, window_title: str | None
    ) -> "DSDialog":
        app_name = QApplication.applicationDisplayName()
        dialog = cls(
            parent, title=model.title, window_title=window_title or app_name or None
        )
        dialog.set_model(model)
        return dialog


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
