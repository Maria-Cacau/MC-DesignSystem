"""Stories of DSDetailList (components/details/detail_list.py)."""

from PyQt6.QtCore import QSize

from mc_designsystem.components import DSDetailList, DSDetailRow
from mc_designsystem.tokens import DSLabelStyle, DSStatusType
from tests.support.story import DSStory, DSStoryState

COMPONENT = DSDetailList
DECLARED_STATES = frozenset({DSStoryState.DEFAULT, DSStoryState.EMPTY})
PENDING = []
_ORDER_ROWS = [
    DSDetailRow("Pedido", "26498,0", value_style=DSLabelStyle.mono),
    DSDetailRow("Cliente", "Mariana Albuquerque"),
    DSDetailRow("Valor total", "R$ 1.946,89", value_style=DSLabelStyle.mono),
    DSDetailRow("1º pagamento", "10/09/26", value_style=DSLabelStyle.mono),
]
_SENT_ROWS = [
    DSDetailRow("Telefone", "11 90000-0000", DSStatusType.SUCCESS, DSLabelStyle.mono),
    DSDetailRow("E-mail", "não informado", DSStatusType.ERROR, DSLabelStyle.body_muted),
    DSDetailRow("Nome e sobrenome", status=DSStatusType.SUCCESS),
    DSDetailRow("CEP", "não informado", DSStatusType.ERROR, DSLabelStyle.body_muted),
    DSDetailRow("Cidade / UF", status=DSStatusType.SUCCESS),
]

STORIES = [
    DSStory(
        DSDetailList,
        "order-data",
        DSStoryState.DEFAULT,
        lambda: DSDetailList(_ORDER_ROWS),
        QSize(320, 92),
    ),
    DSStory(
        DSDetailList,
        "sent-data-with-title",
        DSStoryState.DEFAULT,
        lambda: DSDetailList(_SENT_ROWS, title="Dados enviados à Meta"),
        QSize(320, 156),
    ),
    DSStory(
        DSDetailList,
        "empty",
        DSStoryState.EMPTY,
        lambda: DSDetailList(),
        QSize(320, 40),
    ),
]
