"""Stories of DSNotice (components/feedback/notice.py)."""

from PyQt6.QtCore import QSize
from PyQt6.QtGui import QColor
from PyQt6.QtWidgets import QHBoxLayout, QWidget

from mc_designsystem.components import DSButton, DSImage, DSNotice, DSNoticeLink
from mc_designsystem.components.buttons.types import DSButtonType
from mc_designsystem.tokens import DSIcon, DSStatusType
from tests.support.story import DSStory, DSStoryState

COMPONENT = DSNotice
DECLARED_STATES = frozenset({DSStoryState.DEFAULT})
PENDING = []
_SIZE = QSize(340, 80)
_DEFAULT = DSStoryState.DEFAULT


def _notice(**kwargs) -> DSNotice:
    notice = DSNotice(
        "O pedido foi atualizado.", image=DSImage.from_icon(DSIcon.INFO), **kwargs
    )
    notice.setFixedWidth(300)
    return notice


def _warning(trailing: QWidget | None) -> DSNotice:
    notice = DSNotice(
        "Esta planilha já está salva como 'Pedidos 2026'",
        image=DSImage.from_icon(DSIcon.WARNING),
        status=DSStatusType.WARNING,
        trailing=trailing,
    )
    notice.setFixedWidth(680)
    return notice


def _links(**kwargs) -> DSNotice:
    notice = DSNotice(
        "Preencha os campos obrigatórios antes de enviar o pedido. "
        "Os itens abaixo ainda estão em branco.",
        image=DSImage.from_icon(DSIcon.WARNING),
        status=DSStatusType.ERROR,
        links=[
            DSNoticeLink("name", "Nome do cliente"),
            DSNoticeLink("phone", "Telefone"),
            DSNoticeLink("date", "Data de entrega"),
            DSNoticeLink("document", "CPF/CNPJ"),
            DSNoticeLink("payment", "Forma de pagamento"),
        ],
        **kwargs,
    )
    notice.setFixedWidth(300)
    return notice


def _button_row() -> QWidget:
    row = QWidget()
    layout = QHBoxLayout(row)
    layout.setContentsMargins(0, 0, 0, 0)
    layout.addWidget(DSButton("Cancelar", DSButtonType.SECONDARY))
    layout.addWidget(DSButton("Renomear", DSButtonType.SECONDARY))
    return row


STORIES = [
    DSStory(DSNotice, "neutral", _DEFAULT, lambda: _notice(), _SIZE),
    *(
        DSStory(
            DSNotice,
            f"status-{status.value}",
            _DEFAULT,
            lambda status=status: _notice(status=status),
            _SIZE,
        )
        for status in DSStatusType
    ),
    DSStory(
        DSNotice,
        "accent",
        _DEFAULT,
        lambda: _notice(accent=QColor("#7C3AED")),
        _SIZE,
    ),
    DSStory(
        DSNotice,
        "trailing-button",
        _DEFAULT,
        lambda: _warning(DSButton("Renomear", DSButtonType.SECONDARY)),
        QSize(700, 80),
    ),
    DSStory(
        DSNotice,
        "trailing-buttons",
        _DEFAULT,
        lambda: _warning(_button_row()),
        QSize(700, 80),
    ),
    DSStory(DSNotice, "links", _DEFAULT, lambda: _links(), QSize(340, 140)),
    DSStory(
        DSNotice,
        "links-icon-first-line",
        _DEFAULT,
        lambda: _links(icon_on_first_line=True),
        QSize(340, 140),
    ),
]
