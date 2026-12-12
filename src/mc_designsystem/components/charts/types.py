"""Tipos que descrevem os itens e os estilos do `DSBarChart`."""

from dataclasses import dataclass
from enum import Enum

from mc_designsystem.tokens import LAYOUT, DSLabelStyle, DSPaletteRole


@dataclass(frozen=True)
class DSBarChartItem:
    """Item do `DSBarChart`: rótulo, valor e, opcionalmente, o texto exibido no lugar do valor.

    Sem `text`, o valor é formatado como número (inteiros sem casas decimais).
    """

    label: str
    value: float
    text: str | None = None

    @property
    def display_text(self) -> str:
        """Texto exibido à direita da barra."""
        if self.text is not None:
            return self.text
        if float(self.value).is_integer():
            return str(int(self.value))
        return f"{self.value:.2f}".rstrip("0")


@dataclass(frozen=True)
class _DSBarChartGeometry:
    bar_height: int
    radius: int
    row_height: int
    row_gap: int
    label_width: int
    value_width: int
    column_gap: int
    track_role: DSPaletteRole
    label_style: DSLabelStyle
    value_style: DSLabelStyle


class DSBarChartStyle(Enum):
    """Estilo das barras do `DSBarChart`, com a geometria e a tipografia de cada um.

    `ROUNDED` é a barra fina de pontas totalmente arredondadas; `SQUARE` é a barra mais grossa de
    raio pequeno, com a coluna de rótulos mais larga.
    """

    ROUNDED = _DSBarChartGeometry(
        bar_height=7,
        radius=LAYOUT.radiusPill,
        row_height=14,
        row_gap=LAYOUT.space10,
        label_width=110,
        value_width=28,
        column_gap=LAYOUT.space12,
        track_role=DSPaletteRole.SURFACE_SUBTLE,
        label_style=DSLabelStyle.caption,
        value_style=DSLabelStyle.mono_strong,
    )
    SQUARE = _DSBarChartGeometry(
        bar_height=14,
        radius=LAYOUT.radius4,
        row_height=20,
        row_gap=LAYOUT.space4,
        label_width=200,
        value_width=52,
        column_gap=LAYOUT.space8,
        track_role=DSPaletteRole.BORDER_SUBTLE,
        label_style=DSLabelStyle.caption_muted,
        value_style=DSLabelStyle.mono_strong,
    )

    @property
    def bar_height(self) -> int:
        """Altura da barra, em pixels."""
        return self.value.bar_height

    @property
    def radius(self) -> float:
        """Raio das pontas da barra e da trilha, limitado à metade da altura."""
        return min(self.value.radius, self.value.bar_height / 2)
