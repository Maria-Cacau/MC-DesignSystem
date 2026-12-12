"""Aviso inline com texto e ícone."""

from typing import override

from PyQt6.QtCore import Qt
from PyQt6.QtGui import QColor
from PyQt6.QtWidgets import QFrame, QHBoxLayout, QLabel, QWidget

from mc_designsystem.helpers import (
    DSIdentifiable,
    DSIdentifierPart,
    DSStyleRole,
    ds_apply_part_name,
    ds_part_name,
    ds_set_style_role,
    ds_style_selector,
)
from mc_designsystem.tokens import (
    LAYOUT,
    TYPOGRAPHY,
    DSIconSize,
    DSPalette,
    DSStatusType,
    qss_color,
    with_alpha,
)

from ..images._image_label import DSImageLabel
from ..images.image import DSImage
from ..images.imageable import DSImageable
from ..palette import DSPaletteable

_PADDING_V = LAYOUT.space8
_PADDING_H = LAYOUT.space14
_GAP = LAYOUT.space8
_BORDER_ALPHA = 0.2


class DSNotice(DSPaletteable, DSImageable, DSIdentifiable, QFrame):
    """Aviso inline com texto e ícone opcional.

    `accent` e `status` (nessa precedência) escolhem a variante colorida; sem nenhum dos
    dois o aviso é neutro. Sem `palette`, as cores da variante vêm de `DSPalette.from_accent`
    ou `status.palette`. A imagem não tem padrão por status: quem consome escolhe.
    Tudo pode ser alterado depois de criado.

    `trailing` é um widget livre (um botão, uma linha de botões) na ponta direita da linha,
    centralizado na vertical, depois do texto. O aviso assume a posse dele: ao trocar ou
    remover, o anterior é destruído, então não o reutilize.

    ```python
    notice = DSNotice(
        "Não foi possível salvar.",
        image=DSImage.from_icon(DSIcon.WARNING),
        status=DSStatusType.ERROR,
    )
    ```
    """

    _IDENTIFIER_PARTS = (
        DSIdentifierPart.ICON,
        DSIdentifierPart.TEXT,
        DSIdentifierPart.TRAILING,
    )

    def __init__(
        self,
        text: str,
        image: DSImage | None = None,
        status: DSStatusType | None = None,
        accent: QColor | None = None,
        palette: DSPalette | None = None,
        parent=None,
        *,
        trailing: QWidget | None = None,
        identifier: str | None = None,
    ) -> None:
        super().__init__(parent)
        self._init_imageable(image)
        ds_set_style_role(self, DSStyleRole.NOTICE)
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        self._status = status
        self._accent = accent
        self._custom_palette = palette is not None
        self._setup_palette(palette or self._derived_palette())

        self._icon_label: DSImageLabel | None = None
        self._text_label = QLabel(text)
        self._text_label.setFont(TYPOGRAPHY.caption_medium.to_qfont())
        self._text_label.setWordWrap(True)
        ds_set_style_role(self._text_label, DSStyleRole.NOTICE_TEXT)

        self._layout = QHBoxLayout(self)
        self._layout.setContentsMargins(_PADDING_H, _PADDING_V, _PADDING_H, _PADDING_V)
        self._layout.setSpacing(_GAP)
        self._layout.addWidget(self._text_label, 1)

        self._trailing_slot = QWidget()
        ds_set_style_role(self._trailing_slot, DSStyleRole.NOTICE_TRAILING)
        self._trailing_layout = QHBoxLayout(self._trailing_slot)
        self._trailing_layout.setContentsMargins(0, 0, 0, 0)
        self._trailing_slot.setVisible(False)
        self._layout.addWidget(self._trailing_slot, 0, Qt.AlignmentFlag.AlignVCenter)
        self._trailing: QWidget | None = None
        self.set_trailing(trailing)

        self._apply_image()
        self._apply_palette()
        self._init_identifier(identifier)

    # ── API pública ──────────────────────────────────────────────────────────

    @property
    def text(self) -> str:
        """Texto do aviso."""
        return self._text_label.text()

    @property
    def status(self) -> DSStatusType | None:
        """Status que define a variante colorida, quando houver."""
        return self._status

    @property
    def accent(self) -> QColor | None:
        """Cor de acento que define a variante colorida, quando houver."""
        return self._accent

    @property
    def trailing(self) -> QWidget | None:
        """Widget na ponta direita da linha, ou `None`."""
        return self._trailing

    def set_text(self, text: str) -> None:
        """Atualiza o texto."""
        self._text_label.setText(text)

    def set_status(self, status: DSStatusType | None) -> None:
        """Define o status e recalcula a paleta, se ela não foi informada; `None` remove o status."""
        self._status = status
        self._refresh_palette()

    def set_accent(self, accent: QColor | None) -> None:
        """Define o acento e recalcula a paleta, se ela não foi informada; `None` remove o acento."""
        self._accent = accent
        self._refresh_palette()

    def set_trailing(self, widget: QWidget | None) -> None:
        """Troca o widget da ponta direita; `None` remove. O aviso assume a posse e destrói o anterior."""
        if widget is self._trailing:
            return
        if self._trailing is not None:
            self._trailing_layout.removeWidget(self._trailing)
            self._trailing.setParent(None)
            self._trailing.deleteLater()
        self._trailing = widget
        if widget is not None:
            self._trailing_layout.addWidget(widget)
        self._trailing_slot.setVisible(widget is not None)

    @override
    def set_palette(self, palette: DSPalette | None) -> None:
        self._custom_palette = palette is not None
        super().set_palette(palette or self._derived_palette())

    # ── Interno ──────────────────────────────────────────────────────────────

    def _apply_identifier(self, identifier: str | None) -> None:
        super()._apply_identifier(identifier)
        ds_apply_part_name(self._text_label, identifier, DSIdentifierPart.TEXT)
        ds_apply_part_name(self._trailing_slot, identifier, DSIdentifierPart.TRAILING)
        self._name_icon()

    def _name_icon(self) -> None:
        if self._icon_label is not None:
            self._icon_label.set_identifier(
                ds_part_name(self._identifier, DSIdentifierPart.ICON)
            )

    def _apply_image(self) -> None:
        if self.image is None:
            if self._icon_label is not None:
                self._icon_label.set_identifier(None)
                self._icon_label.deleteLater()
                self._icon_label = None
            return
        if self._icon_label is None:
            self._icon_label = DSImageLabel(
                self.image, DSIconSize.MD, self._text_color()
            )
            self._layout.insertWidget(0, self._icon_label)
            self._name_icon()
        else:
            self._icon_label.set_image(self.image)

    def _tinted(self) -> bool:
        return self._accent is not None or self._status is not None

    def _derived_palette(self) -> DSPalette:
        if self._status is not None:
            return self._status.palette
        if self._accent is not None:
            return DSPalette.from_accent(self._accent)
        return DSPalette()

    def _refresh_palette(self) -> None:
        if not self._custom_palette:
            self._palette = self._derived_palette()
        self._apply_palette()

    def _text_color(self) -> QColor:
        return self.palette.on_tint if self._tinted() else self.palette.text

    def _apply_palette(self) -> None:
        text = self._text_color()
        if self._tinted():
            background = self.palette.tint
            border = with_alpha(self.palette.on_tint, _BORDER_ALPHA)
        else:
            background = QColor(0, 0, 0, 0)
            border = self.palette.border_subtle

        self.setStyleSheet(
            f"{ds_style_selector(DSStyleRole.NOTICE)} {{"
            f"  background-color: {qss_color(background)};"
            f"  border: 1px solid {qss_color(border)};"
            f"  border-radius: {LAYOUT.radius8}px;"
            "}"
            f"{ds_style_selector(DSStyleRole.NOTICE_TEXT)} {{ color: {qss_color(text)}; background: transparent; border: none; }}"
            f"{ds_style_selector(DSStyleRole.ICON_LABEL)}, {ds_style_selector(DSStyleRole.NOTICE_TRAILING)} {{ background: transparent; border: none; }}"
        )
        if self._icon_label is not None:
            self._icon_label.set_color(text)
