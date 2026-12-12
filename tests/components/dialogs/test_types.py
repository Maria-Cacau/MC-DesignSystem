"""Scenarios of the dialog types (components/dialogs/types.py):

DSDialogActionRole
- Submits is true only for primary and destructive
- Cancels is true only for cancel

DSDialogAction
- Action defaults to a primary role without default or palette

DSDialogModel
- Model defaults to an error status without detail or icon

DSDialogField
- Field defaults to a required empty value without mask
"""

import pytest

from mc_designsystem.components import (
    DSDialogAction,
    DSDialogActionRole,
    DSDialogField,
    DSDialogModel,
)
from mc_designsystem.tokens import DSStatusType

SUBMITS = {
    DSDialogActionRole.PRIMARY: True,
    DSDialogActionRole.SECONDARY: False,
    DSDialogActionRole.DESTRUCTIVE: True,
    DSDialogActionRole.CANCEL: False,
}


class TestDSDialogActionRole:
    @pytest.mark.parametrize("role", list(DSDialogActionRole))
    def test_submits_is_true_only_for_primary_and_destructive(self, role):
        # Given
        expected = SUBMITS[role]
        # When
        result = role.submits
        # Then
        assert result is expected

    @pytest.mark.parametrize("role", list(DSDialogActionRole))
    def test_cancels_is_true_only_for_cancel(self, role):
        # Given
        expected = role is DSDialogActionRole.CANCEL
        # When
        result = role.cancels
        # Then
        assert result is expected


class TestDSDialogAction:
    def test_action_defaults_to_a_primary_role_without_default_or_palette(self):
        # When
        action = DSDialogAction("OK")
        # Then
        assert action.role is DSDialogActionRole.PRIMARY
        assert action.default is False
        assert action.palette is None


class TestDSDialogModel:
    def test_model_defaults_to_an_error_status_without_detail_or_icon(self):
        # When
        model = DSDialogModel("Título", "Mensagem")
        # Then
        assert model.status is DSStatusType.ERROR
        assert model.detail is None
        assert model.icon is None


class TestDSDialogField:
    def test_field_defaults_to_a_required_empty_value_without_mask(self):
        # When
        field = DSDialogField("nome", "Nome")
        # Then
        assert field.placeholder == ""
        assert field.required is True
        assert field.value == ""
        assert field.mask is None
