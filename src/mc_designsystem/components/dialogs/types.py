"""Tipos que descrevem as ações e o conteúdo do `DSDialog`."""

from collections.abc import Callable, Hashable
from dataclasses import dataclass
from enum import Enum
from typing import TYPE_CHECKING

from mc_designsystem.tokens import DSIcon, DSPalette, DSStatusType

if TYPE_CHECKING:
    from .dialog import DSDialog


class DSDialogActionRole(Enum):
    """Papel de uma ação do diálogo: define o visual do botão e se ele cancela.

    `PRIMARY` é preenchido; `SECONDARY` e `CANCEL` são contornados; `DESTRUCTIVE` é contornado na cor de erro.
    """

    PRIMARY = "primary"
    SECONDARY = "secondary"
    DESTRUCTIVE = "destructive"
    CANCEL = "cancel"

    @property
    def cancels(self) -> bool:
        """Se a ação cancela — é a que o Esc e o fechar da janela acionam."""
        return self is DSDialogActionRole.CANCEL


@dataclass(frozen=True)
class DSDialogAction:
    """Botão da faixa inferior do diálogo e o que acontece ao acioná-lo.

    `default` marca o botão acionado pelo Enter (no máximo um por diálogo); `palette` substitui a
    paleta do papel. `on_trigger` recebe o diálogo e devolve `False` para mantê-lo aberto — é onde
    mora a validação do conteúdo; sem ele, a ação sempre fecha. `key` nomeia o botão no identificador
    do diálogo (`confirm.action.save`); sem ela vale o nome do papel, e duas ações com o mesmo papel
    exigem `key` para um diálogo com identificador.
    """

    text: str
    role: DSDialogActionRole = DSDialogActionRole.PRIMARY
    default: bool = False
    palette: DSPalette | None = None
    on_trigger: Callable[["DSDialog"], bool] | None = None
    key: Hashable | None = None


@dataclass(frozen=True)
class DSDialogModel:
    """Cabeçalho de um aviso ou confirmação: ícone de status, título e mensagem.

    `status=None` omite o ícone; `icon` troca o glifo padrão do status, que continua definindo a cor;
    `detail` é um segundo parágrafo opcional.
    """

    title: str
    message: str
    status: DSStatusType | None = DSStatusType.ERROR
    detail: str | None = None
    icon: DSIcon | None = None
