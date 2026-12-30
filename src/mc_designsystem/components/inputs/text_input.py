"""Campo de texto de uma linha do design system."""

from typing import override

from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QFont
from PyQt6.QtWidgets import QLineEdit, QWidget

from mc_designsystem.helpers import DSMaskable
from mc_designsystem.shared import DSReadOnly
from mc_designsystem.tokens import TYPOGRAPHY, DSPalette

from .base import DSInputBase
from .types import DSInputType

_MONO_SPACING = 0.5


class DSTextInput(DSReadOnly, DSMaskable, DSInputBase):
    """Campo de texto de uma linha, com rótulo, estado de status e máscara opcional.

    `text_changed` emite a cada alteração e `submitted`, com o texto, ao pressionar Enter. Com
    `set_read_only`, o texto pode ser copiado, mas não editado.

    Quando usar:
        - Para um texto curto, como nome, telefone ou valor.
        - Com `set_status` de erro, dizendo como corrigir.

    Quando evitar:
        - Para texto de várias linhas: use `DSAreaInput`.
        - Para um valor de uma lista conhecida: use `DSSelectInput`.

    Acessibilidade:
        - Enter emite `submitted`.
        - Informe `label`: o `placeholder` some quando a pessoa digita.

    Args:
        alignment: Alinhamento do texto dentro do campo.
        input_type: Restringe o que pode ser digitado, como `INTEGER` ou `DECIMAL`.
        mono: Troca a fonte por uma monoespaçada.

    ```python
    name = DSTextInput("Nome", placeholder="Maria", required=True)
    name.submitted.connect(save)
    name.set_status(DSStatusType.ERROR, "Campo obrigatório")
    ```
    """

    text_changed = pyqtSignal(str)
    submitted = pyqtSignal(str)

    def __init__(
        self,
        label: str | None = None,
        placeholder: str = "",
        text: str = "",
        required: bool = False,
        input_type: DSInputType = DSInputType.TEXT,
        mono: bool = False,
        alignment: Qt.AlignmentFlag = Qt.AlignmentFlag.AlignLeft,
        palette: DSPalette | None = None,
        parent=None,
        *,
        identifier: str | None = None,
    ) -> None:
        super().__init__(label, required, palette, parent, identifier=identifier)
        self._init_maskable()
        self._edit = self._editor
        self._edit.setFont(self._field_font(mono))
        self._edit.setAlignment(alignment)
        self._edit.setPlaceholderText(placeholder)
        self._edit.setText(text)
        self._apply_input_type(input_type)

        self._edit.textChanged.connect(self.text_changed)
        self._edit.returnPressed.connect(lambda: self.submitted.emit(self._edit.text()))

    def _create_editor(self) -> QWidget:
        editor = QLineEdit()
        editor.setFrame(False)
        return editor

    def _supports_placeholder(self) -> bool:
        return True

    def _mask_target(self) -> QLineEdit:
        return self._edit

    # ── API pública ──────────────────────────────────────────────────────────

    @property
    def text(self) -> str:
        """Texto atual do campo."""
        return self._edit.text()

    def set_text(self, text: str) -> None:
        """Define o texto, formatado pela máscara quando há uma."""
        self._edit.setText(self._format_through_mask(text))

    def set_placeholder(self, placeholder: str) -> None:
        """Troca o texto exibido enquanto o campo está vazio."""
        self._release_mask_placeholder()
        self._edit.setPlaceholderText(placeholder)

    # ── Internos ─────────────────────────────────────────────────────────────

    @override
    def _on_read_only_changed(self) -> None:
        self._edit.setReadOnly(self.read_only)
        self._frame.set_read_only(self.read_only)

    @staticmethod
    def _field_font(mono: bool) -> QFont:
        if not mono:
            return TYPOGRAPHY.body.to_qfont()
        font = TYPOGRAPHY.mono.to_qfont()
        font.setLetterSpacing(QFont.SpacingType.AbsoluteSpacing, _MONO_SPACING)
        return font

    def _apply_input_type(self, input_type: DSInputType) -> None:
        validator = input_type.validator
        self._edit.setValidator(validator.create(self._edit) if validator else None)
