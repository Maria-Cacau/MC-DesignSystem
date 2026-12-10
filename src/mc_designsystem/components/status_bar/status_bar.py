from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QFrame, QHBoxLayout, QLabel

from maria_cacau.design_system.v6.components.indicators import DSDot
from maria_cacau.design_system.v6.tokens import (COLORS, LAYOUT, TYPOGRAPHY,
                                                 DSStatusType)

_HEIGHT        = 28
_PADDING_H     = LAYOUT.space14
_GAP           = LAYOUT.space8
_RADIUS        = LAYOUT.radius8
_OBJECT_NAME   = "DSStatusBar"
_TEXT_NAME     = "DSStatusBarText"
_TRAILING_NAME = "DSStatusBarTrailing"


class DSStatusBar(QFrame):

    def __init__(
        self,
        text: str = "",
        status: DSStatusType = DSStatusType.SUCCESS,
        trailing: str | None = None,
        dot: bool = True,
        blinking: bool = False,
        parent=None,
    ) -> None:
        super().__init__(parent)
        self.setObjectName(_OBJECT_NAME)
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        self.setFixedHeight(_HEIGHT)

        self._dot = DSDot(status.color, parent=self)

        self._text_label = QLabel(text)
        self._text_label.setObjectName(_TEXT_NAME)
        self._text_label.setFont(TYPOGRAPHY.caption_muted.to_qfont())

        self._trailing_label = QLabel()
        self._trailing_label.setObjectName(_TRAILING_NAME)
        self._trailing_label.setFont(TYPOGRAPHY.mono_muted.to_qfont())

        layout = QHBoxLayout(self)
        layout.setContentsMargins(_PADDING_H, 0, _PADDING_H, 0)
        layout.setSpacing(_GAP)
        layout.addWidget(self._dot)
        layout.addWidget(self._text_label, 1)
        layout.addWidget(self._trailing_label)

        self._status = status
        self._dot_visible = dot
        self._blinking = blinking
        self._apply_style()
        self.set_status(status)
        self.set_trailing(trailing)
        self.set_dot_visible(dot)

    # ── API pública ──────────────────────────────────────────────────────────

    @property
    def text(self) -> str:
        return self._text_label.text()

    @property
    def status(self) -> DSStatusType:
        return self._status

    @property
    def trailing(self) -> str | None:
        return self._trailing_label.text() if not self._trailing_label.isHidden() else None

    @property
    def dot_visible(self) -> bool:
        return self._dot_visible

    @property
    def blinking(self) -> bool:
        return self._blinking

    def set_text(self, text: str) -> None:
        self._text_label.setText(text)

    def set_status(self, status: DSStatusType) -> None:
        self._status = status
        self._dot.set_color(status.color)

    def set_trailing(self, text: str | None) -> None:
        self._trailing_label.setText(text or "")
        self._trailing_label.setVisible(text is not None)

    def set_dot_visible(self, visible: bool) -> None:
        self._dot_visible = visible
        self._dot.setVisible(visible)
        self._dot.blink.set_enabled(self._blinking)

    def set_blinking(self, blinking: bool) -> None:
        self._blinking = blinking
        self._dot.blink.set_enabled(blinking)

    # ── Interno ──────────────────────────────────────────────────────────────

    def _apply_style(self) -> None:
        text = COLORS.fg_subtle.name()
        self.setStyleSheet(
            f"#{_OBJECT_NAME} {{"
            f"  background-color: {COLORS.bg_surface.name()};"
            "  border: none;"
            f"  border-top: 1px solid {COLORS.border_subtle.name()};"
            "  border-top-left-radius: 0px;"
            "  border-top-right-radius: 0px;"
            f"  border-bottom-left-radius: {_RADIUS}px;"
            f"  border-bottom-right-radius: {_RADIUS}px;"
            "}"
            f"#{_TEXT_NAME}, #{_TRAILING_NAME} {{ color: {text}; background: transparent; border: none; }}"
        )
