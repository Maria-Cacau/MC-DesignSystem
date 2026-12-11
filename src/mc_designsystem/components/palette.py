from dataclasses import dataclass, field

from PyQt6.QtGui import QColor

from maria_cacau.design_system.v6.tokens import (COLORS, DSStatusType,
                                                 with_alpha)

_FOCUS_RING_ALPHA = 0.2
_SHADOW_ALPHA     = 0.08
_DISABLED_ALPHA   = 0.6
_ACCENT_TINT_ALPHA = 0.04


@dataclass(frozen=True)
class DSPalette:
    """Paleta única consumida por todos os componentes, em papéis e não em peças.

    `DSPalette()` é a paleta do app; trocar um papel recolore todo componente que o usa.
    `focus_ring` e `shadow` são derivados dos papéis `accent` e `text`.
    """

    surface:        QColor = field(default_factory=lambda: QColor(COLORS.bg_surface))
    surface_subtle: QColor = field(default_factory=lambda: QColor(COLORS.bg_surface_subtle))
    fill:           QColor = field(default_factory=lambda: QColor(COLORS.bg_brand))
    fill_hover:     QColor = field(default_factory=lambda: QColor(COLORS.bg_brand_hovered))
    on_fill:        QColor = field(default_factory=lambda: QColor(COLORS.fg_inverse))
    accent:         QColor = field(default_factory=lambda: QColor(COLORS.bg_accent))
    tint:           QColor = field(default_factory=lambda: QColor(COLORS.bg_surface_subtle))
    on_tint:        QColor = field(default_factory=lambda: QColor(COLORS.fg_muted))
    text:           QColor = field(default_factory=lambda: QColor(COLORS.fg_default))
    text_muted:     QColor = field(default_factory=lambda: QColor(COLORS.fg_muted))
    text_subtle:    QColor = field(default_factory=lambda: QColor(COLORS.fg_subtle))
    text_disabled:  QColor = field(default_factory=lambda: with_alpha(COLORS.fg_subtle, _DISABLED_ALPHA))
    border:         QColor = field(default_factory=lambda: QColor(COLORS.border_default))
    border_subtle:  QColor = field(default_factory=lambda: QColor(COLORS.border_subtle))
    border_strong:  QColor = field(default_factory=lambda: QColor(COLORS.fg_subtle))
    border_focus:   QColor = field(default_factory=lambda: QColor(COLORS.border_focus))

    @property
    def focus_ring(self) -> QColor:
        return with_alpha(self.accent, _FOCUS_RING_ALPHA)

    @property
    def shadow(self) -> QColor:
        return with_alpha(self.text, _SHADOW_ALPHA)

    @classmethod
    def status(cls, status: DSStatusType) -> "DSPalette":
        """Paleta de um status: `tint`/`on_tint` pintam badge e notice; `fill` serve a um botão de status."""
        return cls(
            tint=QColor(status.background),
            on_tint=QColor(status.color),
            fill=QColor(status.color),
            fill_hover=QColor(status.color),
        )

    @classmethod
    def from_accent(cls, color: QColor) -> "DSPalette":
        """Cor livre: o fundo suave e o texto saem de uma cor só."""
        return cls(
            accent=QColor(color),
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
            tint=QColor(COLORS.bg_accent),
            on_tint=QColor(COLORS.bg_brand),
        )


class DSPaletteable:
    """Mixin de componentes coloridos por paleta: guarda a paleta e chama `_apply_palette` ao trocá-la."""

    @property
    def palette(self) -> DSPalette:
        return self._ds_palette

    def set_palette(self, palette: DSPalette | None) -> None:
        """`None` volta à paleta padrão do app."""
        self._ds_palette = palette or DSPalette()
        self._apply_palette()

    def _setup_palette(self, palette: DSPalette | None) -> None:
        self._ds_palette = palette or DSPalette()

    def _apply_palette(self) -> None:
        pass
