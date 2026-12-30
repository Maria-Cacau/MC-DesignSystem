"""Base dos campos de entrada: rótulo, moldura, estado de status e mensagem."""

from typing import override

from PyQt6.QtCore import QEvent, QRectF, QSize, Qt
from PyQt6.QtGui import QPainter, QPaintEvent, QPen, QResizeEvent
from PyQt6.QtWidgets import (
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QSizePolicy,
    QVBoxLayout,
    QWidget,
)

from mc_designsystem.helpers import (
    DSIdentifiable,
    DSIdentifierPart,
    DSStyleRole,
    ds_apply_part_name,
    ds_set_style_role,
    ds_style_selector,
)
from mc_designsystem.tokens import (
    LAYOUT,
    TYPOGRAPHY,
    DSLabelStyle,
    DSPalette,
    DSStatusType,
    qss_color,
    with_alpha,
)

from ..images.image import DSImage
from ..label import DSLabel
from ..palette import DSPaletteable

_FIELD_HEIGHT = 30
_FIELD_MIN_W = 138
_BORDER = 1
_PADDING_H = 9
_RING = 2
_STATUS_RING_ALPHA = 0.15
_RADIUS = LAYOUT.radius4
_SPACING = 1


class _DSInputFrame(QWidget):
    def __init__(
        self,
        editor: QWidget,
        palette: DSPalette,
        extra_qss: str = "",
        placeholder: bool = False,
        parent=None,
    ) -> None:
        super().__init__(parent)
        self._palette = palette
        self._placeholder = placeholder
        self._status: DSStatusType | None = None
        self._focused = False
        self._read_only = False

        self.edit = editor
        self.edit.setParent(self)
        self.edit.installEventFilter(self)
        for line_edit in self.edit.findChildren(QLineEdit):
            line_edit.installEventFilter(self)

        margin = _RING + _BORDER + _PADDING_H
        layout = QHBoxLayout(self)
        layout.setContentsMargins(margin, _RING + _BORDER, margin, _RING + _BORDER)
        layout.addWidget(self.edit)

        self.set_field_height(_FIELD_HEIGHT)
        self.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        self.apply_palette(palette, extra_qss)

    def set_field_height(self, height: int) -> None:
        self.setFixedHeight(height + 2 * _RING)

    def apply_palette(self, palette: DSPalette, extra_qss: str = "") -> None:
        self._palette = palette
        editor = ds_style_selector(DSStyleRole.INPUT_EDITOR)
        placeholder = (
            f"{editor} {{ placeholder-text-color: {qss_color(palette.text_subtle)}; }}"
            if self._placeholder
            else ""
        )
        self.edit.setStyleSheet(
            f"{editor} {{ background: transparent; border: none; padding: 0; "
            f"color: {qss_color(palette.text)}; }}"
            f"{placeholder}"
            f"{editor}:disabled {{ color: {qss_color(palette.text_disabled)}; }}"
            f"{extra_qss}"
        )
        self.update()

    def set_status(self, status: DSStatusType | None) -> None:
        self._status = status
        self.update()

    def set_read_only(self, read_only: bool) -> None:
        self._read_only = read_only
        self.update()

    def sync_focus(self) -> None:
        self._focused = self.edit.hasFocus()
        self.update()

    def eventFilter(self, watched, event) -> bool:
        if event.type() in (QEvent.Type.FocusIn, QEvent.Type.FocusOut):
            self._focused = event.type() == QEvent.Type.FocusIn
            self.update()
        return super().eventFilter(watched, event)

    def changeEvent(self, event) -> None:
        if event.type() == QEvent.Type.EnabledChange:
            self.update()
        super().changeEvent(event)

    def paintEvent(self, event: QPaintEvent) -> None:  # noqa: ARG002  # assinatura do Qt
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        enabled = self.isEnabled()
        editable = enabled and not self._read_only
        focused = self._focused and editable

        if self._status is not None:
            border = self._status.color
            ring = with_alpha(self._status.color, _STATUS_RING_ALPHA)
        elif focused:
            border, ring = self._palette.border_focus, self._palette.focus_ring
        else:
            border, ring = self._palette.border, self._palette.focus_ring

        field = QRectF(self.rect()).adjusted(_RING, _RING, -_RING, -_RING)

        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(
            self._palette.surface if editable else self._palette.surface_subtle
        )
        painter.drawRoundedRect(field, _RADIUS, _RADIUS)

        if focused:
            half = _RING / 2
            painter.setBrush(Qt.BrushStyle.NoBrush)
            painter.setPen(QPen(ring, _RING))
            painter.drawRoundedRect(
                field.adjusted(-half, -half, half, half), _RADIUS + half, _RADIUS + half
            )

        half = _BORDER / 2
        painter.setPen(QPen(border, _BORDER))
        painter.setBrush(Qt.BrushStyle.NoBrush)
        painter.drawRoundedRect(
            field.adjusted(half, half, -half, -half), _RADIUS - half, _RADIUS - half
        )


