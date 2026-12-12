"""Scenarios of DSDialog (components/dialogs/dialog.py):

Message
- Message returns after the action
- Message has a single default primary button
- Message uses the custom action text
- Message window title defaults to the app name
- Message window title can be given

Confirm
- Confirm returns true when the action is chosen
- Confirm returns false on cancel
- Confirm default button is cancel
- Confirm escape returns false
- Confirm enter on the focused action button still answers cancel
- Confirm without destructive uses a primary button
- Destructive button is an outline in the error color
- Default secondary button has a brand border
- Non default secondary button keeps the light border
- Disabled primary uses the subtle surface and text
- Enabled primary stays filled
- Action palette replaces the role palette

Header
- Status icon follows the status
- Status none has no icon
- Custom icon replaces the status icon
- Detail paragraph is shown
- Without detail there is a single paragraph
- Set model none removes the header
- Header texts wrap inside the dialog width

Content and actions
- Set content places the widget
- Set content replaces the previous widget
- Set actions keeps order roles and default
- Set actions rejects more than one default
- Set content schedules the old widget for deletion
- Buttons are right aligned in the given order
- Escape without cancel action closes with none
- Enter triggers the default action
- Closing the window returns none through the cancel action
- Closing the window without cancel action returns none
- Choosing an action returns it from exec
- Dialog is modal with fixed width

Form
- Form window title is its title
- Form is wider than a message
- Action is disabled until required fields are filled
- Optional field does not block the action
- Initial values enable the action
- Values mirror the fields
- Mask is applied to the field
- Enter on an incomplete form keeps the dialog open
- Tab order goes through the fields then the action buttons

Trigger
- Trigger true closes the dialog with the action
- Trigger false keeps the dialog open
- Trigger receives the dialog
- Action without trigger closes
- Enter on the default action runs its trigger
- Enter with a false trigger keeps the dialog open
- Cancel returns none

Field error
- Field error shows under the field
- Field error grows the dialog and sits below the field
- Editing a field clears its error
- Unknown field key raises

Constructor
- Constructor arguments equal the set path
- Constructor content is placed
"""

import pytest
from PyQt6.QtCore import Qt
from PyQt6.QtTest import QTest
from PyQt6.QtWidgets import QApplication, QWidget

from mc_designsystem.components import (
    DSDialog,
    DSDialogAction,
    DSDialogActionRole,
    DSDialogField,
    DSDialogModel,
    DSLabel,
    DSTextInput,
)
from mc_designsystem.components.icons._icon_label import DSIconLabel
from mc_designsystem.helpers import DSInputMask
from mc_designsystem.tokens import DSIcon, DSPalette, DSStatusType, qss_color
from tests.mocks import TriggerRecorderMock
from tests.support.dialogs import on_modal

MODEL = DSDialogModel("Remover planilha?", "Os dados não são apagados.")
PRIMARY = DSDialogActionRole.PRIMARY
SECONDARY = DSDialogActionRole.SECONDARY
DESTRUCTIVE = DSDialogActionRole.DESTRUCTIVE
CANCEL = DSDialogActionRole.CANCEL


@pytest.fixture
def make_dialog(qtbot):
    def build(title="Título", **kwargs):
        dialog = DSDialog(title=title, **kwargs)
        qtbot.addWidget(dialog)
        return dialog

    return build


@pytest.fixture
def labels():
    def collect(dialog):
        return [label.text() for label in dialog.findChildren(DSLabel)]

    return collect


def click(dialog, text):
    next(b for b in dialog.buttons if b.text() == text).click()


