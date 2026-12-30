"""Scenarios of DSNoticeLink (components/feedback/types.py):

- Keeps the key and the text
- Equality and hash use only the key
- Is immutable

Left out: how the notice shows and emits it, in test_notice.py.
"""

from dataclasses import FrozenInstanceError

import pytest

from mc_designsystem.components import DSNoticeLink


class TestNoticeLink:
    def test_keeps_the_key_and_the_text(self):
        # Given
        key = ("field", 10)
        # When
        link = DSNoticeLink(key, "Telefone")
        # Then
        assert link.key is key
        assert link.text == "Telefone"

    def test_links_with_the_same_key_and_other_text_are_equal(self):
        # Given
        first = DSNoticeLink("phone", "Telefone")
        second = DSNoticeLink("phone", "Celular")
        # When / Then
        assert first == second
        assert hash(first) == hash(second)

    def test_links_with_other_keys_and_the_same_text_differ(self):
        # When / Then
        assert DSNoticeLink("phone", "Telefone") != DSNoticeLink("cell", "Telefone")

    @pytest.mark.parametrize("field", ["key", "text"])
    def test_is_immutable(self, field):
        # Given
        link = DSNoticeLink("phone", "Telefone")
        # When / Then
        with pytest.raises(FrozenInstanceError):
            setattr(link, field, "other")
