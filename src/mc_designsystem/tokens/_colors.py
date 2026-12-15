"""Tokens de cor semânticos do design system."""

# Valores de tokens/source/*.json. O gerador não está neste repositório: mude o JSON e este arquivo juntos.
from dataclasses import dataclass
from enum import StrEnum, unique

from PyQt6.QtGui import QColor


@unique
class _DSPalette(StrEnum):
    BROWN_900 = "#391B10"
    BROWN_800 = "#471800"
    ORANGE_300 = "#F9A879"
    ORANGE_500 = "#CF7347"
    WARM_0 = "#FFFFFF"
    WARM_50 = "#FAF6F3"
    WARM_100 = "#F6F1EC"
    WARM_150 = "#EAE7E4"
    WARM_200 = "#E5E0DC"
    WARM_300 = "#D8D3CE"
    WARM_500 = "#867F79"
    WARM_600 = "#817875"
    WARM_700 = "#61554E"
    WARM_900 = "#200B03"
    GREEN_50 = "#D3F7D3"
    GREEN_600 = "#097F23"
    AMBER_50 = "#FFEAC2"
    AMBER_500 = "#AE7200"
    RED_50 = "#FFE3DF"
    RED_600 = "#BD3838"
    BLUE_50 = "#D5EEFF"
    BLUE_600 = "#2474CF"


@dataclass(frozen=True)
class DSColorTokens:
    """Cores semânticas do app, nomeadas pelo uso: fundo (`bg_*`), texto (`fg_*`), borda e status.

    É a única fonte de cor do design system; `COLORS` é a instância única. Os componentes não
    leem estes tokens direto — recebem papéis da `DSPalette`, derivada deles. Os pares
    `status_*_fg`/`status_*_bg` são texto e fundo de cada `DSStatusType`.
    """

    bg_canvas: QColor
    bg_surface: QColor
    bg_surface_subtle: QColor
    bg_brand: QColor
    bg_brand_hovered: QColor
    bg_accent: QColor
    fg_default: QColor
    fg_muted: QColor
    fg_subtle: QColor
    fg_on_brand: QColor
    fg_inverse: QColor
    fg_on_brand_muted: QColor
    border_default: QColor
    border_subtle: QColor
    border_focus: QColor
    status_success_fg: QColor
    status_success_bg: QColor
    status_warning_fg: QColor
    status_warning_bg: QColor
    status_error_fg: QColor
    status_error_bg: QColor
    status_info_fg: QColor
    status_info_bg: QColor


COLORS = DSColorTokens(
    bg_canvas=QColor(_DSPalette.WARM_50),
    bg_surface=QColor(_DSPalette.WARM_0),
    bg_surface_subtle=QColor(_DSPalette.WARM_100),
    bg_brand=QColor(_DSPalette.BROWN_900),
    bg_brand_hovered=QColor(_DSPalette.BROWN_800),
    bg_accent=QColor(_DSPalette.ORANGE_300),
    fg_default=QColor(_DSPalette.WARM_900),
    fg_muted=QColor(_DSPalette.WARM_700),
    fg_subtle=QColor(_DSPalette.WARM_500),
    fg_on_brand=QColor(_DSPalette.WARM_200),
    fg_inverse=QColor(_DSPalette.WARM_0),
    fg_on_brand_muted=QColor(_DSPalette.WARM_600),
    border_default=QColor(_DSPalette.WARM_300),
    border_subtle=QColor(_DSPalette.WARM_150),
    border_focus=QColor(_DSPalette.ORANGE_500),
    status_success_fg=QColor(_DSPalette.GREEN_600),
    status_success_bg=QColor(_DSPalette.GREEN_50),
    status_warning_fg=QColor(_DSPalette.AMBER_500),
    status_warning_bg=QColor(_DSPalette.AMBER_50),
    status_error_fg=QColor(_DSPalette.RED_600),
    status_error_bg=QColor(_DSPalette.RED_50),
    status_info_fg=QColor(_DSPalette.BLUE_600),
    status_info_bg=QColor(_DSPalette.BLUE_50),
)


def with_alpha(color: QColor, alpha: float) -> QColor:
    """Cópia de `color` com transparência `alpha` (0.0 a 1.0), sem alterar o token original."""
    # Os tokens são instâncias de QColor compartilhadas: alterar uma recoloriria todo o app.
    result = QColor(color)
    result.setAlphaF(alpha)
    return result


def qss_color(color: QColor) -> str:
    """Cor no formato `rgba(r, g, b, a)` aceito pelo QSS, com `a` de 0 a 255."""
    return f"rgba({color.red()}, {color.green()}, {color.blue()}, {color.alpha()})"