class TestDSDialogMessage:
    def test_message_returns_after_the_action(self):
        # Given
        on_modal(lambda dialog: click(dialog, "OK"))
        # When
        result = DSDialog.message(None, MODEL)
        # Then
        assert result is None

    def test_message_has_a_single_default_primary_button(self, make_dialog):
        # Given
        dialog = make_dialog()
        # When
        dialog.set_actions([DSDialogAction("OK", PRIMARY, default=True)])
        # Then
        assert [b.text() for b in dialog.buttons] == ["OK"]
        assert dialog.buttons[0].isDefault()

    def test_message_uses_the_custom_action_text(self):
        # Given
        seen = []
        on_modal(lambda dialog: (seen.append(dialog.actions), dialog.reject()))
        # When
        DSDialog.message(None, MODEL, action_text="Entendi")
        # Then
        assert [a.text for a in seen[0]] == ["Entendi"]
        assert seen[0][0].default

    def test_message_window_title_defaults_to_the_app_name(self):
        # Given
        QApplication.setApplicationDisplayName("Maria Cacau")
        seen = []
        on_modal(lambda dialog: (seen.append(dialog.windowTitle()), dialog.reject()))
        # When
        DSDialog.message(None, MODEL)
        # Then
        assert seen == ["Maria Cacau"]

    def test_message_window_title_can_be_given(self):
        # Given
        seen = []
        on_modal(lambda dialog: (seen.append(dialog.windowTitle()), dialog.reject()))
        # When
        DSDialog.message(None, MODEL, window_title="Planilhas")
        # Then
        assert seen == ["Planilhas"]


class TestDSDialogConfirm:
    def test_confirm_returns_true_when_the_action_is_chosen(self):
        # Given
        on_modal(lambda dialog: click(dialog, "Remover"))
        # When
        result = DSDialog.confirm(None, MODEL, "Remover", destructive=True)
        # Then
        assert result is True

    def test_confirm_returns_false_on_cancel(self):
        # Given
        on_modal(lambda dialog: click(dialog, "Cancelar"))
        # When
        result = DSDialog.confirm(None, MODEL, "Remover")
        # Then
        assert result is False

    def test_confirm_default_button_is_cancel(self):
        # Given
        seen = []
        on_modal(
            lambda dialog: (
                seen.append([(b.text(), b.isDefault()) for b in dialog.buttons]),
                dialog.reject(),
            )
        )
        # When
        DSDialog.confirm(None, MODEL, "Remover")
        # Then
        assert seen == [[("Remover", False), ("Cancelar", True)]]

    def test_confirm_escape_returns_false(self):
        # Given
        on_modal(lambda dialog: QTest.keyClick(dialog, Qt.Key.Key_Escape))
        # When
        result = DSDialog.confirm(None, MODEL, "Remover", destructive=True)
        # Then
        assert result is False

    def test_confirm_enter_on_the_focused_action_button_still_answers_cancel(self):
        # Given
        on_modal(lambda dialog: QTest.keyClick(dialog.buttons[0], Qt.Key.Key_Return))
        # When
        result = DSDialog.confirm(None, MODEL, "Remover", destructive=True)
        # Then
        assert result is False

    def test_confirm_without_destructive_uses_a_primary_button(self, make_dialog):
        # Given
        dialog = make_dialog()
        # When
        dialog.set_actions([DSDialogAction("Salvar", PRIMARY)])
        # Then
        assert dialog.buttons[0].palette == DSPalette()

    def test_destructive_button_is_an_outline_in_the_error_color(self, make_dialog):
        # Given
        dialog = make_dialog()
        error = DSStatusType.ERROR
        # When
        dialog.set_actions([DSDialogAction("Remover", DESTRUCTIVE)])
        # Then
        button = dialog.buttons[0]
        palette = button.palette
        assert palette.surface_subtle == dialog.palette.surface
        assert palette.surface_hover == error.palette.tint
        assert palette.text == error.color
        assert palette.border == error.color
        sheet = button.styleSheet()
        assert f"color: {qss_color(error.color)}" in sheet
        assert f"border: 1px solid {qss_color(error.color)}" in sheet

    def test_default_secondary_button_has_a_brand_border(self, make_dialog):
        # Given
        dialog = make_dialog()
        # When
        dialog.set_actions([DSDialogAction("Cancelar", CANCEL, default=True)])
        # Then
        button = dialog.buttons[0]
        assert button.palette.border == dialog.palette.fill
        assert (
            f"border: 1px solid {qss_color(dialog.palette.fill)}" in button.styleSheet()
        )

    def test_non_default_secondary_button_keeps_the_light_border(self, make_dialog):
        # Given
        dialog = make_dialog()
        # When
        dialog.set_actions([DSDialogAction("Cancelar", CANCEL)])
        # Then
        assert dialog.buttons[0].palette.border == dialog.palette.border

    def test_disabled_primary_uses_the_subtle_surface_and_text(self, make_dialog):
        # Given
        dialog = make_dialog()
        dialog.set_fields([DSDialogField("a", "A")])
        # When
        dialog.set_actions([DSDialogAction("Conectar", PRIMARY, default=True)])
        # Then
        button = dialog.buttons[0]
        palette = dialog.palette
        disabled = button.styleSheet().split("QPushButton:disabled")[1]
        assert not button.isEnabled()
        assert button.graphicsEffect() is None
        assert f"background-color: {qss_color(palette.surface_subtle)}" in disabled
        assert f"color: {qss_color(palette.text_subtle)}" in disabled
        assert f"border: 1px solid {qss_color(palette.border)}" in disabled

    def test_enabled_primary_stays_filled(self, make_dialog):
        # Given
        dialog = make_dialog()
        # When
        dialog.set_actions([DSDialogAction("OK", PRIMARY, default=True)])
        # Then
        button = dialog.buttons[0]
        assert button.isEnabled()
        assert (
            f"background-color: {qss_color(dialog.palette.fill)}" in button.styleSheet()
        )


