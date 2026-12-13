"""Scenarios of the snapshot coverage (every OS, no rendering):

- Every public widget has at least one story
- Every declared state has a story, a moving story or a pending entry
- A pending entry never has a story
- Story ids are unique
- Every baseline belongs to a story, whatever the case of its extension
- Missing baselines are listed by id
- Story id joins slug, variant and state
- Component slug is snake case with the ds prefix
"""

import inspect

import pytest
from PyQt6.QtWidgets import QWidget

from mc_designsystem import components
from mc_designsystem.components import (
    DSButton,
    DSInputBase,
    DSScrollBar,
    DSStatCard,
)
from tests.stories.registry import MODULES, MOTION, PENDING, REGISTRY
from tests.support.snapshot import SNAPSHOTS, missing_ids
from tests.support.story import DSStory, DSStoryState, component_slug

NON_VISUAL = {DSInputBase, DSScrollBar}


def _public_widgets() -> set[type]:
    return {
        value
        for name, value in vars(components).items()
        if inspect.isclass(value)
        and issubclass(value, QWidget)
        and not name.startswith("_")
    }


class TestSnapshotCoverage:
    def test_every_public_widget_has_a_story(self):
        # Given
        covered = {story.component for story in REGISTRY}

        # When
        uncovered = _public_widgets() - NON_VISUAL - covered

        # Then
        assert not uncovered, sorted(c.__name__ for c in uncovered)

    @pytest.mark.parametrize("module", MODULES, ids=lambda m: m.COMPONENT.__name__)
    def test_every_declared_state_has_a_story_or_a_pending_entry(self, module):
        # Given
        moving = getattr(module, "MOTION", [])
        with_story = {s.state for s in (*module.STORIES, *moving)}
        pending = {p.state for p in module.PENDING}

        # When
        unmet = module.DECLARED_STATES - with_story - pending

        # Then
        assert not unmet, sorted(state.value for state in unmet)

    def test_pending_entries_have_no_story(self):
        # Given
        story_ids = {story.id for story in (*REGISTRY, *MOTION)}

        # When
        both = [item.id for item in PENDING if item.id in story_ids]

        # Then
        assert not both

    def test_story_ids_are_unique(self):
        # Given
        ids = [story.id for story in REGISTRY]

        # When
        duplicated = {story_id for story_id in ids if ids.count(story_id) > 1}

        # Then
        assert not duplicated

    def test_every_baseline_belongs_to_a_story_whatever_the_case_of_its_extension(self):
        # Given
        known = {f"{story.id}.png" for story in REGISTRY}

        # When
        orphans = [
            path.relative_to(SNAPSHOTS).as_posix()
            for path in SNAPSHOTS.rglob("*")
            if path.suffix.lower() == ".png"
            and path.relative_to(SNAPSHOTS).as_posix() not in known
        ]

        # Then
        assert not orphans

    def test_missing_baselines_are_listed_by_id(self, tmp_path, monkeypatch):
        # Given
        monkeypatch.setattr("tests.support.snapshot.SNAPSHOTS", tmp_path)
        (tmp_path / "ds_button").mkdir()
        (tmp_path / "ds_button" / "primary-default.png").write_bytes(b"")

        # When
        missing = missing_ids(["ds_button/primary-default", "ds_button/primary-hover"])

        # Then
        assert missing == ["ds_button/primary-hover"]

    def test_story_id_joins_slug_variant_and_state(self):
        # Given
        story = DSStory(
            DSButton, "primary", DSStoryState.HOVER, lambda: None, size=None
        )

        # When
        story_id = story.id

        # Then
        assert story_id == "ds_button/primary-hover"

    def test_component_slug_is_snake_case_with_ds_prefix(self):
        # Given
        component = DSStatCard

        # When
        slug = component_slug(component)

        # Then
        assert slug == "ds_stat_card"
