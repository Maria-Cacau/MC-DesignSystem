from dataclasses import dataclass


@dataclass(frozen=True)
class DSBadgeStyle:
    """Conteúdo do badge: texto e se mostra o dot. As cores vêm da `DSPalette` do componente."""

    text: str | None = None
    dot:  bool = True
