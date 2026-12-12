"""Scenarios of the style roles carried by the styled parts of each component:

- Each styled component marks exactly its parts with the expected roles
- Sidebar with a header marks the divider
- Every style role is carried by some component
"""

import pytest
from PyQt6.QtWidgets import QLabel, QWidget

from mc_designsystem.components import DSSidebar
from mc_designsystem.helpers import DSStyleRole
from tests.support.identifiers import FACTORIES

ROLE = DSStyleRole
EXPECTED = {
    "DSAreaInput": {ROLE.INPUT_EDITOR},
    "DSContainer": {ROLE.CONTAINER},
    "DSDateInput": {ROLE.INPUT_EDITOR},
    "DSDialog": {ROLE.DIALOG, ROLE.DIALOG_BAND, ROLE.ICON_LABEL},
    "DSEmptyState": {
        ROLE.CONTAINER,
        ROLE.EMPTY_STATE_MESSAGE,
        ROLE.EMPTY_STATE_TITLE,
        ROLE.ICON_LABEL,
    },
    "DSIconLabel": {ROLE.ICON_LABEL},
    "DSInputGroup": {ROLE.CONTAINER, ROLE.INPUT_EDITOR},
    "DSNotice": {ROLE.ICON_LABEL, ROLE.NOTICE, ROLE.NOTICE_TEXT},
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


class TestStyleRoles:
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
