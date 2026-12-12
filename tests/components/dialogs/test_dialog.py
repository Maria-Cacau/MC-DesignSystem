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
- Default secondary button still paints the brand border
- Non default secondary button keeps the light border
- Enabled primary stays filled
- Action palette replaces the role palette

Header
- Status icon follows the status
- Status circle is a circle holding the glyph
- Status none has no icon
- Custom icon replaces the status icon
- Detail paragraph is shown
- Without detail there is a single paragraph
- Without model there is no header
- Header texts wrap inside the dialog width

Content and actions
- Content is shown as it is
- Content is placed between the header and the buttons
- Actions keep order roles and default
- Actions reject more than one default
- Buttons are right aligned in the given order
- Escape without cancel action closes with none
- Enter triggers the default action
- Closing the window returns none through the cancel action
- Closing the window without cancel action returns none
- Choosing an action returns it from exec
- Dialog is modal with fixed width
- Window title is the title
- Width is applied

Trigger
- Trigger true closes the dialog with the action
- Trigger false keeps the dialog open
- Trigger receives the dialog
- Action without trigger closes
- Enter on the default action runs its trigger
- Enter with a false trigger keeps the dialog open
- Cancel returns none

Growing content
- Consumer error grows the dialog and the buttons follow
- Clearing the consumer error shrinks the dialog back
- Trigger validation error keeps the dialog fitting

