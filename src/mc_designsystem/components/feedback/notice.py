from PyQt6.QtCore import Qt
from PyQt6.QtGui import QColor
from PyQt6.QtWidgets import QFrame, QHBoxLayout, QLabel

from maria_cacau.design_system.v6.tokens import (COLORS, LAYOUT, TYPOGRAPHY,
                                                 DSIconSize,
                                                 DSStatusType, qss_color,
                                                 with_alpha)

from ..images._image_label import DSImageLabel
from ..images.image import DSImage

_PADDING_V    = LAYOUT.space8
_PADDING_H    = LAYOUT.space14
_GAP          = LAYOUT.space8
_BORDER_ALPHA = 0.2
_ACCENT_BG_ALPHA = 0.04
_OBJECT_NAME  = "DSNotice"


class DSNotice(QFrame):
    """Aviso inline com texto e ícone opcional.

    Cores, por precedência: `accent` > `status` > neutro. A imagem não tem padrão
    por status: quem consome escolhe. Tudo pode ser alterado depois de criado.
    """

    def __init__(
        self,
        text: str,
        image: DSImage | None = None,
        status: DSStatusType | None = None,
        accent: QColor | None = None,
        parent=None,
    ) -> None:
        super().__init__(parent)
        self.setObjectName(_OBJECT_NAME)
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        self._status = status
        self._accent = accent

        self._icon_label: DSImageLabel | None = None
        self._text_label = QLabel(text)
        self._text_label.setFont(TYPOGRAPHY.caption_medium.to_qfont())
        self._text_label.setWordWrap(True)
        self._text_label.setObjectName("DSNoticeText")

        self._layout = QHBoxLayout(self)
        self._layout.setContentsMargins(_PADDING_H, _PADDING_V, _PADDING_H, _PADDING_V)
        self._layout.setSpacing(_GAP)
        self._layout.addWidget(self._text_label, 1)

        self._image = image
        self._sync_icon()
        self._apply_colors()

    # ── API pública ──────────────────────────────────────────────────────────

    @property
    def text(self) -> str:
        return self._text_label.text()

    @property
    def image(self) -> DSImage | None:
        return self._image

    @property
    def status(self) -> DSStatusType | None:
        return self._status

    @property
    def accent(self) -> QColor | None:
        return self._accent

    def set_text(self, text: str) -> None:
        self._text_label.setText(text)

    def set_image(self, image: DSImage | None) -> None:
        """`None` remove a imagem."""
        self._image = image
        self._sync_icon()

    def set_status(self, status: DSStatusType | None) -> None:
        self._status = status
        self._apply_colors()

    def set_accent(self, accent: QColor | None) -> None:
        self._accent = accent
        self._apply_colors()

    # ── Interno ──────────────────────────────────────────────────────────────

    def _sync_icon(self) -> None:
        if self._image is None:
            if self._icon_label is not None:
                self._icon_label.deleteLater()
                self._icon_label = None
            return
        if self._icon_label is None:
            self._icon_label = DSImageLabel(self._image, DSIconSize.MD, self._text_color())
            self._layout.insertWidget(0, self._icon_label)
        else:
            self._icon_label.set_image(self._image)

    def _text_color(self) -> QColor:
        if self._accent is not None:
            return self._accent
        if self._status is not None:
            return self._status.color
        return COLORS.fg_default

    def _apply_colors(self) -> None:
        text = self._text_color()
        if self._accent is not None:
            background = with_alpha(self._accent, _ACCENT_BG_ALPHA)
            border     = with_alpha(self._accent, _BORDER_ALPHA)
        elif self._status is not None:
            background = self._status.background
            border     = with_alpha(self._status.color, _BORDER_ALPHA)
        else:
            background = QColor(0, 0, 0, 0)
            border     = COLORS.border_subtle

        self.setStyleSheet(
            f"#{_OBJECT_NAME} {{"
            f"  background-color: {qss_color(background)};"
            f"  border: 1px solid {qss_color(border)};"
            f"  border-radius: {LAYOUT.radius8}px;"
            "}"
            f"#DSNoticeText {{ color: {text.name()}; background: transparent; border: none; }}"
        )
        if self._icon_label is not None:
            self._icon_label.set_color(text)
