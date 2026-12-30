"""Aviso inline com texto, ícone e links."""

import re
from collections.abc import Sequence
from html import escape
from typing import override

from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QColor
from PyQt6.QtWidgets import QFrame, QHBoxLayout, QLabel, QVBoxLayout, QWidget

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

from .._widget_slot import _DSWidgetSlot
from ..images._image_label import DSImageLabel
from ..images.image import DSImage
from ..images.imageable import DSImageable
from ..palette import DSPaletteable
from .types import DSNoticeLink

_PADDING_V = LAYOUT.space8
_PADDING_H = LAYOUT.space14
_GAP = LAYOUT.space8
_BORDER_ALPHA = 0.2
_LINKS_GAP = LAYOUT.space4
# Quatro espaços (perto de 16 px); só o último quebra a linha.
_LINK_SEPARATOR = "&nbsp;&nbsp;&nbsp; "
# Os dois lados de cada pontuação, onde o Qt quebraria o nome de um link.
_PUNCTUATION_EDGES = re.compile(r"(?<=[^\w\s])(?=.)|(?<=.)(?=[^\w\s])")
_WORD_JOINER = "\u2060"


class _DSNoticeLayout(QHBoxLayout):
    """Linha do aviso, que só disputa espaço na horizontal."""

    @override
    def expandingDirections(self) -> Qt.Orientation:
        # As molas internas fariam o aviso dividir a altura da tela com uma tabela ao lado.
        return Qt.Orientation.Horizontal


