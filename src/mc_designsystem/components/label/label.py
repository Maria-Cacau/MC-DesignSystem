"""Rótulo de texto com tipografia do design system."""

from math import ceil
from typing import override

from PyQt6.QtCore import QMargins, QPointF, QRectF, QSize, Qt
from PyQt6.QtGui import QColor, QFontMetricsF, QPainter, QPaintEvent, QResizeEvent
from PyQt6.QtWidgets import QLabel

from mc_designsystem.helpers import DSIdentifiable
from mc_designsystem.tokens import (
    LAYOUT,
    DSIconSize,
    DSLabelStyle,
    DSPalette,
    qss_color,
)

from ..icons._icon_paint import paint_icon
from ..images.image import DSImage
from ..images.imageable import DSImageable
from ..palette import DSPaletteable

_DEFAULT_ALIGNMENT = Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter


class DSLabel(DSImageable, DSPaletteable, DSIdentifiable, QLabel):
    """Rótulo de texto com tipografia e cor definidas por um `DSLabelStyle`.

    A cor sai do papel do estilo na paleta; atribuir `color` a sobrescreve (chame `set_palette` ou
    recrie o rótulo para reaplicar). Com `number_of_lines=1` o texto é cortado com "…" ao faltar
    espaço; com outro valor o texto quebra linha, hoje sem limite de linhas. Estilos em maiúsculas
    convertem o texto na exibição.

    Uma `image` opcional aparece antes do texto, na cor dele (a cor da própria imagem prevalece) e
    alinhada à primeira linha. Com alinhamento à direita ou ao centro, ela fica antes do bloco de
    texto.

    Quando usar:
        - Para qualquer texto da tela, com um estilo pronto.

    Quando evitar:
        - Para o rótulo de um campo: use o `label` do próprio campo.
        - Para texto com fundo de status: use `DSBadge` ou `DSNotice`.

    Acessibilidade:
        - Cortado com "…", o leitor de tela fala só o que aparece: dê `setAccessibleName` com o texto
          inteiro.

    Args:
        number_of_lines: `1` corta o texto com "…"; outro valor quebra a linha, sem limite.
        image: Imagem antes do texto; um ícone sem tamanho usa `DSIconSize.SM`.

    ```python
    title = DSLabel("Pedidos", DSLabelStyle.body_strong)
    ```
    """

    # O espaço da imagem entra na margem esquerda, para o próprio `QLabel` contá-lo nos tamanhos e
    # na quebra de linha; quem usa continua lendo e definindo só as margens que pediu.
    _image_margin = QMargins()

    def __init__(
        self,
        text: str,
        style: DSLabelStyle = DSLabelStyle.body,
        number_of_lines: int = 1,
        palette: DSPalette | None = None,
        parent=None,
        *,
        identifier: str | None = None,
        image: DSImage | None = None,
    ) -> None:
        super().__init__(parent)
        self._setup_palette(palette)
        self._full_text = text
        self._style = style
        self._number_of_lines = number_of_lines
        self._init_imageable(None)
        self._sized_image: DSImage | None = None
        self.setWordWrap(number_of_lines != 1)

        self.color: QColor | None = None

        self.setFont(style.text_style.to_qfont())
        self.setAlignment(_DEFAULT_ALIGNMENT)
        self._apply_color()
        self._update_text()
        self._init_identifier(identifier)
        if image is not None:
            self.set_image(image)

    # ── API pública ──────────────────────────────────────────────────────────

    @override
    def setText(self, text: str) -> None:
        self._full_text = text
        self._update_text()
        if self.image is not None:
            self.updateGeometry()

    @override
    def setContentsMargins(self, *margins) -> None:
        super().setContentsMargins(QMargins(*margins) + self._image_margin)

    @override
    def contentsMargins(self) -> QMargins:
        return super().contentsMargins() - self._image_margin

    @property
    def alignment_flag(self) -> Qt.AlignmentFlag:
        """Alinhamento do texto."""
        return super().alignment()

    @alignment_flag.setter
    def alignment_flag(self, value: Qt.AlignmentFlag) -> None:
        self.setAlignment(value)

    # ── Interno ──────────────────────────────────────────────────────────────

    def _apply_palette(self) -> None:
        self._apply_color()

    def _apply_color(self) -> None:
        color = self.color or self.palette.color(self._style.text_style.role)
        self.setStyleSheet(f"color: {qss_color(color)};")

    def _apply_image(self) -> None:
        margins = self.contentsMargins()
        space = 0 if self.image is None else self._image_size() + LAYOUT.space4
        self._image_margin = QMargins(space, 0, 0, 0)
        # Reduzida uma vez só: `sized` devolve uma imagem nova, que recarregaria a cada pintura.
        self._sized_image = (
            self.image.sized(self._image_size(), self._image_size())
            if self.image is not None and not self.image.is_icon
            else None
        )
        self.setContentsMargins(margins)
        self._update_text()
        self.update()

    def _image_size(self) -> int:
        return int(self.image.icon_size or DSIconSize.SM)

    def _image_height(self) -> int:
        if self.image is None:
            return 0
        margins = self.contentsMargins()
        return self._image_size() + margins.top() + margins.bottom()

    def _display_text(self) -> str:
        uppercase = self._style.text_style.uppercase
        return self._full_text.upper() if uppercase else self._full_text

    def _update_text(self) -> None:
        text = self._display_text()
        if self._number_of_lines != 1:
            # TODO: analisar texto com número de linhas configurado — hoje quebra
            # sem limite de linhas e sem "…" na última.
            super().setText(text)
            return
        metrics = self.fontMetrics()
        width = self.width() if self.image is None else self.contentsRect().width()
        elided = metrics.elidedText(text, Qt.TextElideMode.ElideRight, width)
        super().setText(elided)

    @override
    def resizeEvent(self, event: QResizeEvent) -> None:
        super().resizeEvent(event)
        self._update_text()

    @override
    def paintEvent(self, event: QPaintEvent) -> None:
        super().paintEvent(event)
        if self.image is None:
            return
        flags = self.alignment().value
        if self.wordWrap():
            flags |= Qt.TextFlag.TextWordWrap.value
        metrics = self.fontMetrics()
        text = metrics.boundingRect(self.contentsRect(), flags, self.text())
        size = self._image_size()
        rect = QRectF(
            text.left() - LAYOUT.space4 - size,
            text.top() + (metrics.height() - size) / 2,
            size,
            size,
        )
        painter = QPainter(self)
        self._paint_image(painter, rect)
        painter.end()

    def _paint_image(self, painter: QPainter, rect: QRectF) -> None:
        size = self._image_size()
        if self.image.is_icon:
            color = self.color or self.palette.color(self._style.text_style.role)
            image = self.image.resolved(size, color)
            rect.translate(0, image.icon_offset_y)
            paint_icon(painter, rect, image.icon_glyph, size, image.icon_color)
            return
        pixmap = self._sized_image.pixmap if self._sized_image else None
        if pixmap is not None:
            half = pixmap.deviceIndependentSize() / 2
            painter.drawPixmap(
                rect.center() - QPointF(half.width(), half.height()), pixmap
            )

    @override
    def sizeHint(self) -> QSize:
        hint = super().sizeHint()
        if self.image is None:
            return hint
        if self._number_of_lines == 1:
            # O texto do `QLabel` pode já estar cortado, e a medida dele manteria o corte.
            margins = super().contentsMargins()
            metrics = QFontMetricsF(self.font())
            text = ceil(metrics.horizontalAdvance(self._display_text()))
            hint.setWidth(margins.left() + text + margins.right())
        return hint.expandedTo(QSize(0, self._image_height()))

    @override
    def heightForWidth(self, width: int) -> int:
        height = super().heightForWidth(width)
        return height if self.image is None else max(height, self._image_height())

    @override
    def minimumSizeHint(self) -> QSize:
        # QLabel calcula o sizeHint a partir do texto completo — sem isso, o
        # layout nunca aperta o widget o suficiente pra disparar o elide.
        if self._number_of_lines != 1:
            hint = super().minimumSizeHint()
        else:
            margins = super().contentsMargins()
            width = 0 if self.image is None else margins.left() + margins.right()
            hint = QSize(width, self.fontMetrics().height())
        return hint.expandedTo(QSize(0, self._image_height()))