class TestDSDialogHeader:
    @pytest.mark.parametrize(
        ("status", "icon"),
        [
            (DSStatusType.SUCCESS, DSIcon.CHECK_CIRCLE),
            (DSStatusType.ERROR, DSIcon.X_CIRCLE),
            (DSStatusType.WARNING, DSIcon.WARNING),
            (DSStatusType.INFO, DSIcon.INFO),
        ],
    )
    def test_status_icon_follows_the_status(self, make_dialog, status, icon):
        # Given
        dialog = make_dialog()
        # When
        dialog.set_model(DSDialogModel("t", "m", status))
        # Then
        glyphs = [label.text() for label in dialog.findChildren(DSIconLabel)]
        assert glyphs == [icon.value]

    def test_status_none_has_no_icon(self, make_dialog):
        # Given
        dialog = make_dialog()
        # When
        dialog.set_model(DSDialogModel("t", "m", None))
        # Then
        assert dialog.findChildren(DSIconLabel) == []

    def test_custom_icon_replaces_the_status_icon(self, make_dialog):
        # Given
        dialog = make_dialog()
        # When
        dialog.set_model(DSDialogModel("t", "m", icon=DSIcon.ALERT_CIRCLE))
        # Then
        glyphs = [label.text() for label in dialog.findChildren(DSIconLabel)]
        assert glyphs == [DSIcon.ALERT_CIRCLE.value]

    def test_detail_paragraph_is_shown(self, make_dialog, labels):
        # Given
        dialog = make_dialog()
        # When
        dialog.set_model(DSDialogModel("t", "m", detail="d"))
        # Then
        assert labels(dialog) == ["t", "m", "d"]

    def test_without_detail_there_is_a_single_paragraph(self, make_dialog, labels):
        # Given
        dialog = make_dialog()
        # When
        dialog.set_model(DSDialogModel("t", "m"))
        # Then
        assert labels(dialog) == ["t", "m"]

    def test_set_model_none_removes_the_header(self, make_dialog, labels):
        # Given
        dialog = make_dialog()
        dialog.set_model(DSDialogModel("t", "m"))
        # When
        dialog.set_model(None)
        # Then
        assert dialog.model is None
        assert labels(dialog) == []

    def test_header_texts_wrap_inside_the_dialog_width(self, make_dialog):
        # Given
        dialog = make_dialog()
        short = DSDialogModel("t", "m")
        long = DSDialogModel("t", "mensagem muito longa " * 12)
        # When
        dialog.set_model(short)
        short_height = dialog.height()
        dialog.set_model(long)
        # Then
        assert dialog.width() == 400
        assert dialog.height() > short_height


