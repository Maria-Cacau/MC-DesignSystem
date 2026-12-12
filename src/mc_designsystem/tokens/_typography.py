"""Tokens de tipografia do design system."""

from dataclasses import dataclass

from PyQt6.QtGui import QFont

from ._fonts import DSFontFamily


@dataclass(frozen=True)
class DSTypographyToken:
    """Fonte de um papel visual: família, tamanho em pt, peso e dígitos tabulares opcionais.

    Com `tabular`, os dígitos têm largura uniforme (OpenType `tnum`), para alinhar colunas numéricas.
    """

    family: DSFontFamily
    size_pt: int
    weight: QFont.Weight
    tabular: bool = False  # OpenType tnum — dígitos de largura uniforme

    def to_qfont(self) -> QFont:
        """`QFont` equivalente ao token."""
        font = QFont(self.family.value.name, self.size_pt)
        font.setWeight(self.weight)
        if self.tabular:
            font.setFeature(QFont.Tag.fromString("tnum"), 1)
        return font


class DSTypographyTokens:
    """Um `DSTypographyToken` por papel visual do moodboard, em sans (Segoe UI Variable) e mono (Cascadia Code).

    `TYPOGRAPHY` é a instância única.
    """

    # ── Sans — Segoe UI Variable ─────────────────────────────────────────────
    title = DSTypographyToken(DSFontFamily.SANS, 20, QFont.Weight.DemiBold)
    numeric = DSTypographyToken(DSFontFamily.SANS, 22, QFont.Weight.Bold, tabular=True)
    subtitle = DSTypographyToken(DSFontFamily.SANS, 14, QFont.Weight.Medium)
    body = DSTypographyToken(DSFontFamily.SANS, 13, QFont.Weight.Normal)
    body_strong = DSTypographyToken(DSFontFamily.SANS, 13, QFont.Weight.DemiBold)
    body_muted = DSTypographyToken(DSFontFamily.SANS, 13, QFont.Weight.Normal)
    caption = DSTypographyToken(DSFontFamily.SANS, 12, QFont.Weight.Normal)
    caption_medium = DSTypographyToken(DSFontFamily.SANS, 12, QFont.Weight.Medium)
    caption_strong = DSTypographyToken(DSFontFamily.SANS, 12, QFont.Weight.DemiBold)
    caption_muted = DSTypographyToken(DSFontFamily.SANS, 11, QFont.Weight.Normal)
    label = DSTypographyToken(DSFontFamily.SANS, 11, QFont.Weight.Medium)
    overline = DSTypographyToken(DSFontFamily.SANS, 11, QFont.Weight.DemiBold)
    overline_sm = DSTypographyToken(DSFontFamily.SANS, 10, QFont.Weight.DemiBold)
    nav_title = DSTypographyToken(DSFontFamily.SANS, 13, QFont.Weight.Medium)
    nav_name = DSTypographyToken(DSFontFamily.SANS, 11, QFont.Weight.Bold)
    nav_item = DSTypographyToken(DSFontFamily.SANS, 11, QFont.Weight.Normal)
    nav_group = DSTypographyToken(DSFontFamily.SANS, 9, QFont.Weight.Bold)
    avatar_initials = DSTypographyToken(DSFontFamily.SANS, 14, QFont.Weight.ExtraBold)

    # ── Mono — Cascadia Code ─────────────────────────────────────────────────
    mono_lg = DSTypographyToken(DSFontFamily.MONO, 13, QFont.Weight.DemiBold)
    mono_bold = DSTypographyToken(DSFontFamily.MONO, 12, QFont.Weight.Bold)
    mono = DSTypographyToken(DSFontFamily.MONO, 12, QFont.Weight.Normal)
    mono_strong = DSTypographyToken(
        DSFontFamily.MONO, 12, QFont.Weight.DemiBold, tabular=True
    )
    mono_muted = DSTypographyToken(DSFontFamily.MONO, 11, QFont.Weight.Normal)


TYPOGRAPHY = DSTypographyTokens()
