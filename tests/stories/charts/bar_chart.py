"""Stories of DSBarChart (components/charts/bar_chart.py)."""

from PyQt6.QtCore import QSize

from mc_designsystem.components import (
    DSBarChart,
    DSBarChartItem,
    DSBarChartStyle,
    DSSizeMode,
)
from tests.support.story import DSStory, DSStoryState

COMPONENT = DSBarChart
DECLARED_STATES = frozenset({DSStoryState.DEFAULT, DSStoryState.EMPTY})
PENDING = []
_PRODUCTS = [
    DSBarChartItem("(FIN001) Saquinho personalizado 10x15 com laço", 110, "110 un"),
    DSBarChartItem("(LAT006) Latinha 7x5 c/ Adesivo na tampa", 110, "110 un"),
    DSBarChartItem('(LOU001) Lousa Digital-P (8,5") com caneta', 77, "77 un"),
    DSBarChartItem("(LAT011) Latinha 7x5 c/ laço cetim (kit)", 70, "70 un"),
    DSBarChartItem("(VEL004) Velinha 30g tampa rolha + tag", 70, "70 un"),
    DSBarChartItem("(BAR011) Barrinha de Chocolate Barra 20g", 64, "64 un"),
    DSBarChartItem("Saquinho + Laço Cetim (KIT)", 30, "30 un"),
    DSBarChartItem('(LOU003) Lousa Digital-G (12") com caneta', 11, "11 un"),
]
_CARRIERS = [
    DSBarChartItem("Motoboy", 3),
    DSBarChartItem("SEDEX PLP", 1),
    DSBarChartItem("JADLOG COM", 1),
    DSBarChartItem("LATAM CARGO", 1),
]

STORIES = [
    DSStory(
        DSBarChart,
        "square-products",
        DSStoryState.DEFAULT,
        lambda: DSBarChart(_PRODUCTS, style=DSBarChartStyle.SQUARE),
        QSize(520, 200),
    ),
    DSStory(
        DSBarChart,
        "rounded-carriers-highlight",
        DSStoryState.DEFAULT,
        lambda: DSBarChart(_CARRIERS, highlight_max=True),
        QSize(520, 100),
    ),
    DSStory(
        DSBarChart,
        "fixed-height",
        DSStoryState.DEFAULT,
        lambda: DSBarChart(
            _PRODUCTS,
            style=DSBarChartStyle.SQUARE,
            height_mode=DSSizeMode.FIXED,
            fixed_height=120,
        ),
        QSize(520, 152),
    ),
    DSStory(
        DSBarChart,
        "empty",
        DSStoryState.EMPTY,
        lambda: DSBarChart(),
        QSize(520, 40),
    ),
]
