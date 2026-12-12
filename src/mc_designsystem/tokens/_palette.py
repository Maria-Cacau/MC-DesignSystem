"""Paleta de cores por papel, consumida pelos componentes."""

from dataclasses import dataclass, field
from enum import StrEnum

from PyQt6.QtGui import QColor

from ._colors import COLORS, with_alpha

_FOCUS_RING_ALPHA = 0.2
_SHADOW_ALPHA = 0.08
_DISABLED_ALPHA = 0.6
_ACCENT_TINT_ALPHA = 0.04
_FILL_HOVER_DARKER = 110


def _token(color, alpha: float | None = None):
    return field(
        default_factory=lambda: (
            with_alpha(color, alpha) if alpha is not None else QColor(color)
        )
    )


class DSPaletteRole(StrEnum):
    """Papel de cor da `DSPalette`, para escolher uma cor por valor.

    O valor é o nome do campo correspondente; `palette.color(role)` devolve a cor.
    """

    SURFACE = "surface"
    SURFACE_SUBTLE = "surface_subtle"
    CANVAS = "canvas"
    SURFACE_HOVER = "surface_hover"
    FILL = "fill"
    FILL_HOVER = "fill_hover"
    ON_FILL = "on_fill"
    ACCENT = "accent"
    ON_ACCENT = "on_accent"
    TINT = "tint"
    ON_TINT = "on_tint"
    TEXT = "text"
    TEXT_MUTED = "text_muted"
    TEXT_SUBTLE = "text_subtle"
    TEXT_DISABLED = "text_disabled"
    BORDER = "border"
    BORDER_SUBTLE = "border_subtle"
    BORDER_STRONG = "border_strong"
    BORDER_FOCUS = "border_focus"


@dataclass(frozen=True)
class DSPalette:
    """Conjunto de cores por papel (superfície, texto, borda, acento) que todo componente consome.

    Os componentes pedem papéis, não cores: `DSPalette()` é a paleta do app, e trocar um papel
    recolore todo componente que o usa. Os campos `on_*` são o texto ou ícone sobre o papel de mesmo
    nome. É imutável — derive variações com `dataclasses.replace` ou com `from_accent`.

    ```python
    palette = DSPalette.from_accent(QColor("#7A3E2B"))
    button = DSButton("Salvar", palette=palette)
    ```
    """

    surface: QColor = _token(COLORS.bg_surface)
    surface_subtle: QColor = _token(COLORS.bg_surface_subtle)
    canvas: QColor = _token(COLORS.bg_canvas)
    surface_hover: QColor = _token(COLORS.border_subtle)
    fill: QColor = _token(COLORS.bg_brand)
    fill_hover: QColor = _token(COLORS.bg_brand_hovered)
    on_fill: QColor = _token(COLORS.fg_inverse)
    accent: QColor = _token(COLORS.bg_accent)
    on_accent: QColor = _token(COLORS.bg_brand)
    tint: QColor = _token(COLORS.bg_surface_subtle)
    on_tint: QColor = _token(COLORS.fg_muted)
    text: QColor = _token(COLORS.fg_default)
    text_muted: QColor = _token(COLORS.fg_muted)
    text_subtle: QColor = _token(COLORS.fg_subtle)
    text_disabled: QColor = _token(COLORS.fg_subtle, _DISABLED_ALPHA)
    border: QColor = _token(COLORS.border_default)
    border_subtle: QColor = _token(COLORS.border_subtle)
    border_strong: QColor = _token(COLORS.fg_subtle)
    border_focus: QColor = _token(COLORS.border_focus)

    def color(self, role: DSPaletteRole) -> QColor:
        """Cor do papel `role`."""
        return getattr(self, role.value)

    @property
    def focus_ring(self) -> QColor:
        """Anel de foco, derivado de `accent` com transparência."""
        return with_alpha(self.accent, _FOCUS_RING_ALPHA)

    @property
    def shadow(self) -> QColor:
        """Sombra, derivada de `text` com transparência."""
        return with_alpha(self.text, _SHADOW_ALPHA)

    @classmethod
    def from_accent(cls, color: QColor, on_color: QColor | None = None) -> "DSPalette":
        """Paleta a partir de uma cor: acento, preenchimento e fundo suave saem dela.

        `on_color` é o texto/ícone sobre `accent` e `fill`; sem ele, vale `COLORS.fg_inverse`.
        """
        on_color = QColor(COLORS.fg_inverse) if on_color is None else QColor(on_color)
        return cls(
            fill=QColor(color),
            fill_hover=color.darker(_FILL_HOVER_DARKER),
            on_fill=QColor(on_color),
            accent=QColor(color),
            on_accent=on_color,
            tint=with_alpha(color, _ACCENT_TINT_ALPHA),
            on_tint=QColor(color),
        )

    @classmethod
    def dark_brand(cls) -> "DSPalette":
        """Paleta escura, com texto claro sobre a cor da marca — a da sidebar."""
        return cls(
            surface=QColor(COLORS.bg_brand),
            fill=QColor(COLORS.fg_inverse),
            on_fill=QColor(COLORS.bg_brand),
            text=QColor(COLORS.fg_on_brand),
            text_muted=QColor(COLORS.fg_on_brand),
            text_subtle=QColor(COLORS.fg_on_brand_muted),
            text_disabled=QColor(COLORS.fg_on_brand_muted),
            accent=QColor(COLORS.bg_accent),
            on_accent=QColor(COLORS.bg_brand),
            tint=QColor(COLORS.bg_accent),
            on_tint=QColor(COLORS.bg_brand),
        )
