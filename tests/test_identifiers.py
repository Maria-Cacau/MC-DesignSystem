"""Scenarios of the identifiers across the public components:

- Every public component accepts an identifier and is identifiable
- The identifier is keyword only
- Every concrete public component has a factory in the identifier support
- Every declared part exists under the identifier
- Only the root and its parts are named
- Clearing the identifier clears every name
- Components are unnamed without identifier
- No stylesheet selects a widget by object name
"""

import inspect
import re
from pathlib import Path

import pytest
from PyQt6.QtCore import QObject
from PyQt6.QtWidgets import QWidget

import mc_designsystem
from mc_designsystem import components
from mc_designsystem.helpers import DSIdentifiable
from tests.support.identifiers import FACTORIES

PUBLIC = {
    name: value
    for name, value in vars(components).items()
    if not name.startswith("_")
    and inspect.isclass(value)
    and issubclass(value, QWidget)
}
ABSTRACT = {"DSInputBase"}
CONCRETE = {name: cls for name, cls in PUBLIC.items() if name not in ABSTRACT}
SOURCE = Path(mc_designsystem.__file__).parent
QT_OWNED = re.compile(r"qt_|Scroll(Left|Right)Button")
SELECTOR = re.compile(r"#[A-Za-z_{]")
QT_CALENDAR_SELECTOR = "QWidget#qt_calendar_navigationbar"


def named(widget: QObject) -> dict[str, QObject]:
    names = {}
    for child in widget.findChildren(QObject):
        name = child.objectName()
        if name and not QT_OWNED.match(name):
            names[name] = child
    return names


def selector_lines(path: Path) -> list[str]:
    lines = path.read_text().replace(QT_CALENDAR_SELECTOR, "").splitlines()
    return [
        line.strip()
        for line in lines
        if not line.lstrip().startswith("#") and SELECTOR.search(line)
    ]


@pytest.fixture
def build(qtbot):
    def make(cls, identifier="x"):
        widget = FACTORIES[cls](identifier)
        qtbot.addWidget(widget)
        return widget

    return make


class TestIdentifiersPublicComponents:
    @pytest.mark.parametrize("cls", PUBLIC.values(), ids=PUBLIC)
    def test_every_public_component_accepts_an_identifier_and_is_identifiable(
        self, cls
    ):
        # When / Then
        assert issubclass(cls, DSIdentifiable)
        assert "identifier" in inspect.signature(cls.__init__).parameters

    @pytest.mark.parametrize("cls", PUBLIC.values(), ids=PUBLIC)
    def test_the_identifier_is_keyword_only(self, cls):
        # When
        parameter = inspect.signature(cls.__init__).parameters["identifier"]
        # Then
        assert parameter.kind is inspect.Parameter.KEYWORD_ONLY

    @pytest.mark.parametrize("cls", CONCRETE.values(), ids=CONCRETE)
    def test_every_concrete_public_component_has_a_factory(self, cls):
        # When / Then
        assert cls in FACTORIES

    @pytest.mark.parametrize("cls", CONCRETE.values(), ids=CONCRETE)
    def test_every_declared_part_exists_under_the_identifier(self, cls, build):
        # Given
        widget = build(cls)
        # When
        names = named(widget)
        # Then
        for part in cls._IDENTIFIER_PARTS:
            prefix = f"x.{part.value}"
            assert any(
                name == prefix or name.startswith(f"{prefix}.") for name in names
            ), f"{cls.__name__} does not name {prefix}"

    @pytest.mark.parametrize("cls", CONCRETE.values(), ids=CONCRETE)
    def test_only_the_root_and_its_parts_are_named(self, cls, build):
        # Given
        widget = build(cls)
        # When
        names = set(named(widget))
        # Then
        assert widget.objectName() == "x"
        assert all(name.startswith("x.") for name in names)

    @pytest.mark.parametrize("cls", CONCRETE.values(), ids=CONCRETE)
    def test_clearing_the_identifier_clears_every_name(self, cls, build):
        # Given
        widget = build(cls)
        # When
        widget.set_identifier(None)
        # Then
        assert widget.objectName() == ""
        assert named(widget) == {}

    @pytest.mark.parametrize("cls", CONCRETE.values(), ids=CONCRETE)
    def test_components_are_unnamed_without_identifier(self, cls, build):
        # Given
        widget = build(cls, identifier=None)
        # When / Then
        assert widget.identifier is None
        assert widget.objectName() == ""
        assert named(widget) == {}


class TestIdentifiersStyleSheets:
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