class TestDSDialogContentAndActions:
    def test_set_content_places_the_widget(self, make_dialog):
        # Given
        dialog = make_dialog()
        widget = QWidget()
        # When
        dialog.set_content(widget)
        # Then
        assert dialog.content is widget
        assert widget.parent() is dialog

    def test_set_content_replaces_the_previous_widget(self, make_dialog):
        # Given
        dialog = make_dialog()
        first, second = QWidget(), QWidget()
        dialog.set_content(first)
        # When
        dialog.set_content(second)
        # Then
        assert dialog.content is second
        assert first.parent() is None

    def test_set_actions_keeps_order_roles_and_default(self, make_dialog):
        # Given
        dialog = make_dialog()
        actions = [
            DSDialogAction("A", PRIMARY, default=True),
            DSDialogAction("B", SECONDARY),
            DSDialogAction("C", CANCEL),
        ]
        # When
        dialog.set_actions(actions)
        # Then
        assert list(dialog.actions) == actions
        assert [b.text() for b in dialog.buttons] == ["A", "B", "C"]
        assert [b.isDefault() for b in dialog.buttons] == [True, False, False]

    def test_buttons_are_right_aligned_in_the_given_order(self, make_dialog):
        # Given
        dialog = make_dialog()
        dialog.set_actions([DSDialogAction("A"), DSDialogAction("B", CANCEL)])
        # When
        dialog.show()
        first, second = dialog.buttons
        # Then
        assert first.x() < second.x()
        assert second.geometry().right() + 24 == dialog.width() - 1
        assert first.width() >= 88
        assert first.height() == 32

    def test_escape_without_cancel_action_closes_with_none(self, make_dialog):
        # Given
        dialog = make_dialog()
        dialog.set_actions([DSDialogAction("OK", PRIMARY, default=True)])
        # When
        QTest.keyClick(dialog, Qt.Key.Key_Escape)
        # Then
        assert dialog.chosen is None
        assert dialog.result() == 0

    def test_enter_triggers_the_default_action(self, make_dialog):
        # Given
        dialog = make_dialog()
        ok = DSDialogAction("OK", PRIMARY, default=True)
        dialog.set_actions([DSDialogAction("Outra", SECONDARY), ok])
        on_modal(lambda d: QTest.keyClick(d, Qt.Key.Key_Return))
        # When
        result = dialog.exec()
        # Then
        assert result is ok
        assert dialog.result() == 1

    def test_closing_the_window_returns_none_through_the_cancel_action(
        self, make_dialog
    ):
        # Given
        dialog = make_dialog()
        trigger = TriggerRecorderMock()
        dialog.set_actions(
            [
                DSDialogAction("OK", PRIMARY, default=True),
                DSDialogAction("Cancelar", CANCEL, on_trigger=trigger),
            ]
        )
        on_modal(lambda d: d.close())
        # When
        result = dialog.exec()
        # Then
        assert result is None
        assert dialog.result() == 0
        assert trigger.calls == [dialog]

    def test_closing_the_window_without_cancel_action_returns_none(self, make_dialog):
        # Given
        dialog = make_dialog()
        dialog.set_actions([DSDialogAction("OK", PRIMARY, default=True)])
        on_modal(lambda d: d.close())
        # When
        result = dialog.exec()
        # Then
        assert result is None

    def test_choosing_an_action_returns_it_from_exec(self, make_dialog):
        # Given
        dialog = make_dialog()
        ok = DSDialogAction("OK", PRIMARY, default=True)
        dialog.set_actions([ok])
        on_modal(lambda d: d.buttons[0].click())
        # When
        result = dialog.exec()
        # Then
        assert result is ok

    def test_dialog_is_modal_with_fixed_width(self, make_dialog):
        # When
        dialog = make_dialog()
        # Then
        assert dialog.isModal()
        assert dialog.width() == 400
        assert dialog.minimumWidth() == dialog.maximumWidth() == 400


FIELDS = [
    DSDialogField("link", "Link da planilha", "https://..."),
    DSDialogField("nome", "Nome", "Ex.: Maria Cacau"),
]


def type_into(dialog, key, text):
    dialog.inputs[key]._edit.setText(text)


@pytest.fixture
def form(make_dialog):
    def build(fields=FIELDS, trigger=None):
        return make_dialog(
            "Conectar com planilha",
            fields=fields,
            actions=[
                DSDialogAction("Conectar", PRIMARY, default=True, on_trigger=trigger),
                DSDialogAction("Cancelar", CANCEL),
            ],
        )

    return build


