"""Estilos de texto: tipografia combinada com o papel de cor."""

from dataclasses import dataclass
from enum import Enum

from PyQt6.QtGui import QFont

from ._palette import DSPaletteRole
from ._typography import TYPOGRAPHY, DSTypographyToken


@dataclass(frozen=True)
class DSTextStyle:
    """Estilo de texto completo: tipografia, cor e tratamentos opcionais.

    `role` é o papel da `DSPalette` que dá a cor do texto. `letter_spacing` é uma fração do tamanho
    da fonte (0.06 = 6%); `uppercase` indica que o componente exibe o texto em caixa alta.
    """

    token: DSTypographyToken
    role: DSPaletteRole
    letter_spacing: float | None = None
    uppercase: bool = False

    def to_qfont(self) -> QFont:
        """Fonte do token, com o espaçamento entre letras aplicado quando o estilo o define."""
        font = self.token.to_qfont()
        if self.letter_spacing is not None:
            font.setLetterSpacing(
                QFont.SpacingType.AbsoluteSpacing,
                self.letter_spacing * font.pointSizeF(),
            )
        return font


# Um Enum cujo valor é o próprio DSTextStyle colide (alias) sempre que dois
# cases têm o mesmo token+cor+letter_spacing, apagando membros em silêncio.
# Resolver o DSTextStyle à parte, por uma chave string única, evita isso.
_TEXT_STYLES: dict[str, DSTextStyle] = {
    # ── Sans ──────────────────────────────────────────────────────────────
    "title": DSTextStyle(TYPOGRAPHY.title, DSPaletteRole.TEXT),
    "numeric": DSTextStyle(TYPOGRAPHY.numeric, DSPaletteRole.TEXT),
    "body": DSTextStyle(TYPOGRAPHY.body, DSPaletteRole.TEXT),
    "body_strong": DSTextStyle(TYPOGRAPHY.body_strong, DSPaletteRole.TEXT),
    "body_muted": DSTextStyle(TYPOGRAPHY.body_muted, DSPaletteRole.TEXT_SUBTLE),
    "caption": DSTextStyle(TYPOGRAPHY.caption, DSPaletteRole.TEXT_MUTED),
    "caption_medium": DSTextStyle(TYPOGRAPHY.caption_medium, DSPaletteRole.TEXT_MUTED),
    "caption_strong": DSTextStyle(TYPOGRAPHY.caption_strong, DSPaletteRole.TEXT),
    "caption_muted": DSTextStyle(TYPOGRAPHY.caption_muted, DSPaletteRole.TEXT_SUBTLE),
    "label": DSTextStyle(TYPOGRAPHY.label, DSPaletteRole.TEXT_MUTED),
    "overline": DSTextStyle(
        TYPOGRAPHY.overline, DSPaletteRole.TEXT_MUTED, uppercase=True
    ),
    "overline_sm": DSTextStyle(
        TYPOGRAPHY.overline_sm, DSPaletteRole.TEXT_MUTED, uppercase=True
    ),
    "nav_title": DSTextStyle(TYPOGRAPHY.nav_title, DSPaletteRole.TEXT),
    "nav_name": DSTextStyle(TYPOGRAPHY.nav_name, DSPaletteRole.TEXT),
    "nav_item": DSTextStyle(TYPOGRAPHY.nav_item, DSPaletteRole.TEXT),
    "nav_group": DSTextStyle(
        TYPOGRAPHY.nav_group, DSPaletteRole.TEXT_SUBTLE, uppercase=True
    ),
    "avatar_initials": DSTextStyle(
        TYPOGRAPHY.avatar_initials, DSPaletteRole.ON_ACCENT, -0.02
    ),
    "overline_sm_subtle": DSTextStyle(
        TYPOGRAPHY.overline_sm, DSPaletteRole.TEXT_SUBTLE, uppercase=True
    ),
    # ── Mono ──────────────────────────────────────────────────────────────
    "mono_lg": DSTextStyle(TYPOGRAPHY.mono_lg, DSPaletteRole.TEXT),
    "mono_bold": DSTextStyle(TYPOGRAPHY.mono_bold, DSPaletteRole.TEXT),
    "mono": DSTextStyle(TYPOGRAPHY.mono, DSPaletteRole.TEXT_MUTED),
    "mono_strong": DSTextStyle(TYPOGRAPHY.mono_strong, DSPaletteRole.TEXT),
    "mono_muted": DSTextStyle(TYPOGRAPHY.mono_muted, DSPaletteRole.TEXT_SUBTLE),
}


class DSLabelStyle(Enum):
    """Estilo de texto semântico do moodboard, escolhido pelo papel e não pela fonte.

    Os membros `mono*` usam a fonte monoespaçada. O componente obtém o `DSTextStyle` correspondente
    com `text_style`.
    """

    title = "title"
    numeric = "numeric"
    body = "body"
    body_strong = "body_strong"
    body_muted = "body_muted"
    caption = "caption"
    caption_medium = "caption_medium"
    caption_strong = "caption_strong"
    caption_muted = "caption_muted"
    label = "label"
    overline = "overline"
    overline_sm = "overline_sm"
    nav_title = "nav_title"
    nav_name = "nav_name"
    nav_item = "nav_item"
    nav_group = "nav_group"
    avatar_initials = "avatar_initials"
    overline_sm_subtle = "overline_sm_subtle"

    mono_lg = "mono_lg"
    mono_bold = "mono_bold"
    mono = "mono"
    mono_strong = "mono_strong"
    mono_muted = "mono_muted"

    @property
    def text_style(self) -> DSTextStyle:
        """`DSTextStyle` associado a este caso."""
        return _TEXT_STYLES[self.value]
