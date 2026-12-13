"""Scenarios of the story ids filter (support/snapshot.py, select_story_ids):

- Selects exactly the listed ids
- Ignores spaces and empty items
- Unknown id raises naming it
- Empty list raises
"""

import pytest

from tests.support.snapshot import select_story_ids

KNOWN = [
    "ds_button/primary-hover",
    "ds_button/primary-default",
    "ds_badge/neutral-default",
]


class TestSelectStoryIds:
    def test_selects_exactly_the_listed_ids(self):
        # Given / When
        selected = select_story_ids(
            KNOWN, "ds_button/primary-hover,ds_badge/neutral-default"
        )

        # Then
        assert selected == {"ds_button/primary-hover", "ds_badge/neutral-default"}

    def test_ignores_spaces_and_empty_items(self):
        # Given / When
        selected = select_story_ids(KNOWN, " ds_button/primary-hover , ,")

        # Then
        assert selected == {"ds_button/primary-hover"}

    def test_unknown_id_raises_naming_it(self):
        # Given / When / Then
        with pytest.raises(ValueError, match="ds_button/missing"):
            select_story_ids(KNOWN, "ds_button/primary-hover,ds_button/missing")

    @pytest.mark.parametrize("option", ["", ",", " , "])
    def test_empty_list_raises(self, option):
        # Given / When / Then
        with pytest.raises(ValueError, match="No snapshot id"):
            select_story_ids(KNOWN, option)
