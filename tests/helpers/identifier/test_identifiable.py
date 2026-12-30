"""Scenarios of DSIdentifiable (helpers/identifier/identifiable.py):

- Without identifier nothing is named
- Constructor identifier names root and parts
- Set identifier renames root and parts
- Set identifier none clears root and parts
- Collection parts carry the key segment
- Key collisions raise
- Valid formats are accepted
- Invalid formats raise and keep the previous identifier
- Parts are also exposed as accessible identifiers
- Accessible name stays untouched
- Key segments follow the type of the key
- Declared parts default to none
- Other key types raise
- Empty string key raises
- Part name joins identifier and segments
- Part name without identifier is none
- Every public component accepts an identifier and is identifiable
- The identifier is keyword only
- Every concrete public component has a factory in the identifier support
- Every declared part exists under the identifier
- Only the root and its parts are named
- Clearing the identifier clears every name
- Components are unnamed without identifier
"""

import inspect
import re
from enum import Enum

import pytest
from PyQt6.QtCore import QObject
from PyQt6.QtWidgets import QLabel, QWidget

from mc_designsystem import components
from mc_designsystem.components import DSDateInput
from mc_designsystem.helpers import (
    DSIdentifiable,
    DSIdentifierPart,
    ds_key_segment,
    ds_part_name,
)
from tests.mocks import IdentifiableHostMock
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
QT_OWNED = re.compile(r"qt_|Scroll(Left|Right)Button")


def named(widget: QObject) -> dict[str, QObject]:
    names = {}
    for child in widget.findChildren(QObject):
        name = child.objectName()
        if name and not QT_OWNED.match(name):
            names[name] = child
    return names


@pytest.fixture
def build(qtbot):
    def make(cls, identifier="x"):
        widget = FACTORIES[cls](identifier)
        qtbot.addWidget(widget)
        return widget

    return make


class Page(Enum):
    ORDERS = 1
    NEW_ORDER = 2


@pytest.fixture
def make(qtbot):
    def build(*args, **kwargs):
        host = IdentifiableHostMock(*args, **kwargs)
        qtbot.addWidget(host)
        return host

    return build


class TestIdentifiable:
    def test_without_identifier_nothing_is_named(self, make):
        # When
        host = make(("a",))
        # Then
        assert host.identifier is None
        assert host.objectName() == ""
        assert host.field.objectName() == ""
        assert host.items["a"].objectName() == ""

    def test_constructor_identifier_names_root_and_parts(self, make):
        # When
        host = make(("a",), identifier="customer")
        # Then
        assert host.identifier == "customer"
        assert host.objectName() == "customer"
        assert host.findChild(QLabel, "customer.field") is host.field
        assert host.findChild(QLabel, "customer.item.a") is host.items["a"]

    def test_set_identifier_renames_root_and_parts(self, make):
        # Given
        host = make(("a",), identifier="old")
        # When
        host.set_identifier("fresh")
        # Then
        assert host.objectName() == "fresh"
        assert host.field.objectName() == "fresh.field"
        assert host.items["a"].objectName() == "fresh.item.a"

    def test_set_identifier_none_clears_root_and_parts(self, make):
        # Given
        host = make(("a",), identifier="customer")
        # When
        host.set_identifier(None)
        # Then
        assert host.identifier is None
        assert host.objectName() == ""
        assert host.field.objectName() == ""
        assert host.items["a"].objectName() == ""

    def test_collection_parts_carry_the_key_segment(self, make):
        # When
        host = make((Page.NEW_ORDER, "Pending Review", 7), identifier="nav")
        # Then
        assert host.items[Page.NEW_ORDER].objectName() == "nav.item.new_order"
        assert host.items["Pending Review"].objectName() == "nav.item.pending_review"
        assert host.items[7].objectName() == "nav.item.7"

    def test_key_collisions_raise(self, make):
        # When / Then
        with pytest.raises(ValueError):
            make(("A b", "a_b"), identifier="nav")

    @pytest.mark.parametrize("identifier", ["a", "customer_2", "orders.list", "a.b.c"])
    def test_valid_formats_are_accepted(self, make, identifier):
        # When
        host = make(identifier=identifier)
        # Then
        assert host.identifier == identifier

    @pytest.mark.parametrize(
        "identifier", ["", "Customer", "a b", "a-b", "a..b", ".a", "a.", "a/b", "#a"]
    )
    def test_invalid_formats_raise_and_keep_the_previous_identifier(
        self, make, identifier
    ):
        # Given
        host = make(("a",), identifier="kept")
        # When / Then
        with pytest.raises(ValueError):
            host.set_identifier(identifier)
        # Then
        assert host.identifier == "kept"
        assert host.field.objectName() == "kept.field"

    def test_parts_are_also_exposed_as_accessible_identifiers(self, make):
        # When
        host = make(("a",), identifier="customer")
        # Then
        assert host.accessibleIdentifier() == "customer"
        assert host.field.accessibleIdentifier() == "customer.field"

    def test_accessible_name_stays_untouched(self, make):
        # When
        host = make(identifier="customer")
        # Then
        assert host.accessibleName() == ""
        assert host.field.accessibleName() == ""

    def test_declared_parts_default_to_none(self):
        # When / Then
        assert DSIdentifiable._IDENTIFIER_PARTS == ()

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
        if isinstance(widget, DSDateInput):
            widget.calendar_view()  # the calendar only exists after the first use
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


class TestIdentifierKeySegment:
    @pytest.mark.parametrize(
        ("key", "segment"),
        [
            (Page.ORDERS, "orders"),
            (Page.NEW_ORDER, "new_order"),
            ("Paid", "paid"),
            ("São Paulo/SP", "s_o_paulo_sp"),
            (0, "0"),
            (42, "42"),
        ],
    )
    def test_key_segments_follow_the_type_of_the_key(self, key, segment):
        # When / Then
        assert ds_key_segment(key) == segment

    @pytest.mark.parametrize("key", [True, 1.5, (1, 2), b"a", None])
    def test_other_key_types_raise(self, key):
        # When / Then
        with pytest.raises(ValueError):
            ds_key_segment(key)

    def test_empty_string_key_raises(self):
        # When / Then
        with pytest.raises(ValueError):
            ds_key_segment("")

    def test_part_name_joins_identifier_and_segments(self):
        # When / Then
        assert (
            ds_part_name("nav", DSIdentifierPart.ITEM, Page.ORDERS) == "nav.item.orders"
        )
        assert ds_part_name("nav") == "nav"

    def test_part_name_without_identifier_is_none(self):
        # When / Then
        assert ds_part_name(None, DSIdentifierPart.FIELD) is None