class TestDSDialogForm:
    def test_form_window_title_is_its_title(self, form):
        # When
        dialog = form()
        # Then
        assert dialog.windowTitle() == "Conectar com planilha"

    def test_form_is_wider_than_a_message(self, form):
        # When
        dialog = form()
        # Then
        assert dialog.width() == 460

    def test_action_is_disabled_until_required_fields_are_filled(self, form):
        # Given
        dialog = form()
        action = dialog.buttons[0]
        # Then
        assert not action.isEnabled()
        # When
        type_into(dialog, "link", "https://docs.google.com/x")
        # Then
        assert not action.isEnabled()
        # When
        type_into(dialog, "nome", "P2026")
        # Then
        assert action.isEnabled()
        # When
        type_into(dialog, "nome", "")
        # Then
        assert not action.isEnabled()

    def test_cancel_stays_enabled_while_the_form_is_incomplete(self, form):
        # When
        dialog = form()
        # Then
        assert dialog.buttons[1].isEnabled()

    def test_optional_field_does_not_block_the_action(self, form):
        # Given
        dialog = form(
            [DSDialogField("a", "A"), DSDialogField("b", "B", required=False)]
        )
        # When
        type_into(dialog, "a", "x")
        # Then
        assert dialog.buttons[0].isEnabled()

    def test_initial_values_enable_the_action(self, form):
        # When
        dialog = form([DSDialogField("a", "A", value="x")])
        # Then
        assert dialog.buttons[0].isEnabled()
        assert dialog.values == {"a": "x"}

    def test_values_mirror_the_fields(self, form):
        # Given
        dialog = form()
        # When
        type_into(dialog, "link", "a")
        type_into(dialog, "nome", "b")
        # Then
        assert dialog.values == {"link": "a", "nome": "b"}
        assert all(isinstance(i, DSTextInput) for i in dialog.inputs.values())

    def test_mask_is_applied_to_the_field(self, form):
        # When
        dialog = form(
            [DSDialogField("cep", "CEP", mask=DSInputMask.CEP, value="01310100")]
        )
        # Then
        assert dialog.inputs["cep"].mask is DSInputMask.CEP
        assert dialog.values == {"cep": "01310-100"}

    def test_enter_on_an_incomplete_form_keeps_the_dialog_open(self, form):
        # Given
        dialog = form()
        dialog.show()
        # When
        QTest.keyClick(dialog, Qt.Key.Key_Return)
        # Then
        assert dialog.isVisible()
        assert dialog.chosen is None


class TestDSDialogTrigger:
    def test_trigger_true_closes_the_dialog_with_the_action(self, form):
        # Given
        dialog = form([DSDialogField("a", "A", value="x")], TriggerRecorderMock(True))
        on_modal(lambda d: click(d, "Conectar"))
        # When
        result = dialog.exec()
        # Then
        assert result is dialog.actions[0]
        assert dialog.result() == 1

    def test_trigger_false_keeps_the_dialog_open(self, form):
        # Given
        trigger = TriggerRecorderMock(False)
        dialog = form([DSDialogField("a", "A", value="x")], trigger)
        dialog.show()
        # When
        click(dialog, "Conectar")
        # Then
        assert trigger.calls == [dialog]
        assert dialog.isVisible()
        assert dialog.chosen is None

    def test_trigger_receives_the_dialog(self, form):
        # Given
        seen = []
        trigger = TriggerRecorderMock(on_call=lambda d: seen.append(d.values))
        dialog = form([DSDialogField("a", "A", value="x")], trigger)
        on_modal(lambda d: click(d, "Conectar"))
        # When
        dialog.exec()
        # Then
        assert trigger.calls == [dialog]
        assert seen == [{"a": "x"}]

    def test_action_without_trigger_closes(self, form):
        # Given
        dialog = form([DSDialogField("a", "A", value="x")])
        on_modal(lambda d: click(d, "Conectar"))
        # When
        result = dialog.exec()
        # Then
        assert result is dialog.actions[0]

    def test_enter_on_the_default_action_runs_its_trigger(self, form):
        # Given
        trigger = TriggerRecorderMock(True)
        dialog = form([DSDialogField("a", "A", value="x")], trigger)
        on_modal(lambda d: QTest.keyClick(d, Qt.Key.Key_Return))
        # When
        result = dialog.exec()
        # Then
        assert trigger.calls == [dialog]
        assert result is dialog.actions[0]

    def test_enter_with_a_false_trigger_keeps_the_dialog_open(self, form):
        # Given
        trigger = TriggerRecorderMock(False)
        dialog = form([DSDialogField("a", "A", value="x")], trigger)
        dialog.show()
        # When
        QTest.keyClick(dialog, Qt.Key.Key_Return)
        # Then
        assert trigger.calls == [dialog]
        assert dialog.isVisible()

    def test_cancel_returns_none(self, form):
        # Given
        dialog = form()
        on_modal(lambda d: click(d, "Cancelar"))
        # When
        result = dialog.exec()
        # Then
        assert result is None
        assert not result


