from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont
from PyQt6.QtWidgets import QLabel, QVBoxLayout

from maria_cacau.design_system.v6.tokens import (COLORS, LAYOUT, TYPOGRAPHY,
                                                 DSIcon, DSIconSize)

from ..containers import DSContainer, DSContainerStyle
from ..images._image_label import DSImageLabel
from ..images.image import DSImage

_PADDING_V    = 2 * LAYOUT.space20
_PADDING_H    = LAYOUT.space20
_ICON_GAP     = LAYOUT.space12
_MESSAGE_GAP  = LAYOUT.space4

_TITLE_FONT = TYPOGRAPHY.subtitle

_CENTER = Qt.AlignmentFlag.AlignHCenter


class DSEmptyState(DSContainer):
    """Estado vazio centralizado: ícone, título e mensagem opcionais.

    Por padrão não tem borda nem fundo, como nas telas reais; `bordered=True`
    desenha a casca (fundo e borda) do container, sem sombra.
    """

    def __init__(
        self,
        title: str,
        message: str | None = None,
        image: DSImage | None = None,
        bordered: bool = False,
        parent=None,
    ) -> None:
        super().__init__(
            _style_for(bordered), shadow=False, bordered=bordered, parent=parent
        )
        self._image = image
        self._icon_label = DSImageLabel(image or DSImage.from_icon(DSIcon.MONITOR), DSIconSize.LG, COLORS.fg_subtle)
        self._icon_label.setVisible(image is not None)

        self._title_label   = self._build_label(title, _TITLE_FONT.to_qfont(), "DSEmptyStateTitle", COLORS.fg_muted)
        self._message_label = self._build_label(message or "", TYPOGRAPHY.caption.to_qfont(), "DSEmptyStateMessage", COLORS.fg_subtle)
        self._message_label.setVisible(message is not None)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(_PADDING_H, _PADDING_V, _PADDING_H, _PADDING_V)
        layout.setSpacing(0)
        layout.addWidget(self._icon_label, 0, _CENTER)
        layout.addSpacing(_ICON_GAP)
        layout.addWidget(self._title_label)
        layout.addSpacing(_MESSAGE_GAP)
        layout.addWidget(self._message_label)

        self._sync_icon_gap()

    # ── API pública ──────────────────────────────────────────────────────────

    @property
    def image(self) -> DSImage | None:
        return self._image

    def set_title(self, title: str) -> None:
        self._title_label.setText(title)

    def set_message(self, message: str | None) -> None:
        """`None` oculta a linha da mensagem."""
        self._message_label.setText(message or "")
        self._message_label.setVisible(message is not None)

    def set_image(self, image: DSImage | None) -> None:
        """`None` remove a imagem."""
        self._image = image
        if image is not None:
            self._icon_label.set_image(image)
        self._icon_label.setVisible(image is not None)
        self._sync_icon_gap()

    def set_bordered(self, bordered: bool) -> None:
        self._style = _style_for(bordered)
        super().set_bordered(bordered)

    # ── Interno ──────────────────────────────────────────────────────────────

    def _build_label(self, text: str, font: QFont, name: str, color) -> QLabel:
        label = QLabel(text)
        label.setObjectName(name)
        label.setFont(font)
        label.setWordWrap(True)
        label.setAlignment(Qt.AlignmentFlag.AlignHCenter | Qt.AlignmentFlag.AlignTop)
        # Escopo por objectName: o seletor de tipo cascatearia para os filhos.
        label.setStyleSheet(f"#{name} {{ color: {color.name()}; }}")
        return label

    def _sync_icon_gap(self) -> None:
        # O espaço fixo entre ícone e título só existe com ícone visível.
        layout = self.layout()
        item = layout.itemAt(1)
        item.spacerItem().changeSize(0, _ICON_GAP if self._image is not None else 0)
        layout.invalidate()


def _style_for(bordered: bool) -> DSContainerStyle:
    return DSContainerStyle.PLAIN if bordered else DSContainerStyle.TRANSPARENT
