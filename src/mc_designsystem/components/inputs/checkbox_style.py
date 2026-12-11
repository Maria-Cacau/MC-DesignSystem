from dataclasses import dataclass, field

from PyQt6.QtGui import QColor

from maria_cacau.design_system.v6.tokens import COLORS, with_alpha

_FOCUS_RING_ALPHA = 0.2
_DISABLED_ALPHA   = 0.6


@dataclass(frozen=True)
class DSCheckboxStyle:
    box_border:         QColor = field(default_factory=lambda: QColor(COLORS.border_default))
    box_border_hover:   QColor = field(default_factory=lambda: QColor(COLORS.fg_subtle))
    box_background:     QColor = field(default_factory=lambda: QColor(COLORS.bg_surface))
    checked_background: QColor = field(default_factory=lambda: QColor(COLORS.bg_brand))
    check_mark:         QColor = field(default_factory=lambda: QColor(COLORS.fg_inverse))
    focus_ring:         QColor = field(default_factory=lambda: with_alpha(COLORS.bg_accent, _FOCUS_RING_ALPHA))
    label:              QColor = field(default_factory=lambda: QColor(COLORS.fg_muted))
    label_disabled:     QColor = field(default_factory=lambda: with_alpha(COLORS.fg_subtle, _DISABLED_ALPHA))