class TestDSDialogFieldError:
    def test_field_error_shows_under_the_field(self, form):
        # Given
        dialog = form()
        # When
        dialog.set_field_error("link", "Link inválido")
        # Then
        link, nome = dialog.inputs["link"], dialog.inputs["nome"]
        assert link._status is DSStatusType.ERROR
        assert link._message.text() == "Link inválido"
        assert not link._message.isHidden()
        assert nome._status is None

    def test_field_error_grows_the_dialog_and_sits_below_the_field(self, form):
        # Given
        dialog = form()
        dialog.show()
        height = dialog.height()
        # When
        dialog.set_field_error("link", "Link inválido")
        # Then
        link, nome = dialog.inputs["link"], dialog.inputs["nome"]
        message = link._message
        assert message.mapTo(dialog, message.rect().topLeft()).y() >= (
            link._frame.mapTo(dialog, link._frame.rect().bottomLeft()).y()
        )
        assert nome.mapTo(dialog, nome.rect().topLeft()).y() >= (
            message.mapTo(dialog, message.rect().bottomLeft()).y()
        )
        assert dialog.height() > height

    def test_editing_a_field_clears_its_error(self, form):
        # Given
        dialog = form()
        dialog.set_field_error("link", "Link inválido")
        # When
        type_into(dialog, "link", "abcd")
        # Then
        assert dialog.inputs["link"]._status is None

    def test_unknown_field_key_raises(self, form):
        # Given
        dialog = form()
        # When / Then
        with pytest.raises(KeyError):
            dialog.set_field_error("missing", "x")


class TestDSDialogConstructor:
    def test_constructor_arguments_equal_the_set_path(self, make_dialog):
        # Given
        actions = [DSDialogAction("OK", PRIMARY, default=True)]
        built = make_dialog(model=MODEL, fields=FIELDS, actions=actions)
        manual = make_dialog()
        # When
        manual.set_model(MODEL)
        manual.set_fields(FIELDS)
        manual.set_actions(actions)
        # Then
        assert built.model == manual.model == MODEL
        assert built.fields == manual.fields
        assert built.actions == manual.actions
        assert built.height() == manual.height()
        assert built.width() == manual.width() == 460

    def test_constructor_content_is_placed(self, make_dialog):
        # Given
        widget = QWidget()
        # When
        dialog = make_dialog(content=widget)
        # Then
        assert dialog.content is widget


class TestDSDialogActionPalette:
    def test_action_palette_replaces_the_role_palette(self, make_dialog):
        # Given
        dialog = make_dialog()
        custom = DSPalette(text=DSStatusType.WARNING.color)
        # When
        dialog.set_actions([DSDialogAction("Remover", DESTRUCTIVE, palette=custom)])
        # Then
        assert dialog.buttons[0].palette == custom


class TestDSDialogActionsGuard:
    def test_set_actions_rejects_more_than_one_default(self, make_dialog):
        # Given
        dialog = make_dialog()
        actions = [
            DSDialogAction("A", PRIMARY, default=True),
            DSDialogAction("B", CANCEL, default=True),
        ]
        # When / Then
        with pytest.raises(ValueError):
            dialog.set_actions(actions)


class TestDSDialogLifecycle:
    def test_set_content_schedules_the_old_widget_for_deletion(
        self, make_dialog, qtbot
    ):
        # Given
        dialog = make_dialog()
        first = QWidget()
        dialog.set_content(first)
        # When
        with qtbot.waitSignal(first.destroyed, timeout=1000):
            dialog.set_content(QWidget())
        # Then
        assert dialog.content is not first

    def test_tab_order_goes_through_the_fields_then_the_action_buttons(self, form):
        # Given
        dialog = form()
        dialog.show()
        order = []
        widget = dialog.inputs["link"]._edit
        # When
        for _ in range(4):
            order.append(widget)
            widget = widget.nextInFocusChain()
            while not widget.focusPolicy() & Qt.FocusPolicy.TabFocus:
                widget = widget.nextInFocusChain()
        # Then
        assert order[1] is dialog.inputs["nome"]._edit
        assert order[2:] == [dialog.buttons[0], dialog.buttons[1]]
