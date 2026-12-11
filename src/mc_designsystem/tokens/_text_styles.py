from dataclasses import dataclass
from enum import Enum

from ._typography import TYPOGRAPHY, DSTypographyToken


@dataclass(frozen=True)
class DSTextStyle:
    """Tipografia + papel de cor. `role` é o nome de um campo da `DSPalette` (ex: "text_muted")."""

    token:          DSTypographyToken
    role:           str
    letter_spacing: float = 0.0   # em (ex: 0.06 = 6%)
    uppercase:      bool  = False


# Um Enum cujo valor é o próprio DSTextStyle colide (alias) sempre que dois
# cases têm o mesmo token+cor+letter_spacing, apagando membros em silêncio.
# Resolver o DSTextStyle à parte, por uma chave string única, evita isso.
_TEXT_STYLES: dict[str, DSTextStyle] = {
    # ── Sans ──────────────────────────────────────────────────────────────
    "title":          DSTextStyle(TYPOGRAPHY.title,          "text",          -0.01),
    "numeric":        DSTextStyle(TYPOGRAPHY.numeric,        "text",          -0.02),
    "body":           DSTextStyle(TYPOGRAPHY.body,           "text"),
    "body_strong":    DSTextStyle(TYPOGRAPHY.body_strong,    "text"),
    "body_muted":     DSTextStyle(TYPOGRAPHY.body_muted,     "text_subtle"),
    "caption":        DSTextStyle(TYPOGRAPHY.caption,        "text_muted"),
    "caption_medium": DSTextStyle(TYPOGRAPHY.caption_medium, "text_muted"),
    "caption_strong": DSTextStyle(TYPOGRAPHY.caption_strong, "text"),
    "caption_muted":  DSTextStyle(TYPOGRAPHY.caption_muted,  "text_subtle"),
    "label":          DSTextStyle(TYPOGRAPHY.label,          "text_muted",  0.01),
    "overline":       DSTextStyle(TYPOGRAPHY.overline,       "text_muted",  0.06, uppercase=True),
    "overline_sm":    DSTextStyle(TYPOGRAPHY.overline_sm,    "text_muted",  0.06, uppercase=True),
    "nav_title":      DSTextStyle(TYPOGRAPHY.nav_title,      "text"),
    "nav_name":       DSTextStyle(TYPOGRAPHY.nav_name,       "text"),
    "nav_item":       DSTextStyle(TYPOGRAPHY.nav_item,       "text"),
    "nav_group":      DSTextStyle(TYPOGRAPHY.nav_group,      "text_subtle", 0.07, uppercase=True),

    # ── Mono ──────────────────────────────────────────────────────────────
    "mono_lg":     DSTextStyle(TYPOGRAPHY.mono_lg,     "text"),
    "mono_bold":   DSTextStyle(TYPOGRAPHY.mono_bold,   "text"),
    "mono":        DSTextStyle(TYPOGRAPHY.mono,        "text_muted"),
    "mono_strong": DSTextStyle(TYPOGRAPHY.mono_strong, "text"),
    "mono_muted":  DSTextStyle(TYPOGRAPHY.mono_muted,  "text_subtle"),
}


class DSLabelStyle(Enum):
    """Casos semânticos do moodboard. O componente extrai o DSTextStyle via `.text_style`."""

    title          = "title"
    numeric        = "numeric"
    body           = "body"
    body_strong    = "body_strong"
    body_muted     = "body_muted"
    caption        = "caption"
    caption_medium = "caption_medium"
    caption_strong = "caption_strong"
    caption_muted  = "caption_muted"
    label          = "label"
    overline       = "overline"
    overline_sm    = "overline_sm"
    nav_title      = "nav_title"
    nav_name       = "nav_name"
    nav_item       = "nav_item"
    nav_group      = "nav_group"

    mono_lg     = "mono_lg"
    mono_bold   = "mono_bold"
    mono        = "mono"
    mono_strong = "mono_strong"
    mono_muted  = "mono_muted"

    @property
    def text_style(self) -> DSTextStyle:
        return _TEXT_STYLES[self.value]
