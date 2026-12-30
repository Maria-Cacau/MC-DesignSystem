"""Scenarios of the style role (helpers/style_role.py):

- Set style role stores the dynamic property
- Style selector matches the property value
- Role values are unique
- A stylesheet scoped by role styles only the widget that carries it
- Each styled component marks exactly its parts with the expected roles
- Sidebar with a header marks the divider
- Every style role is carried by some component
- No stylesheet selects a widget by object name
"""

import re
from pathlib import Path

import pytest
from PyQt6.QtGui import QColor
from PyQt6.QtWidgets import QLabel, QWidget

import mc_designsystem
from mc_designsystem.components import DSSidebar
from mc_designsystem.helpers import DSStyleRole, ds_set_style_role, ds_style_selector
from tests.support.identifiers import FACTORIES

ROLE = DSStyleRole
EXPECTED = {
    "DSAreaInput": {ROLE.INPUT_EDITOR},
    "DSCollapsibleCard": {ROLE.CONTAINER},
    "DSContainer": {ROLE.CONTAINER},
    "DSDateInput": {ROLE.INPUT_EDITOR},
    "DSDialog": {ROLE.DIALOG, ROLE.DIALOG_BAND, ROLE.ICON_LABEL},
    "DSEmptyState": {
        ROLE.CONTAINER,
        ROLE.EMPTY_STATE_ACTIONS,
        ROLE.EMPTY_STATE_MESSAGE,
        ROLE.EMPTY_STATE_TITLE,
        ROLE.ICON_LABEL,
    },
    "DSIconLabel": {ROLE.ICON_LABEL},
    "DSInputGroup": {ROLE.CONTAINER, ROLE.INPUT_EDITOR},
    "DSNotice": {ROLE.ICON_LABEL, ROLE.NOTICE, ROLE.NOTICE_TEXT, ROLE.NOTICE_TRAILING},
    "DSScrollArea": {ROLE.SCROLL_AREA, ROLE.SCROLL_CONTENT},
    "DSSectionHeader": {ROLE.SECTION_HEADER},
    "DSSelectInput": {ROLE.INPUT_EDITOR},
    "DSSidebar": {ROLE.NAV_ITEM_TEXT, ROLE.SIDEBAR},
    "DSStatCard": {ROLE.CONTAINER},
    "DSStatusBar": {ROLE.STATUS_BAR, ROLE.STATUS_BAR_TEXT, ROLE.STATUS_BAR_TRAILING},
    "DSTable": {
        ROLE.CONTAINER,
        ROLE.TABLE_FOOTER_SLOT,
        ROLE.TABLE_HEADER,
        ROLE.TABLE_HEADER_SLOT,
        ROLE.TABLE_VIEW,
    },
    "DSTextInput": {ROLE.INPUT_EDITOR},
}


def roles_of(widget: QWidget) -> set[DSStyleRole]:
    values = {
        child.property("dsRole")
        for child in (widget, *widget.findChildren(QWidget))
        if child.property("dsRole")
    }
    return {DSStyleRole(value) for value in values}


def sidebar_with_header(qtbot) -> DSSidebar:
    bar = DSSidebar(header=QLabel("Logo"))
    qtbot.addWidget(bar)
    return bar


SOURCE = Path(mc_designsystem.__file__).parent
SELECTOR = re.compile(r"#[A-Za-z_{]")
QT_CALENDAR_SELECTOR = "QWidget#qt_calendar_navigationbar"


def selector_lines(path: Path) -> list[str]:
    lines = path.read_text().replace(QT_CALENDAR_SELECTOR, "").splitlines()
    return [
        line.strip()
        for line in lines
        if not line.lstrip().startswith("#") and SELECTOR.search(line)
    ]


class TestStyleRole:
    def test_set_style_role_stores_the_dynamic_property(self, qtbot):
        # Given
        widget = QWidget()
        qtbot.addWidget(widget)
        # When
        ds_set_style_role(widget, DSStyleRole.INPUT_EDITOR)
        # Then
        assert widget.property("dsRole") == "input-editor"
        assert widget.objectName() == ""

    def test_style_selector_matches_the_property_value(self):
        # When / Then
        assert ds_style_selector(DSStyleRole.SIDEBAR) == '[dsRole="sidebar"]'

    def test_role_values_are_unique(self):
        # When
        values = [role.value for role in DSStyleRole]
        # Then
        assert len(set(values)) == len(values)

    def test_stylesheet_scoped_by_role_styles_only_the_marked_widget(self, qtbot):
        # Given
        host = QWidget()
        marked, other = QWidget(host), QWidget(host)
        for widget in (host, marked, other):
            widget.setAutoFillBackground(True)
        ds_set_style_role(marked, DSStyleRole.CONTAINER)
        qtbot.addWidget(host)
        # When
        host.setStyleSheet(
            f"{ds_style_selector(DSStyleRole.CONTAINER)} {{ background-color: #ff0000; }}"
        )
        host.show()
        # Then
        assert marked.grab().toImage().pixelColor(1, 1) == QColor("#ff0000")
        assert other.grab().toImage().pixelColor(1, 1) != QColor("#ff0000")

    @pytest.mark.parametrize("cls", FACTORIES, ids=lambda cls: cls.__name__)
    def test_each_styled_component_marks_exactly_its_parts(self, cls, qtbot):
        # Given
        widget = FACTORIES[cls]("x")
        qtbot.addWidget(widget)
        # When / Then
        assert roles_of(widget) == EXPECTED.get(cls.__name__, set())

    def test_sidebar_with_a_header_marks_the_divider(self, qtbot):
        # Given
        bar = sidebar_with_header(qtbot)
        # When / Then
        assert roles_of(bar) == {ROLE.SIDEBAR, ROLE.SIDEBAR_DIVIDER}

    def test_every_style_role_is_carried_by_some_component(self, qtbot):
        # Given
        carried = set(roles_of(sidebar_with_header(qtbot)))
        for cls in FACTORIES:
            widget = FACTORIES[cls]("x")
            qtbot.addWidget(widget)
            carried |= roles_of(widget)
        # When / Then
        assert carried == set(DSStyleRole)

    @pytest.mark.parametrize(
        "path",
        sorted((SOURCE / "components").rglob("*.py"))
        + sorted((SOURCE / "helpers").rglob("*.py")),
        ids=lambda path: str(path.relative_to(SOURCE)),
    )
    def test_no_stylesheet_selects_a_widget_by_object_name(self, path):
        # When
        selectors = selector_lines(path)
        # Then
        assert selectors == []
