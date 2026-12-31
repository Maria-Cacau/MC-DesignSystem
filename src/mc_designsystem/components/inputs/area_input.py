"""Campo de texto de várias linhas do design system."""

from typing import override

from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtWidgets import QPlainTextEdit, QWidget

from mc_designsystem.components.scroll.scroll_bar import ds_scrollbar_setup
from mc_designsystem.components.types import DSSizeMode
from mc_designsystem.helpers import DSStyleRole, ds_style_selector
from mc_designsystem.shared import DSReadOnly
from mc_designsystem.tokens import TYPOGRAPHY, DSPalette

from .base import DSInputBase

_DEFAULT_MIN_HEIGHT = 58
_PADDING_V = 7
_BORDER = 1


def _check_mode(mode: DSSizeMode) -> None:
    if mode is DSSizeMode.FILL:
        raise ValueError(
            "DSAreaInput does not support DSSizeMode.FILL; use FIT or FIXED"
        )


class _DSAreaEdit(QPlainTextEdit):
    resized = pyqtSignal()

    def resizeEvent(self, event) -> None:
        super().resizeEvent(event)
        self.resized.emit()


class DSAreaInput(DSReadOnly, DSInputBase):
    """Campo de texto de várias linhas, com rótulo e estado de status.

    `height_mode` define a altura: `FIT` cresce com o conteúdo, entre a mínima e a máxima; `FIXED`
    mantém a mínima. `FILL` não é aceito e levanta `ValueError`. A barra de rolagem só aparece
    quando o conteúdo passa da altura. `text_changed` emite a cada alteração. Com `set_read_only`, o
    texto pode ser copiado, mas não editado.

    Quando usar:
        - Para texto livre de várias linhas, como uma observação.

    Quando evitar:
        - Para texto de uma linha: use `DSTextInput`.

    Acessibilidade:
        - Enter quebra a linha; por isso, o envio precisa de um botão.
        - Informe `label`: o `placeholder` some quando a pessoa digita.

    Args:
        min_height: Menor altura do campo, em pixels, e a altura exata em `FIXED`.
        max_height: Altura, em pixels, em que o campo para de crescer em `FIT`; `None` não limita.

    ```python
    notes = DSAreaInput("Observação", placeholder="Ex.: entregar na portaria", max_height=160)
    notes.text_changed.connect(save_draft)
    ```
    """

    text_changed = pyqtSignal(str)

    def __init__(
        self,
        label: str | None = None,
        placeholder: str = "",
        text: str = "",
        required: bool = False,
        height_mode: DSSizeMode = DSSizeMode.FIT,
        min_height: int = _DEFAULT_MIN_HEIGHT,
        max_height: int | None = None,
        palette: DSPalette | None = None,
        parent=None,
        *,
        identifier: str | None = None,
    ) -> None:
        _check_mode(height_mode)
        super().__init__(label, required, palette, parent, identifier=identifier)
        self._edit = self._editor
        self._height_mode = height_mode
        self._min_height = min_height
        self._max_height = max_height

        self._edit.setFont(TYPOGRAPHY.body.to_qfont())
        self._edit.document().setDocumentMargin(0)
        self._edit.setPlaceholderText(placeholder)
        self._edit.resized.connect(self._update_height)
        self._edit.document().contentsChanged.connect(self._update_height)
        self._edit.textChanged.connect(
            lambda: self.text_changed.emit(self._edit.toPlainText())
        )

        if text:
            self._edit.setPlainText(text)
        self._update_height()

    def _create_editor(self) -> QWidget:
        editor = _DSAreaEdit()
        editor.setFrameShape(QPlainTextEdit.Shape.NoFrame)
        editor.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        ds_scrollbar_setup(editor, self.palette)
        editor.setLineWrapMode(QPlainTextEdit.LineWrapMode.WidgetWidth)
        return editor

    def _supports_placeholder(self) -> bool:
        return True

    def _editor_qss(self, palette: DSPalette) -> str:  # noqa: ARG002  # hook da base
        editor = ds_style_selector(DSStyleRole.INPUT_EDITOR)
        return f"{editor} {{ padding: {_PADDING_V}px 0; }}"

    @override
    def _apply_palette(self) -> None:
        super()._apply_palette()
        ds_scrollbar_setup(self._edit, self.palette)

    # ── API pública ──────────────────────────────────────────────────────────

    @property
    def text(self) -> str:
        """Texto atual do campo."""
        return self._edit.toPlainText()

    def set_text(self, text: str) -> None:
        """Substitui o texto do campo."""
        self._edit.setPlainText(text)

    def set_placeholder(self, placeholder: str) -> None:
        """Troca o texto exibido enquanto o campo está vazio."""
        self._edit.setPlaceholderText(placeholder)

    @property
    def height_mode(self) -> DSSizeMode:
        """Regra de altura do campo: `FIT` ou `FIXED`."""
        return self._height_mode

    def set_height_mode(self, mode: DSSizeMode) -> None:
        """Troca a regra de altura; `FILL` levanta `ValueError`."""
        _check_mode(mode)
        self._height_mode = mode
        self._update_height()

    def set_min_height(self, min_height: int) -> None:
        """Define a altura mínima da moldura, em pixels."""
        self._min_height = min_height
        self._update_height()

    def set_max_height(self, max_height: int | None) -> None:
        """Define a altura máxima no modo `FIT`; `None` remove o limite."""
        self._max_height = max_height
        self._update_height()

    # ── Internos ─────────────────────────────────────────────────────────────

    @override
    def _on_read_only_changed(self) -> None:
        self._edit.setReadOnly(self.read_only)
        if self.read_only:
            # O QPlainTextEdit só leitura deixa selecionar apenas com o mouse.
            self._edit.setTextInteractionFlags(
                self._edit.textInteractionFlags()
                | Qt.TextInteractionFlag.TextSelectableByKeyboard
            )
        self._frame.set_read_only(self.read_only)

    def _content_height(self) -> int:
        layout = self._edit.document().documentLayout()
        block = self._edit.document().begin()
        total = 0.0
        while block.isValid():
            total += layout.blockBoundingRect(block).height()
            block = block.next()
        return round(total)

    def _update_height(self) -> None:
        field = self._min_height
        needs_scroll = False
        if self._height_mode is DSSizeMode.FIT:
            wanted = self._content_height() + 2 * (_PADDING_V + _BORDER)
            field = max(self._min_height, wanted)
            if self._max_height is not None and field > self._max_height:
                field = max(self._min_height, self._max_height)
            needs_scroll = wanted > field
        else:
            needs_scroll = self._content_height() + 2 * (_PADDING_V + _BORDER) > field
        self._edit.setVerticalScrollBarPolicy(
            Qt.ScrollBarPolicy.ScrollBarAsNeeded
            if needs_scroll
            else Qt.ScrollBarPolicy.ScrollBarAlwaysOff
        )
        self._frame.set_field_height(field)
