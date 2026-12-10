from dataclasses import dataclass, field

from PyQt6.QtGui import QColor

from maria_cacau.design_system.v6.tokens import COLORS, with_alpha

_SHADOW_ALPHA = 0.08
_DISABLED_ALPHA = 0.6


@dataclass(frozen=True)
class DSTabsStyle:
    track:            QColor = field(default_factory=lambda: QColor(COLORS.bg_surface_subtle))
    track_border:     QColor = field(default_factory=lambda: QColor(COLORS.border_subtle))
    indicator:        QColor = field(default_factory=lambda: QColor(COLORS.bg_surface))
    indicator_shadow: QColor = field(default_factory=lambda: with_alpha(COLORS.fg_default, _SHADOW_ALPHA))
    text:             QColor = field(default_factory=lambda: QColor(COLORS.fg_muted))
    text_hover:       QColor = field(default_factory=lambda: QColor(COLORS.fg_default))
    text_active:      QColor = field(default_factory=lambda: QColor(COLORS.fg_default))
    text_disabled:    QColor = field(default_factory=lambda: with_alpha(COLORS.fg_subtle, _DISABLED_ALPHA))


@dataclass(frozen=True)
class DSSegmentedStyle:
    border:           QColor = field(default_factory=lambda: QColor(COLORS.border_default))
    background:       QColor = field(default_factory=lambda: QColor(COLORS.bg_surface))
    background_hover: QColor = field(default_factory=lambda: QColor(COLORS.bg_surface_subtle))
    selected:         QColor = field(default_factory=lambda: QColor(COLORS.bg_brand))
    text:             QColor = field(default_factory=lambda: QColor(COLORS.fg_muted))
    text_selected:    QColor = field(default_factory=lambda: QColor(COLORS.fg_inverse))
    text_disabled:    QColor = field(default_factory=lambda: with_alpha(COLORS.fg_subtle, _DISABLED_ALPHA))
