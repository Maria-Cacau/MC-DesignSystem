"""Stories of DSDialog (components/dialogs/dialog.py)."""

from PyQt6.QtCore import QSize
from PyQt6.QtWidgets import QVBoxLayout, QWidget

from mc_designsystem.components import (
    DSDialog,
    DSDialogAction,
    DSDialogActionRole,
    DSDialogModel,
    DSTextInput,
)
from mc_designsystem.tokens import DSIcon, DSStatusType
from tests.support.story import DSStory, DSStoryState

COMPONENT = DSDialog
DECLARED_STATES = frozenset({DSStoryState.DEFAULT, DSStoryState.ERROR})
PENDING = []
_NOTICE_SIZE = QSize(440, 224)
_FORM_SIZE = QSize(500, 240)
_FORM_ERROR_SIZE = QSize(500, 272)
_SHEETS_URL = "https://docs.google.com/spreadsheets/"
_PRIMARY = DSDialogActionRole.PRIMARY
_CANCEL = DSDialogActionRole.CANCEL
_DESTRUCTIVE = DSDialogActionRole.DESTRUCTIVE


def _notice(model: DSDialogModel) -> DSDialog:
    return DSDialog(
        title=model.title,
        model=model,
        actions=[DSDialogAction("OK", _PRIMARY, default=True)],
    )


def _confirm(model: DSDialogModel, action: str) -> DSDialog:
    return DSDialog(
        title=model.title,
        model=model,
        actions=[
            DSDialogAction(action, _DESTRUCTIVE),
            DSDialogAction("Cancelar", _CANCEL, default=True),
        ],
    )


def _form(link_text: str = "", name: str = "") -> DSDialog:
    link = DSTextInput(
        label="Link da planilha", placeholder=_SHEETS_URL + "...", text=link_text
    )
    field = DSTextInput(label="Nome", placeholder="Ex.: Maria Cacau", text=name)
    content = QWidget()
    stack = QVBoxLayout(content)
    stack.setContentsMargins(0, 0, 0, 0)
    stack.addWidget(link)
    stack.addWidget(field)

    def connect(dialog: DSDialog) -> bool:
        if not link.text.startswith(_SHEETS_URL):
            link.set_status(
                DSStatusType.ERROR,
                "Link inválido: use o endereço da planilha do Google",
            )
            return False
        return True

    return DSDialog(
        title="Conectar com planilha",
        width=460,
        content=content,
        actions=[
            DSDialogAction("Conectar", _PRIMARY, default=True, on_trigger=connect),
            DSDialogAction("Cancelar", _CANCEL),
        ],
    )


def _form_error() -> DSDialog:
    return _form("https://drive.google.com/file/d/1A2b", "P2026")


def _submit(dialog: DSDialog) -> None:
    dialog.buttons[0].click()


STORIES = [
    DSStory(
        DSDialog,
        "aviso-sucesso",
        DSStoryState.DEFAULT,
        lambda: _notice(
            DSDialogModel(
                "Planilha selecionada",
                '"P2026" foi selecionada com sucesso.',
                DSStatusType.SUCCESS,
            )
        ),
        _NOTICE_SIZE,
    ),
    DSStory(
        DSDialog,
        "aviso-erro",
        DSStoryState.DEFAULT,
        lambda: _notice(
            DSDialogModel(
                "Não foi possível consultar",
                'A planilha "P2026" não respondeu. Verifique a conexão e tente de novo.',
            )
        ),
        _NOTICE_SIZE,
    ),
    DSStory(
        DSDialog,
        "aviso-alerta",
        DSStoryState.DEFAULT,
        lambda: _notice(
            DSDialogModel(
                "Nenhum pedido no período",
                "Não há entregas a partir de 30/04/2026.",
                DSStatusType.WARNING,
            )
        ),
        _NOTICE_SIZE,
    ),
    DSStory(
        DSDialog,
        "confirmacao",
        DSStoryState.DEFAULT,
        lambda: _confirm(
            DSDialogModel(
                "Remover planilha?",
                '"P2026" deixará de aparecer nas consultas. Os dados na planilha não são apagados.',
                icon=DSIcon.ALERT_CIRCLE,
            ),
            "Remover",
        ),
        _NOTICE_SIZE,
    ),
    DSStory(
        DSDialog,
        "confirmacao-sair",
        DSStoryState.DEFAULT,
        lambda: _confirm(
            DSDialogModel(
                "Sair da conta?",
                "Você precisará entrar de novo para consultar as planilhas.",
                DSStatusType.INFO,
            ),
            "Sair",
        ),
        _NOTICE_SIZE,
    ),
    DSStory(DSDialog, "formulario", DSStoryState.DEFAULT, _form, _FORM_SIZE),
    DSStory(
        DSDialog,
        "formulario",
        DSStoryState.ERROR,
        _form_error,
        _FORM_ERROR_SIZE,
        interact=_submit,
    ),
]
