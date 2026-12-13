"""Scenarios of DSMaskable (helpers/masks/maskable.py):

- Only text input is maskable
"""

import pytest

from mc_designsystem.components import (
    DSAreaInput,
    DSDateInput,
    DSSelectInput,
)


class TestMaskable:
    @pytest.mark.parametrize(
        "build",
        [
            lambda: DSDateInput("d"),
            lambda: DSAreaInput("a"),
            lambda: DSSelectInput(label="s"),
        ],
        ids=["date", "area", "select"],
    )
    def test_only_text_input_is_maskable(self, qtbot, build):
        # Given
        widget = build()
        qtbot.addWidget(widget)
        # When / Then
        assert not hasattr(widget, "set_mask")
        assert not hasattr(widget, "mask_handler")
