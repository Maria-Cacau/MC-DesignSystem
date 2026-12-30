"""Base dos botões do design system: estado visual e desenho do conteúdo."""

from functools import cache
from math import floor

from PyQt6.QtCore import QPointF, QRectF, QSizeF, Qt
from PyQt6.QtGui import QColor, QFont, QFontMetrics, QImage, QPainter

from mc_designsystem.helpers import DSHoverable, DSIdentifiable
from mc_designsystem.tokens import DSIcon, DSIconSize, DSPalette, DSTypographyToken

from ..icons._icon_paint import glyph, paint_icon
from ..images.image import DSImage
from ..palette import DSPaletteable
from .states import DSButtonVisualState

_INK_ALPHA = 96


def _ink_center(icon: DSIcon, size: int) -> float:
    return _measure_ink_center(icon, size, glyph(icon))


@cache
def _measure_ink_center(icon: DSIcon, size: int, character: str) -> float:  # noqa: ARG001  # o glifo faz parte da chave do cache
    image = QImage(size, size, QImage.Format.Format_Alpha8)
    image.fill(0)
    painter = QPainter(image)
    paint_icon(painter, QRectF(0, 0, size, size), icon, size, QColor("black"))
    painter.end()
    rows = [
        y
        for y in range(size)
        if any(image.pixelColor(x, y).alpha() >= _INK_ALPHA for x in range(size))
    ]
    return (rows[0] + rows[-1] + 1) / 2 if rows else size / 2


class DSButtonBase(DSPaletteable, DSIdentifiable, DSHoverable):
    """Mixin dos botões do DS: resolve o estado visual e desenha texto e ícone centralizados.

    É um mixin para valer sobre qualquer botão nativo: `DSButton` o combina com `QPushButton`, que
    mantém o botão padrão dos diálogos, e os demais botões com `QAbstractButton`. O host chama
    `_init_button_base` no construtor, antes de `_init_identifier`, e o lista antes da classe Qt
    nas bases. Cada botão pinta o próprio fundo e chama `_paint_content` para o conteúdo;
    `_content_color` é o gancho em que a subclasse escolhe a cor do texto e do ícone para cada
    `DSButtonVisualState`, e `_text_font`, o da fonte com que o texto é desenhado.
    """

    _ICON_TEXT_GAP = 6

    def _init_button_base(
        self, font: DSTypographyToken, palette: DSPalette | None
    ) -> None:
        self._content_font = font.to_qfont()
        self._setup_palette(palette)

    def visual_state(self) -> DSButtonVisualState:
        """Estado visual atual: desabilitado, marcado, pressionado, com mouse em cima, com foco ou normal."""
        if not self.isEnabled():
            return DSButtonVisualState.DISABLED
        if self._is_visually_checked():
            return DSButtonVisualState.CHECKED
        if self.is_pressed:
            return DSButtonVisualState.PRESSED
        if self.is_hovered:
            return DSButtonVisualState.HOVER
        if self.hasFocus():
            return DSButtonVisualState.FOCUS
        return DSButtonVisualState.NORMAL

    def _is_visually_checked(self) -> bool:
        """Se o botão aparece marcado; o host pode definir "marcado" diferente de `isChecked()`.

        O controle segmentado, por exemplo, usa o preenchimento animado em vez do estado do Qt.
        """
        return self.isChecked()

    def _content_color(self, state: DSButtonVisualState) -> QColor:
        raise NotImplementedError

    def _text_font(self) -> QFont:
        return self._content_font

    def _paint_content(
        self, painter: QPainter, rect: QRectF, image: DSImage | None = None
    ) -> None:
        color = self._content_color(self.visual_state())
        painter.save()
        painter.setRenderHint(QPainter.RenderHint.TextAntialiasing)
        painter.setFont(self._text_font())
        painter.setPen(color)
        metrics = QFontMetrics(self._content_font)
        if image is None:
            text = self._fitted_text(metrics, floor(rect.width()))
            painter.drawText(rect, Qt.AlignmentFlag.AlignCenter, text)
            painter.restore()
            return
        available = floor(rect.width()) - DSIconSize.SM - self._ICON_TEXT_GAP
        text = self._fitted_text(metrics, max(available, 0))
        advance = metrics.horizontalAdvance(text)
        total = DSIconSize.SM + (self._ICON_TEXT_GAP + advance if text else 0)
        left = int(rect.left() + (rect.width() - total) / 2)
        self._paint_image(painter, rect, image, left)
        if text:
            painter.drawText(
                QRectF(
                    left + DSIconSize.SM + self._ICON_TEXT_GAP,
                    rect.top(),
                    advance,
                    rect.height(),
                ),
                Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter,
                text,
            )
        painter.restore()

    def _fitted_text(self, metrics: QFontMetrics, width: int) -> str:
        """Texto do botão, ou sua versão com "…" quando a largura disponível não o comporta.

        O `elidedText` compara com a largura fracionária e cortaria um texto cuja largura
        arredondada já cabe, por isso o texto inteiro só passa por ele quando de fato excede.
        """
        text = self.text()
        if metrics.horizontalAdvance(text) <= width:
            return text
        return metrics.elidedText(text, Qt.TextElideMode.ElideRight, width)

    def _paint_image(
        self, painter: QPainter, rect: QRectF, image: DSImage, left: int
    ) -> None:
        resolved = image.resolved(
            DSIconSize.SM, self._content_color(self.visual_state())
        )
        if resolved.is_icon:
            size = resolved.icon_size
            top = rect.center().y() - _ink_center(resolved.icon_glyph, size)
            paint_icon(
                painter,
                QRectF(
                    QPointF(left, floor(top + 0.5) + resolved.icon_offset_y),
                    QSizeF(size, size),
                ),
                resolved.icon_glyph,
                size,
                resolved.icon_color,
            )
            return
        pixmap = resolved.pixmap
        if pixmap is None:
            return
        height = pixmap.height() / pixmap.devicePixelRatio()
        painter.drawPixmap(
            QPointF(left, rect.top() + (rect.height() - height) / 2), pixmap
        )
