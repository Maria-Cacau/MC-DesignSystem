from mc_designsystem.components import (
    DSButton,
    DSChart,
    DSChartType,
    DSComboBox,
    DSDateInput,
    DSDialog,
    DSGroupBox,
    DSLabel,
    DSTextInput,
    DSTextView,
)


def test_simple_components(qtbot):
    for widget in (
        DSButton('ok'),
        DSLabel('text'),
        DSComboBox(),
        DSTextInput(),
        DSDateInput(),
        DSTextView(),
        DSGroupBox('title'),
        DSDialog(),
    ):
        qtbot.addWidget(widget)


def test_chart(qtbot):
    for chart_type in DSChartType:
        qtbot.addWidget(DSChart(chart_type))
