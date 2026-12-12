"""Mixin de carregamento de componentes."""

from typing import override

from PyQt6.QtCore import QSize, QTimer
from PyQt6.QtWidgets import QWidget


class DSLoadingHandler:
    """Mixin que dá a um `QWidget` o estado de carregamento padrão do design system.

    Regra para todo componente que carrega: ao iniciar, o componente congela o tamanho que tinha
    (não encolhe nem cresce), esconde o conteúdo e mostra apenas o indicador de carregamento; ao
    terminar, o conteúdo volta e as regras de tamanho voltam ao que o componente definiu. Enquanto
    carrega, qualquer setter de tamanho (mínimo, máximo ou fixo) é guardado e só vale ao terminar,
    então o tamanho congelado nunca é desfeito antes da hora.

    O congelamento e a restauração do tamanho são do mixin. O componente herda `DSLoadingHandler`
    antes da classe Qt na lista de bases, chama `_init_loading` no construtor, alterna o estado com
    `set_loading` e implementa três ganchos:

    - `_hide_loading_content`: esconde o conteúdo próprio (texto, ícone, filhos);
    - `_show_loading_content`: devolve o conteúdo escondido;
    - `_on_loading_tick`: desenha o indicador, recebendo o frame do spinner a cada ciclo.

    ```python
    class Panel(DSLoadingHandler, QLabel):
        def __init__(self) -> None:
            super().__init__("Pronto")
            self._init_loading()

        def _hide_loading_content(self) -> None:
            self.setText("")

        def _show_loading_content(self) -> None:
            self.setText("Pronto")

        def _on_loading_tick(self, frame: str) -> None:
            self.setText(frame)
    ```
    """

    _SPINNER_FRAMES = ("⠋", "⠙", "⠹", "⠸", "⠼", "⠴", "⠦", "⠧", "⠇", "⠏")

    def _init_loading(self) -> None:
        self._is_loading = False
        self._loading_frame = 0
        self._loading_limits = (QSize(), QSize())
        self._loading_timer = QTimer(self)
        self._loading_timer.setInterval(80)
        self._loading_timer.timeout.connect(self._loading_tick)

    @property
    def is_loading(self) -> bool:
        """Indica se o componente está carregando."""
        return self._is_loading

    def set_loading(self, loading: bool) -> None:
        """Liga ou desliga o carregamento; repetir o estado atual não faz nada."""
        if loading == self._is_loading:
            return
        if loading:
            self._begin_loading()
        else:
            self._end_loading()

    def _begin_loading(self) -> None:
        minimum, maximum = self.minimumSize(), self.maximumSize()
        frozen = self.size() if self.isVisible() else self.sizeHint()
        frozen = frozen.expandedTo(minimum).boundedTo(maximum)
        self._loading_limits = (minimum, maximum)
        self._is_loading = True
        QWidget.setMinimumSize(self, frozen)
        QWidget.setMaximumSize(self, frozen)
        self._hide_loading_content()
        self._loading_frame = 0
        self._loading_timer.start()

    def _end_loading(self) -> None:
        self._loading_timer.stop()
        self._is_loading = False
        minimum, maximum = self._loading_limits
        QWidget.setMinimumSize(self, minimum)
        QWidget.setMaximumSize(self, maximum)
        self._show_loading_content()

    def _loading_tick(self) -> None:
        frame = self._SPINNER_FRAMES[self._loading_frame % len(self._SPINNER_FRAMES)]
        self._loading_frame += 1
        self._on_loading_tick(frame)

    def _hide_loading_content(self) -> None:
        """Implementar no componente: esconde o conteúdo enquanto carrega."""
        raise NotImplementedError

    def _show_loading_content(self) -> None:
        """Implementar no componente: devolve o conteúdo escondido ao terminar."""
        raise NotImplementedError

    def _on_loading_tick(self, frame: str) -> None:
        """Implementar no componente: desenha o indicador com o frame do spinner."""
        raise NotImplementedError

    def _store_limits(
        self,
        min_width: int | None = None,
        min_height: int | None = None,
        max_width: int | None = None,
        max_height: int | None = None,
    ) -> None:
        minimum, maximum = self._loading_limits
        if min_width is not None:
            minimum.setWidth(min_width)
        if min_height is not None:
            minimum.setHeight(min_height)
        if max_width is not None:
            maximum.setWidth(max_width)
        if max_height is not None:
            maximum.setHeight(max_height)

    @override
    def setMinimumWidth(self, width: int) -> None:
        if self._is_loading:
            self._store_limits(min_width=width)
            return
        super().setMinimumWidth(width)

    @override
    def setMinimumHeight(self, height: int) -> None:
        if self._is_loading:
            self._store_limits(min_height=height)
            return
        super().setMinimumHeight(height)

    @override
    def setMaximumWidth(self, width: int) -> None:
        if self._is_loading:
            self._store_limits(max_width=width)
            return
        super().setMaximumWidth(width)

    @override
    def setMaximumHeight(self, height: int) -> None:
        if self._is_loading:
            self._store_limits(max_height=height)
            return
        super().setMaximumHeight(height)

    @override
    def setFixedWidth(self, width: int) -> None:
        if self._is_loading:
            self._store_limits(min_width=width, max_width=width)
            return
        super().setFixedWidth(width)

    @override
    def setFixedHeight(self, height: int) -> None:
        if self._is_loading:
            self._store_limits(min_height=height, max_height=height)
            return
        super().setFixedHeight(height)

    @override
    def setMinimumSize(self, *size) -> None:
        if self._is_loading:
            target = size[0] if isinstance(size[0], QSize) else QSize(*size)
            self._store_limits(min_width=target.width(), min_height=target.height())
            return
        super().setMinimumSize(*size)

    @override
    def setMaximumSize(self, *size) -> None:
        if self._is_loading:
            target = size[0] if isinstance(size[0], QSize) else QSize(*size)
            self._store_limits(max_width=target.width(), max_height=target.height())
            return
        super().setMaximumSize(*size)

    @override
    def setFixedSize(self, *size) -> None:
        if self._is_loading:
            target = size[0] if isinstance(size[0], QSize) else QSize(*size)
            self._store_limits(
                target.width(), target.height(), target.width(), target.height()
            )
            return
        super().setFixedSize(*size)
