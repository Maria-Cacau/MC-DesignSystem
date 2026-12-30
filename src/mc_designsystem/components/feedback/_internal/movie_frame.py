"""Quadro da animação do `DSLoading`."""

from typing import override

from PyQt6.QtCore import QPointF, Qt
from PyQt6.QtGui import QMovie, QPainter, QPaintEvent
from PyQt6.QtWidgets import QWidget


class _DSMovieFrame(QWidget):
    """Quadro atual do movie, centralizado e com a proporção mantida."""

    movie: QMovie | None = None

    @override
    def paintEvent(self, event: QPaintEvent) -> None:
        pixmap = self.movie.currentPixmap()
        if pixmap.isNull():
            return
        # Escala em pixels do aparelho: um pixmap em tamanho lógico borra em telas 2x.
        ratio = self.devicePixelRatioF()
        frame = pixmap.scaled(
            self.size() * ratio,
            Qt.AspectRatioMode.KeepAspectRatio,
            Qt.TransformationMode.SmoothTransformation,
        )
        frame.setDevicePixelRatio(ratio)
        size = frame.deviceIndependentSize()
        QPainter(self).drawPixmap(
            QPointF(
                (self.width() - size.width()) / 2, (self.height() - size.height()) / 2
            ),
            frame,
        )