class DSNotice(DSPaletteable, DSImageable, DSIdentifiable, QFrame):
    """Aviso inline com texto, ícone opcional e links.

    `accent` e `status` (nessa precedência) escolhem a variante colorida; sem nenhum dos
    dois o aviso é neutro. Sem `palette`, as cores da variante vêm de `DSPalette.from_accent`
    ou `status.palette`. A imagem não tem padrão por status: quem consome escolhe.
    Tudo pode ser alterado depois de criado.

    `trailing` é um widget livre (um botão, uma linha de botões) na ponta direita da linha,
    centralizado na vertical, depois do texto. O aviso assume a posse dele: ao trocar ou
    remover, o anterior é destruído, então não o reutilize.

    `links` são atalhos sob o texto, para ir ao que o aviso cita; o clique emite `link_clicked` com
    a `key` do link. A lista quebra linha entre um link e outro, nunca no meio do nome;
    por isso, um nome longo alarga o aviso.

    O ícone fica no meio da altura do aviso; com `icon_on_first_line`, acompanha a primeira linha
    do texto, o que ajuda quando o aviso tem várias.

    Quando usar:
        - Para uma mensagem que pertence à tela e pode ficar visível enquanto a pessoa trabalha.
        - Com um botão em `trailing`, quando dá para resolver ali mesmo.
        - Com `links`, quando o aviso cita vários lugares, como os campos a corrigir.

    Quando evitar:
        - Para algo que impede de continuar: use `DSDialog`.
        - Para o erro de um campo: use `set_status` no próprio campo.

    Acessibilidade:
        - O texto precisa dizer o problema sozinho: a cor e o ícone só reforçam.
        - O primeiro Tab entra na lista de links; os seguintes passam um a um, e Enter abre.

    Args:
        links: Links sob o texto; chaves repetidas levantam `ValueError`.
        icon_on_first_line: Alinha o ícone à primeira linha do texto.

    ```python
    notice = DSNotice(
        "Não foi possível salvar.",
        image=DSImage.from_icon(DSIcon.WARNING),
        status=DSStatusType.ERROR,
    )
    ```
    """

    link_clicked = pyqtSignal(object)

    _IDENTIFIER_PARTS = (
        DSIdentifierPart.ICON,
        DSIdentifierPart.TEXT,
        DSIdentifierPart.TRAILING,
        DSIdentifierPart.LINKS,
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
        links: Sequence[DSNoticeLink] = (),
        icon_on_first_line: bool = False,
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

        self._links: tuple[DSNoticeLink, ...] = ()
        self._links_label = QLabel()
        self._links_label.setFont(self._text_label.font())
        self._links_label.setWordWrap(True)
        self._links_label.setTextFormat(Qt.TextFormat.RichText)
        self._links_label.setTextInteractionFlags(
            Qt.TextInteractionFlag.LinksAccessibleByMouse
            | Qt.TextInteractionFlag.LinksAccessibleByKeyboard
        )
        self._links_label.linkActivated.connect(self._on_link_activated)
        self._links_label.setVisible(False)
        ds_set_style_role(self._links_label, DSStyleRole.NOTICE_TEXT)
        self._icon_on_first_line = icon_on_first_line

        self._layout = _DSNoticeLayout(self)
        self._layout.setContentsMargins(_PADDING_H, _PADDING_V, _PADDING_H, _PADDING_V)
        self._layout.setSpacing(_GAP)
        # Ícone e texto formam um bloco entre molas, para o ícone acompanhar a primeira linha mesmo
        # quando o `trailing` é mais alto; o stretch decide se a sobra vai para elas ou para o
        # miolo. Alinhar o layout em vez disso mediria o texto quebrado na largura errada.
        self._block = QVBoxLayout()
        self._layout.addLayout(self._block, 1)
        self._content = QHBoxLayout()
        self._content.setSpacing(_GAP)
        self._block.addStretch()
        self._block.addLayout(self._content)
        self._block.addStretch()
        self._column = QVBoxLayout()
        self._column.setSpacing(_LINKS_GAP)
        self._content.addLayout(self._column, 1)
        self._column.addStretch()
        self._column.addWidget(self._text_label)
        self._column.addWidget(self._links_label)
        self._column.addStretch()

        self._trailing_slot = _DSWidgetSlot()
        ds_set_style_role(self._trailing_slot, DSStyleRole.NOTICE_TRAILING)
        self._layout.addWidget(self._trailing_slot, 0, Qt.AlignmentFlag.AlignVCenter)
        self.set_trailing(trailing)

        self._apply_image()
        self._apply_palette()
        self.set_links(links)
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
        return self._trailing_slot.widget

    @property
    def links(self) -> tuple[DSNoticeLink, ...]:
        """Links sob o texto, na ordem exibida."""
        return self._links

    @property
    def icon_on_first_line(self) -> bool:
        """Se o ícone acompanha a primeira linha do texto em vez do meio do aviso."""
        return self._icon_on_first_line

    def set_links(self, links: Sequence[DSNoticeLink]) -> None:
        """Substitui os links; vazio os remove e chaves repetidas levantam `ValueError`."""
        if len({link.key for link in links}) != len(links):
            raise ValueError("Duplicate link keys")
        self._links = tuple(links)
        self._render_links()
        if not self._links:
            # Escondido com o foco, o rótulo continuaria com ele, sem nada visível em destaque.
            self._links_label.clearFocus()
        self._links_label.setVisible(bool(self._links))
        # Com links, a altura que sobra vai para fora do par, e não para o meio dele.
        self._column.setStretch(1, 0 if self._links else 1)
        self._refresh_layout()

    def set_icon_on_first_line(self, on_first_line: bool) -> None:
        """Alinha o ícone à primeira linha do texto (`True`) ou ao meio do aviso (`False`)."""
        self._icon_on_first_line = on_first_line
        self._apply_image()

    def set_text(self, text: str) -> None:
        """Atualiza o texto."""
        self._text_label.setText(text)
        self._refresh_layout()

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
        self._trailing_slot.set_widget(widget)

    @override
    def set_palette(self, palette: DSPalette | None) -> None:
        self._custom_palette = palette is not None
        super().set_palette(palette or self._derived_palette())

    # ── Interno ──────────────────────────────────────────────────────────────

    def _apply_identifier(self, identifier: str | None) -> None:
        super()._apply_identifier(identifier)
        ds_apply_part_name(self._text_label, identifier, DSIdentifierPart.TEXT)
        ds_apply_part_name(self._trailing_slot, identifier, DSIdentifierPart.TRAILING)
        ds_apply_part_name(self._links_label, identifier, DSIdentifierPart.LINKS)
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
            self._align_icon()
            return
        if self._icon_label is None:
            self._icon_label = DSImageLabel(
                self.image, DSIconSize.MD, self._text_color()
            )
            self._content.insertWidget(0, self._icon_label)
            self._name_icon()
        else:
            self._icon_label.set_image(self.image)
        self._align_icon()

    def _align_icon(self) -> None:
        on_first_line = self._icon_on_first_line and self._icon_label is not None
        margin = 0
        if on_first_line:
            # Ícone e linha dividem o mesmo centro: o menor dos dois ganha a folga.
            line = self._text_label.fontMetrics().height()
            height = max(line, self._icon_label.width())
            self._icon_label.setFixedHeight(height)
            margin = (height - line) // 2
        self._column.setContentsMargins(0, margin, 0, margin)
        self._block.setStretch(0, int(on_first_line))
        self._block.setStretch(1, int(not on_first_line))
        self._block.setStretch(2, int(on_first_line))
        if self._icon_label is not None:
            self._content.setAlignment(
                self._icon_label,
                Qt.AlignmentFlag.AlignTop if on_first_line else Qt.AlignmentFlag(0),
            )
        self._refresh_layout()

    def _refresh_layout(self) -> None:
        # Os layouts internos guardam o tamanho antigo até o próximo ciclo de eventos, e quem mede
        # o aviso logo depois de alterá-lo receberia a altura errada.
        self._layout.activate()

    def _render_links(self) -> None:
        color = self._text_color().name()
        anchors = []
        for index, link in enumerate(self._links):
            name = _PUNCTUATION_EDGES.sub(_WORD_JOINER, link.text)
            name = escape(name).replace(" ", "&nbsp;")
            anchors.append(f'<a href="{index}" style="color: {color};">{name}</a>')
        # Com um link logo no começo do texto, o Qt prende o Shift+Tab no primeiro link.
        prefix = _WORD_JOINER if anchors else ""
        self._links_label.setText(prefix + _LINK_SEPARATOR.join(anchors))

    def _on_link_activated(self, href: str) -> None:
        self.link_clicked.emit(self._links[int(href)].key)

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
        self._render_links()
