"""Imagem animada do design system."""

from collections.abc import Callable

from PyQt6.QtCore import QBuffer, QIODevice, QObject
from PyQt6.QtGui import QMovie


class DSAnimation:
    """Origem de uma imagem animada (GIF ou WebP), de um arquivo ou de bytes; o par animado de `DSImage`.

    Não guarda reprodução: cada widget pede o próprio `QMovie` com `movie`. Uma origem que não dá
    para ler não levanta erro, e o widget fica sem imagem.

    ```python
    animation = DSAnimation.from_file("carregando.gif")
    loading = DSLoading(animation)
    ```
    """

    def __init__(self, factory: Callable[[QObject], QMovie]) -> None:
        self._factory = factory

    @classmethod
    def from_file(cls, path: str) -> "DSAnimation":
        """Animação lida de um arquivo, que precisa continuar existindo enquanto ela toca."""
        return cls(lambda parent: QMovie(path, parent=parent))

    @classmethod
    def from_bytes(cls, data: bytes) -> "DSAnimation":
        """Animação decodificada de bytes."""

        def create(parent: QObject) -> QMovie:
            movie = QMovie(parent)
            # Filho do movie: o buffer precisa viver enquanto ele ler.
            buffer = QBuffer(movie)
            buffer.setData(data)
            buffer.open(QIODevice.OpenModeFlag.ReadOnly)
            movie.setDevice(buffer)
            return movie

        return cls(create)

    def movie(self, parent: QObject) -> QMovie:
        """Cria um `QMovie` parado, filho de `parent`."""
        return self._factory(parent)
