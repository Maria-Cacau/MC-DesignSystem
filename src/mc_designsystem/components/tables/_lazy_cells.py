"""Fábrica sob demanda dos widgets de célula da tabela."""

from collections.abc import Callable
from typing import override

from PyQt6.QtCore import QEvent, QObject, QRect, QSize, QTimer
from PyQt6.QtWidgets import QScrollArea, QWidget

from ._cells import _DSTableCells
from ._model import _DSTableModel
from ._view import _DSTableView

_FACTORY_MARGIN = 5


class _DSLazyCells(QObject):
    """Cria o widget das linhas visíveis e descarta os que saem da região visível, observando a tabela pelo filtro de eventos."""

    def __init__(
        self,
        table: QWidget,
        view: _DSTableView,
        model: _DSTableModel,
        cells: _DSTableCells,
        identifier: Callable[[], str | None],
    ) -> None:
        super().__init__(table)
        self._table = table
        self._view = view
        self._model = model
        self._cells = cells
        self._identifier = identifier
        self.factories: dict[int, Callable[[int], QWidget]] = {}
        self.hints: dict[int, QSize] = {}
        self._syncing = False
        self._watched_area: QScrollArea | None = None
        self._scroll_timer = QTimer(self, singleShot=True, interval=0)
        self._scroll_timer.timeout.connect(self.sync)
        # Criar widgets de célula dentro do próprio scroll reposiciona a barra; por isso a sincronia é adiada.
        view.scrolled.connect(self._scroll_timer.start)
        table.installEventFilter(self)

    @override
    def eventFilter(self, watched, event) -> bool:
        if watched is self._table:
            types = (QEvent.Type.Show, QEvent.Type.Move)
        else:
            types = (QEvent.Type.Resize, QEvent.Type.Move)
        if event.type() in types:
            self.sync()
        return super().eventFilter(watched, event)

    def set_factory(
        self, position: int, factory: Callable[[int], QWidget] | None
    ) -> None:
        if factory is None:
            self.factories.pop(position, None)
        else:
            self.factories[position] = factory

    def measure_hints(self) -> None:
        """Medida de cada coluna com fábrica: o widget da primeira linha, criado só para medir."""
        self.hints = {}
        if not self._model.rowCount():
            return
        for position, factory in self.factories.items():
            sample = factory(0)
            self.hints[position] = sample.sizeHint()
            sample.deleteLater()

    def _watch_scroll_area(self) -> None:
        area = None
        parent = self._table.parentWidget()
        while parent is not None and area is None:
            area = parent if isinstance(parent, QScrollArea) else None
            parent = parent.parentWidget()
        if area is self._watched_area:
            return
        if self._watched_area is not None:
            self._watched_area.viewport().removeEventFilter(self)
            if self._watched_area.widget() is not None:
                self._watched_area.widget().removeEventFilter(self)
        self._watched_area = area
        if area is not None:
            area.viewport().installEventFilter(self)
            if area.widget() is not None:
                area.widget().installEventFilter(self)

    def _visible_rows(self) -> range:
        """Linhas dentro da viewport da tabela e do `QScrollArea` mais próximo."""
        viewport = self._view.viewport()
        rect = viewport.rect()
        if self._watched_area is not None:
            area = self._watched_area.viewport()
            rect = rect.intersected(
                QRect(viewport.mapFrom(area, area.rect().topLeft()), area.size())
            )
        count = self._model.rowCount()
        if not self._table.isVisible() or rect.isEmpty() or not count:
            return range(0)
        first = max(self._view.rowAt(rect.top()), 0)
        last = self._view.rowAt(rect.bottom())
        return range(first, count if last < 0 else last + 1)

    def sync(self) -> None:
        """Cria o widget das linhas visíveis e descarta os que saíram da região visível mais a folga."""
        if not self.factories or self._syncing:
            return
        self._syncing = True
        try:
            self._watch_scroll_area()
            visible = self._visible_rows()
            keep = range(
                max(visible.start - _FACTORY_MARGIN, 0), visible.stop + _FACTORY_MARGIN
            )
            for position, factory in self.factories.items():
                for r, c in [key for key in self._cells.widgets if key[1] == position]:
                    if r not in keep:
                        self._cells.discard_widget(r, c)
                for r in visible:
                    if (r, position) not in self._cells.widgets:
                        self._create_cell(r, position, factory)
        finally:
            self._syncing = False

    def _create_cell(
        self, row: int, position: int, factory: Callable[[int], QWidget]
    ) -> None:
        widget = factory(row)
        self._cells.add_widget(row, position, widget)
        self._cells.name_widget_cell(self._identifier(), row, position, widget)
