from dataclasses import dataclass, field
from enum import StrEnum

from PyQt6.QtGui import QColor

from ._colors import COLORS, with_alpha

_FOCUS_RING_ALPHA = 0.2
_SHADOW_ALPHA = 0.08
_DISABLED_ALPHA = 0.6
_ACCENT_TINT_ALPHA = 0.04
_FILL_HOVER_DARKER = 110
_ON_ACCENT_LIGHTNESS = 0.5


def _token(color, alpha: float | None = None):
    return field(
        default_factory=lambda: (
            with_alpha(color, alpha) if alpha is not None else QColor(color)
        )
    )


class DSPaletteRole(StrEnum):
    """Papéis da `DSPalette`; o valor é o nome do campo correspondente."""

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
    """Paleta única consumida por todos os componentes, em papéis e não em peças.

    `DSPalette()` é a paleta do app; trocar um papel recolore todo componente que o usa.
    `on_accent` é o texto/ícone sobre `accent`. `focus_ring` e `shadow` são derivados dos papéis `accent` e `text`.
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
        """Cor do papel informado."""
        return getattr(self, role.value)

    @property
    def focus_ring(self) -> QColor:
        return with_alpha(self.accent, _FOCUS_RING_ALPHA)

    @property
    def shadow(self) -> QColor:
        return with_alpha(self.text, _SHADOW_ALPHA)

    @classmethod
    def from_accent(cls, color: QColor) -> "DSPalette":
        """Cor livre: o fundo suave e o texto saem de uma cor só; `on_accent` é o marrom da marca sobre cor clara e o branco sobre cor escura.

        O preenchimento (`fill`, `fill_hover`, `on_fill`) também sai da cor: o botão primário pinta nela, e `on_fill` repete `on_accent`.
        """
        on_accent = QColor(
            COLORS.bg_brand
            if color.lightnessF() > _ON_ACCENT_LIGHTNESS
            else COLORS.fg_inverse
        )
        return cls(
            fill=QColor(color),
            fill_hover=color.darker(_FILL_HOVER_DARKER),
            on_fill=QColor(on_accent),
            accent=QColor(color),
            on_accent=on_accent,
            tint=with_alpha(color, _ACCENT_TINT_ALPHA),
            on_tint=QColor(color),
        )

    @classmethod
    def dark_brand(cls) -> "DSPalette":
        """Superfície escura da sidebar: texto claro sobre o brand."""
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
