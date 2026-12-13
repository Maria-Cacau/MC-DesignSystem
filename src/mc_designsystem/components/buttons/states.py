"""Estados de interação e de aparência dos botões."""

from enum import Enum, auto


class DSButtonState(Enum):
    """Estado do botão, aplicado com `DSButton.update_state`.

    `DISABLED` esmaece e bloqueia o botão; `LOADING` troca o texto por uma animação e ignora cliques,
    teclado e atalhos sem esmaecer.
    """

    DEFAULT = auto()
    DISABLED = auto()
    LOADING = auto()


class DSButtonVisualState(Enum):
    """Aparência instantânea de um botão, resolvida por `DSButtonBase.visual_state`.

    Quando mais de uma condição vale, a ordem de precedência é `DISABLED`, `CHECKED`, `PRESSED`,
    `HOVER`, `FOCUS` e `NORMAL`.
    """

    NORMAL = auto()
    HOVER = auto()
    PRESSED = auto()
    FOCUS = auto()
    DISABLED = auto()
    CHECKED = auto()
