from collections.abc import Callable
from dataclasses import dataclass
from enum import Enum
from typing import TYPE_CHECKING

from mc_designsystem.helpers import DSInputMask
from mc_designsystem.tokens import DSIcon, DSPalette, DSStatusType

if TYPE_CHECKING:
    from .dialog import DSDialog


class DSDialogActionRole(Enum):
    """Papel de uma ação na faixa de botões do diálogo."""

    PRIMARY = "primary"
    SECONDARY = "secondary"
    DESTRUCTIVE = "destructive"
    CANCEL = "cancel"

    @property
    def submits(self) -> bool:
        """Ações que confirmam o diálogo: ficam desabilitadas enquanto o formulário está incompleto."""
        return self in (DSDialogActionRole.PRIMARY, DSDialogActionRole.DESTRUCTIVE)

    @property
    def cancels(self) -> bool:
        """A ação que o Esc e o fechar da janela acionam."""
        return self is DSDialogActionRole.CANCEL


@dataclass(frozen=True)
class DSDialogAction:
    """Um botão da faixa inferior. `default` é o botão acionado pelo Enter; `palette`, quando dado, substitui a paleta do papel no botão. `on_trigger` roda ao acionar a ação, com o diálogo: `True` fecha o diálogo com a ação, `False` o mantém aberto; sem ele, a ação sempre fecha."""

    text: str
    role: DSDialogActionRole = DSDialogActionRole.PRIMARY
    default: bool = False
    palette: DSPalette | None = None
    on_trigger: Callable[["DSDialog"], bool] | None = None


@dataclass(frozen=True)
class DSDialogModel:
    """Conteúdo textual de um aviso ou confirmação. `status=None` omite o ícone; `icon` troca o glifo padrão do status (a cor segue o status); `detail` é um segundo parágrafo opcional."""

    title: str
    message: str
    status: DSStatusType | None = DSStatusType.ERROR
    detail: str | None = None
    icon: DSIcon | None = None


@dataclass(frozen=True)
class DSDialogField:
    """Campo de texto de um formulário; `key` é a chave do valor no resultado."""

    key: str
    label: str
    placeholder: str = ""
    required: bool = True
    value: str = ""
    mask: DSInputMask | None = None
