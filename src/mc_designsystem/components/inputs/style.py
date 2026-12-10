from dataclasses import dataclass, field

from PyQt6.QtGui import QColor

from maria_cacau.design_system.v6.tokens import COLORS, with_alpha

_FOCUS_RING_ALPHA = 0.2
_DISABLED_ALPHA   = 0.6


@dataclass(frozen=True)
class DSInputStyle:
    border:              QColor = field(default_factory=lambda: QColor(COLORS.border_default))
    border_focus:        QColor = field(default_factory=lambda: QColor(COLORS.border_focus))
    focus_ring:          QColor = field(default_factory=lambda: with_alpha(COLORS.bg_accent, _FOCUS_RING_ALPHA))
    background:          QColor = field(default_factory=lambda: QColor(COLORS.bg_surface))
    background_disabled: QColor = field(default_factory=lambda: QColor(COLORS.bg_surface_subtle))
    text:                QColor = field(default_factory=lambda: QColor(COLORS.fg_default))
    text_disabled:       QColor = field(default_factory=lambda: with_alpha(COLORS.fg_subtle, _DISABLED_ALPHA))
    placeholder:         QColor = field(default_factory=lambda: QColor(COLORS.fg_subtle))
    label:               QColor = field(default_factory=lambda: QColor(COLORS.fg_muted))
    required_mark:       QColor = field(default_factory=lambda: QColor(COLORS.status_error_fg))
