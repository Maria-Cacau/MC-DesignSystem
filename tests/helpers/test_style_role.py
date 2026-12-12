"""Scenarios of the style role (helpers/style_role.py):

- Set style role stores the dynamic property
- Style selector matches the property value
- Role values are unique
- A stylesheet scoped by role styles only the widget that carries it
"""

from PyQt6.QtGui import QColor
from PyQt6.QtWidgets import QWidget

from mc_designsystem.helpers import DSStyleRole, ds_set_style_role, ds_style_selector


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