class DSInputBase(DSPaletteable, DSIdentifiable, QWidget):
    """Base dos campos de entrada: monta rótulo, moldura com foco e status, e mensagem.

    As subclasses fornecem o editor em `_create_editor`.

    Abaixo do campo cabe um texto de ajuda (`set_help_text`); a mensagem de `set_status` toma o
    lugar dele enquanto há status.

    Args:
        label: Texto acima do campo; `None` esconde o rótulo e o asterisco.
        required: Mostra o asterisco de obrigatório ao lado do rótulo.
    """

    _IDENTIFIER_PARTS = (
        DSIdentifierPart.FIELD,
        DSIdentifierPart.LABEL,
        DSIdentifierPart.ERROR,
    )

    def __init__(
        self,
        label: str | None = None,
        required: bool = False,
        palette: DSPalette | None = None,
        parent=None,
        *,
        identifier: str | None = None,
    ) -> None:
        super().__init__(parent)
        self._setup_palette(palette)
        self._required = required
        self._status: DSStatusType | None = None
        self._status_message: str | None = None
        self._status_image: DSImage | None = None
        self._help_text: str | None = None

        self._label = QLabel()
        self._label.setFont(TYPOGRAPHY.label.to_qfont())
        self._mark = QLabel("*")
        self._mark.setFont(TYPOGRAPHY.label.to_qfont())
        self._label_row = QWidget()
        row = QHBoxLayout(self._label_row)
        row.setContentsMargins(_RING, 0, _RING, 0)
        row.setSpacing(1)
        row.addWidget(self._label)
        row.addWidget(self._mark)
        row.addStretch(1)

        self._editor = self._create_editor()
        ds_set_style_role(self._editor, DSStyleRole.INPUT_EDITOR)
        self.setFocusProxy(self._editor)
        self._frame = _DSInputFrame(
            self._editor,
            self.palette,
            self._editor_qss(self.palette),
            self._supports_placeholder(),
        )

        self._message = DSLabel(
            "", DSLabelStyle.caption_muted, number_of_lines=0, palette=self.palette
        )
        self._message.setContentsMargins(_RING, 0, _RING, 0)
        self._message.hide()

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(_SPACING)
        layout.addWidget(self._label_row)
        layout.addWidget(self._frame)
        layout.addWidget(self._message)

        self.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        self.setMinimumWidth(_FIELD_MIN_W + 2 * _RING)

        self.set_label(label)
        self._apply_label_colors()
        self._init_identifier(identifier)

    # ── Ganchos ──────────────────────────────────────────────────────────────

    def _create_editor(self) -> QWidget:
        raise NotImplementedError

    def _supports_placeholder(self) -> bool:
        return False

    def _editor_qss(self, palette: DSPalette) -> str:  # noqa: ARG002  # hook que as subclasses sobrescrevem
        return ""

    @override
    def sizeHint(self) -> QSize:
        # Altura fixa medida na largura atual: a mensagem que quebra linha empurra o campo.
        hint = super().sizeHint()
        if self.width() > 0 and not self._message.isHidden():
            hint.setHeight(self.layout().heightForWidth(self.width()))
        return hint

    @override
    def resizeEvent(self, event: QResizeEvent) -> None:
        super().resizeEvent(event)
        if event.size().width() != event.oldSize().width():
            self.updateGeometry()

    # ── API pública ──────────────────────────────────────────────────────────

    def _apply_identifier(self, identifier: str | None) -> None:
        super()._apply_identifier(identifier)
        ds_apply_part_name(self._editor, identifier, DSIdentifierPart.FIELD)
        ds_apply_part_name(self._label, identifier, DSIdentifierPart.LABEL)
        ds_apply_part_name(self._message, identifier, DSIdentifierPart.ERROR)

    def _apply_palette(self) -> None:
        self._frame.apply_palette(self.palette, self._editor_qss(self.palette))
        self._apply_label_colors()
        self._update_message()

    def set_label(self, label: str | None) -> None:
        """Define o rótulo; `None` ou vazio o oculta."""
        self._label.setText(label or "")
        self._label_row.setVisible(bool(label))
        self._mark.setVisible(self._required)

    def set_required(self, required: bool) -> None:
        """Mostra ou oculta o asterisco de campo obrigatório."""
        self._required = required
        self._mark.setVisible(required)

    def set_status(
        self,
        status: DSStatusType | None,
        message: str | None = None,
        image: DSImage | None = None,
    ) -> None:
        """Aplica o status à moldura; a `message` só aparece quando há status.

        A `image` acompanha a mensagem, na cor do status.
        """
        self._status = status
        self._status_message = message
        self._status_image = image
        self._frame.set_status(status)
        self._update_message()

    @property
    def help_text(self) -> str | None:
        """Texto de ajuda abaixo do campo; `None` quando não há."""
        return self._help_text

    def set_help_text(self, text: str | None) -> None:
        """Define o texto de ajuda; `None` ou vazio o remove."""
        self._help_text = text or None
        self._update_message()

    @property
    def field_top(self) -> int:
        """Distância do topo do widget até a moldura, usada para alinhar botões ao campo."""
        top = _RING
        if not self._label_row.isHidden():
            top += self._label_row.sizeHint().height() + _SPACING
        return top

    def set_enabled(self, enabled: bool) -> None:
        """Habilita ou desabilita o campo."""
        self.setEnabled(enabled)

    # ── Internos ─────────────────────────────────────────────────────────────

    def _apply_label_colors(self) -> None:
        for label, color in (
            (self._label, self.palette.text_muted),
            (self._mark, DSStatusType.ERROR.color),
        ):
            label.setStyleSheet(f"color: {qss_color(color)};")

    def _update_message(self) -> None:
        if self._status is not None and self._status_message:
            text, color, image = (
                self._status_message,
                self._status.color,
                self._status_image,
            )
        else:
            text, color, image = self._help_text, self.palette.text_muted, None
        self._message.color = color
        self._message.set_palette(self.palette)
        self._message.set_image(image)
        self._message.setText(text or "")
        self._message.setVisible(bool(text))
        self.updateGeometry()