Test support
- Shown dialog in a reference cycle survives until teardown
- Identifier names header texts and actions
- Action key wins over the role name
- Named action click chooses it
- Duplicate roles without key raise
- Duplicate roles with keys are named
- Set identifier none clears the parts
"""

import gc
import weakref

import pytest
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QImage
from PyQt6.QtTest import QTest
from PyQt6.QtWidgets import QApplication, QVBoxLayout, QWidget

from mc_designsystem.components import (
    DSButton,
    DSCircle,
    DSDialog,
    DSDialogAction,
    DSDialogActionRole,
    DSDialogModel,
    DSLabel,
    DSTextInput,
)
from mc_designsystem.components.icons._icon_label import DSIconLabel
from mc_designsystem.tokens import DSIcon, DSPalette, DSStatusType
from tests.mocks import TriggerRecorderMock
from tests.support.dialogs import on_modal

MODEL = DSDialogModel("Remover planilha?", "Os dados não são apagados.")
PRIMARY = DSDialogActionRole.PRIMARY
SECONDARY = DSDialogActionRole.SECONDARY
DESTRUCTIVE = DSDialogActionRole.DESTRUCTIVE
CANCEL = DSDialogActionRole.CANCEL


@pytest.fixture
def make_dialog(qtbot):
    built = []

    def build(title="Título", **kwargs):
        dialog = DSDialog(title=title, **kwargs)
        qtbot.addWidget(dialog)
        built.append(dialog)
        return dialog

    yield build
    for dialog in built:
        dialog.close()


@pytest.fixture
def labels():
    def collect(dialog):
        return [label.text() for label in dialog.findChildren(DSLabel)]

    return collect


def click(dialog, text):
    next(b for b in dialog.buttons if b.text() == text).click()


def form_with(*fields):
    form = QWidget()
    stack = QVBoxLayout(form)
    for field in fields:
        stack.addWidget(field)
    return form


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
        # When
        dialog = make_dialog(actions=[DSDialogAction("OK", PRIMARY, default=True)])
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
        # When
        dialog = make_dialog(actions=[DSDialogAction("Salvar", PRIMARY)])
        # Then
        assert dialog.buttons[0].palette == DSPalette()

    def test_destructive_button_is_an_outline_in_the_error_color(self, make_dialog):
        # Given
        error = DSStatusType.ERROR
        # When
        dialog = make_dialog(actions=[DSDialogAction("Remover", DESTRUCTIVE)])
        # Then
        button = dialog.buttons[0]
        palette = button.palette
        assert palette.surface_subtle == dialog.palette.surface
        assert palette.surface_hover == error.palette.tint
        assert palette.text == error.color
        assert palette.border == error.color
        state = button.visual_state()
        assert button._content_color(state) == error.color
        assert button._surface_colors(state)[1] == error.color

    def test_default_secondary_button_has_a_brand_border(self, make_dialog):
        # Given
        # When
        dialog = make_dialog(actions=[DSDialogAction("Cancelar", CANCEL, default=True)])
        # Then
        button = dialog.buttons[0]
        assert button.palette.border == dialog.palette.fill
        assert button._surface_colors(button.visual_state())[1] == dialog.palette.fill

    def test_default_secondary_button_still_paints_the_brand_border(self, make_dialog):
        # Given
        dialog = make_dialog(actions=[DSDialogAction("Cancelar", CANCEL, default=True)])
        button = dialog.buttons[0]
        image = QImage(button.size(), QImage.Format.Format_ARGB32)
        image.fill(Qt.GlobalColor.white)
        # When
        button.render(image)
        # Then
        assert image.pixelColor(0, button.height() // 2) == dialog.palette.fill
        assert image.pixelColor(button.width() // 2, 0) == dialog.palette.fill

    def test_non_default_secondary_button_keeps_the_light_border(self, make_dialog):
        # Given
        # When
        dialog = make_dialog(actions=[DSDialogAction("Cancelar", CANCEL)])
        # Then
        assert dialog.buttons[0].palette.border == dialog.palette.border

    def test_enabled_primary_stays_filled(self, make_dialog):
        # Given
        # When
        dialog = make_dialog(actions=[DSDialogAction("OK", PRIMARY, default=True)])
        # Then
        button = dialog.buttons[0]
        assert button.isEnabled()
        assert button._surface_colors(button.visual_state())[0] == dialog.palette.fill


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
        # When
        dialog = make_dialog(model=DSDialogModel("t", "m", status))
        # Then
        glyphs = [label.text() for label in dialog.findChildren(DSIconLabel)]
        assert glyphs == [icon.value]

    def test_status_circle_is_a_circle_holding_the_glyph(self, make_dialog):
        # When
        dialog = make_dialog(model=DSDialogModel("t", "m", DSStatusType.WARNING))
        # Then
        (circle,) = dialog.findChildren(DSCircle)
        assert circle.diameter == 32
        assert circle.color == DSStatusType.WARNING.palette.tint
        assert circle.content.parent() is circle

    def test_status_none_has_no_icon(self, make_dialog):
        # When
        dialog = make_dialog(model=DSDialogModel("t", "m", None))
        # Then
        assert dialog.findChildren(DSIconLabel) == []
        assert dialog.findChildren(DSCircle) == []

    def test_custom_icon_replaces_the_status_icon(self, make_dialog):
        # When
        dialog = make_dialog(model=DSDialogModel("t", "m", icon=DSIcon.ALERT_CIRCLE))
        # Then
        glyphs = [label.text() for label in dialog.findChildren(DSIconLabel)]
        assert glyphs == [DSIcon.ALERT_CIRCLE.value]

    def test_detail_paragraph_is_shown(self, make_dialog, labels):
        # When
        dialog = make_dialog(model=DSDialogModel("t", "m", detail="d"))
        # Then
        assert labels(dialog) == ["t", "m", "d"]

    def test_without_detail_there_is_a_single_paragraph(self, make_dialog, labels):
        # When
        dialog = make_dialog(model=DSDialogModel("t", "m"))
        # Then
        assert labels(dialog) == ["t", "m"]

    def test_without_model_there_is_no_header(self, make_dialog, labels):
        # When
        dialog = make_dialog()
        # Then
        assert dialog.model is None
        assert labels(dialog) == []

    def test_header_texts_wrap_inside_the_dialog_width(self, make_dialog):
        # Given
        short = make_dialog(model=DSDialogModel("t", "m"))
        # When
        long = make_dialog(model=DSDialogModel("t", "mensagem muito longa " * 12))
        # Then
        assert long.width() == 400
        assert long.height() > short.height()


class TestDSDialogContentAndActions:
    def test_content_is_shown_as_it_is(self, make_dialog):
        # Given
        widget = QWidget()
        # When
        dialog = make_dialog(content=widget)
        # Then
        assert dialog.content is widget
        assert widget.parent() is dialog

    def test_content_is_placed_between_the_header_and_the_buttons(self, make_dialog):
        # Given
        widget = QWidget()
        widget.setFixedHeight(40)
        dialog = make_dialog(
            model=MODEL, content=widget, actions=[DSDialogAction("OK", PRIMARY)]
        )
        # When
        dialog.show()
        header_bottom = dialog.findChildren(DSLabel)[-1].geometry().bottom()
        # Then
        assert widget.y() > header_bottom
        assert (
            widget.geometry().bottom()
            < dialog.buttons[0].mapTo(dialog, dialog.buttons[0].rect().topLeft()).y()
        )

    def test_actions_keep_order_roles_and_default(self, make_dialog):
        # Given
        actions = [
            DSDialogAction("A", PRIMARY, default=True),
            DSDialogAction("B", SECONDARY),
            DSDialogAction("C", CANCEL),
        ]
        # When
        dialog = make_dialog(actions=actions)
        # Then
        assert list(dialog.actions) == actions
        assert [b.text() for b in dialog.buttons] == ["A", "B", "C"]
        assert [b.isDefault() for b in dialog.buttons] == [True, False, False]

    def test_actions_reject_more_than_one_default(self):
        # Given
        actions = [
            DSDialogAction("A", PRIMARY, default=True),
            DSDialogAction("B", CANCEL, default=True),
        ]
        # When / Then
        with pytest.raises(ValueError):
            DSDialog(title="t", actions=actions)

    def test_buttons_are_right_aligned_in_the_given_order(self, make_dialog):
        # Given
        dialog = make_dialog(actions=[DSDialogAction("A"), DSDialogAction("B", CANCEL)])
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
        dialog = make_dialog(actions=[DSDialogAction("OK", PRIMARY, default=True)])
        # When
        QTest.keyClick(dialog, Qt.Key.Key_Escape)
        # Then
        assert dialog.chosen is None
        assert dialog.result() == 0

    def test_enter_triggers_the_default_action(self, make_dialog):
        # Given
        ok = DSDialogAction("OK", PRIMARY, default=True)
        dialog = make_dialog(actions=[DSDialogAction("Outra", SECONDARY), ok])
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
        trigger = TriggerRecorderMock()
        dialog = make_dialog(
            actions=[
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
        dialog = make_dialog(actions=[DSDialogAction("OK", PRIMARY, default=True)])
        on_modal(lambda d: d.close())
        # When
        result = dialog.exec()
        # Then
        assert result is None

    def test_choosing_an_action_returns_it_from_exec(self, make_dialog):
        # Given
        ok = DSDialogAction("OK", PRIMARY, default=True)
        dialog = make_dialog(actions=[ok])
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

    def test_window_title_is_the_title(self, make_dialog):
        # When
        dialog = make_dialog("Conectar com planilha")
        # Then
        assert dialog.windowTitle() == "Conectar com planilha"


class TestDSDialogWidth:
    def test_width_is_applied(self, make_dialog):
        # When
        dialog = make_dialog(width=460)
        # Then
        assert dialog.width() == 460
        assert dialog.minimumWidth() == dialog.maximumWidth() == 460


class TestDSDialogActionPalette:
    def test_action_palette_replaces_the_role_palette(self, make_dialog):
        # Given
        custom = DSPalette(text=DSStatusType.WARNING.color)
        # When
        dialog = make_dialog(
            actions=[DSDialogAction("Remover", DESTRUCTIVE, palette=custom)]
        )
        # Then
        assert dialog.buttons[0].palette == custom


@pytest.fixture
def form(make_dialog):
    def build(trigger=None):
        link = DSTextInput(label="Link", text="x")
        name = DSTextInput(label="Nome")
        dialog = make_dialog(
            "Conectar com planilha",
            content=form_with(link, name),
            actions=[
                DSDialogAction("Conectar", PRIMARY, default=True, on_trigger=trigger),
                DSDialogAction("Cancelar", CANCEL),
            ],
        )
        dialog.link, dialog.name = link, name
        return dialog

    return build


class TestDSDialogTrigger:
    def test_trigger_true_closes_the_dialog_with_the_action(self, form):
        # Given
        dialog = form(TriggerRecorderMock(True))
        on_modal(lambda d: click(d, "Conectar"))
        # When
        result = dialog.exec()
        # Then
        assert result is dialog.actions[0]
        assert dialog.result() == 1

    def test_trigger_false_keeps_the_dialog_open(self, form):
        # Given
        trigger = TriggerRecorderMock(False)
        dialog = form(trigger)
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
        trigger = TriggerRecorderMock(on_call=lambda d: seen.append(d.link.text))
        dialog = form(trigger)
        on_modal(lambda d: click(d, "Conectar"))
        # When
        dialog.exec()
        # Then
        assert trigger.calls == [dialog]
        assert seen == ["x"]

    def test_action_without_trigger_closes(self, form):
        # Given
        dialog = form()
        on_modal(lambda d: click(d, "Conectar"))
        # When
        result = dialog.exec()
        # Then
        assert result is dialog.actions[0]

    def test_enter_on_the_default_action_runs_its_trigger(self, form):
        # Given
        trigger = TriggerRecorderMock(True)
        dialog = form(trigger)
        on_modal(lambda d: QTest.keyClick(d, Qt.Key.Key_Return))
        # When
        result = dialog.exec()
        # Then
        assert trigger.calls == [dialog]
        assert result is dialog.actions[0]

    def test_enter_with_a_false_trigger_keeps_the_dialog_open(self, form):
        # Given
        trigger = TriggerRecorderMock(False)
        dialog = form(trigger)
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


class TestDSDialogGrowingContent:
    def test_consumer_error_grows_the_dialog_and_the_buttons_follow(self, form, qtbot):
        # Given
        dialog = form()
        dialog.show()
        height = dialog.height()
        # When
        dialog.link.set_status(DSStatusType.ERROR, "Link inválido")
        qtbot.waitUntil(lambda: dialog.height() > height)
        # Then
        message = dialog.link._message
        assert dialog.height() > height
        assert message.mapTo(dialog, message.rect().bottomLeft()).y() <= (
            dialog.name.mapTo(dialog, dialog.name.rect().topLeft()).y()
        )
        assert dialog.name.mapTo(dialog, dialog.name.rect().bottomLeft()).y() < (
            dialog.buttons[0].mapTo(dialog, dialog.buttons[0].rect().topLeft()).y()
        )

    def test_clearing_the_consumer_error_shrinks_the_dialog_back(self, form, qtbot):
        # Given
        dialog = form()
        dialog.show()
        height = dialog.height()
        dialog.link.set_status(DSStatusType.ERROR, "Link inválido")
        qtbot.waitUntil(lambda: dialog.height() > height)
        # When
        dialog.link.set_status(None)
        qtbot.waitUntil(lambda: dialog.height() == height)
        # Then
        assert dialog.height() == height

    def test_trigger_validation_error_keeps_the_dialog_fitting(self, form, qtbot):
        # Given
        def reject_link(dialog):
            dialog.link.set_status(DSStatusType.ERROR, "Link inválido")
            return False

        dialog = form(reject_link)
        dialog.show()
        height = dialog.height()
        # When
        click(dialog, "Conectar")
        qtbot.waitUntil(lambda: dialog.height() > height)
        # Then
        assert dialog.isVisible()
        assert dialog.buttons[0].mapTo(
            dialog, dialog.buttons[0].rect().bottomLeft()
        ).y() < (dialog.height())


class TestDSDialogTestSupport:
    def test_shown_dialog_in_a_reference_cycle_survives_until_teardown(self, form):
        """Um trigger que guarda o diálogo fecha um ciclo de referências; sem dono, o GC
        apagava o diálogo visível no meio de um paintEvent e derrubava o processo."""

        # Given
        def open_dialog():
            dialog = form(TriggerRecorderMock(False))
            dialog.show()
            click(dialog, "Conectar")
            return weakref.ref(dialog)

        ref = open_dialog()
        # When
        gc.collect()
        QApplication.processEvents()
        # Then
        assert ref() is not None
        assert ref().isVisible()


class TestDialogIdentifier:
    def test_identifier_names_header_texts_and_actions(self, add):
        # When
        dialog = add(
            DSDialog(
                title="Delete",
                model=DSDialogModel("Delete?", "Gone.", detail="Really."),
                actions=[
                    DSDialogAction("Delete", DSDialogActionRole.DESTRUCTIVE),
                    DSDialogAction("Cancel", DSDialogActionRole.CANCEL),
                ],
                identifier="confirm",
            )
        )
        # Then
        assert dialog.objectName() == "confirm"
        assert dialog.findChild(DSLabel, "confirm.title").text() == "Delete?"
        assert dialog.findChild(DSLabel, "confirm.message").text() == "Gone."
        assert dialog.findChild(DSLabel, "confirm.detail").text() == "Really."
        assert dialog.findChild(DSButton, "confirm.action.destructive") is not None
        assert dialog.findChild(DSButton, "confirm.action.cancel") is not None

    def test_action_key_wins_over_the_role_name(self, add):
        # When
        dialog = add(
            DSDialog(
                title="T",
                actions=[
                    DSDialogAction("Save", DSDialogActionRole.PRIMARY, key="save")
                ],
                identifier="form",
            )
        )
        # Then
        assert dialog.findChild(DSButton, "form.action.save") is not None
        assert dialog.findChild(DSButton, "form.action.primary") is None

    def test_named_action_click_chooses_it(self, add):
        # Given
        save = DSDialogAction("Save", DSDialogActionRole.PRIMARY, key="save")
        dialog = add(DSDialog(title="T", actions=[save], identifier="form"))
        # When
        dialog.findChild(DSButton, "form.action.save").click()
        # Then
        assert dialog.chosen is save

    def test_duplicate_roles_without_key_raise(self, add):
        # Given
        actions = [
            DSDialogAction("A", DSDialogActionRole.SECONDARY),
            DSDialogAction("B", DSDialogActionRole.SECONDARY),
        ]
        # When / Then
        with pytest.raises(ValueError):
            add(DSDialog(title="T", actions=actions, identifier="form"))

    def test_duplicate_roles_with_keys_are_named(self, add):
        # Given
        actions = [
            DSDialogAction("A", DSDialogActionRole.SECONDARY, key="first"),
            DSDialogAction("B", DSDialogActionRole.SECONDARY, key="second"),
        ]
        # When
        dialog = add(DSDialog(title="T", actions=actions, identifier="form"))
        # Then
        assert dialog.findChild(DSButton, "form.action.first").text() == "A"
        assert dialog.findChild(DSButton, "form.action.second").text() == "B"

    def test_set_identifier_none_clears_the_parts(self, add):
        # Given
        dialog = add(
            DSDialog(
                title="T",
                model=DSDialogModel("Delete?", "Gone."),
                actions=[DSDialogAction("OK")],
                identifier="form",
            )
        )
        # When
        dialog.set_identifier(None)
        # Then
        assert dialog.findChild(DSLabel, "form.title") is None
        assert dialog.findChild(DSButton, "form.action.primary") is None
