"""Estados de interação do `DSButton`."""

from enum import Enum, auto


class DSButtonState(Enum):
    """Estado do botão, aplicado com `DSButton.update_state`.

    `DISABLED` esmaece e bloqueia o botão; `LOADING` troca o texto por uma animação e ignora cliques
    sem esmaecer.
    """

    DEFAULT = auto()
    DISABLED = auto()
    LOADING = auto()
