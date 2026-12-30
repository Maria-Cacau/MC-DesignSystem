"""Scenarios of docs_site/story_code.py:

- The code shown for a variation draws the same image as its story
- The code shown for a moving variation draws the same recording as its story
- What the interaction of a story changes is in the code
- A state that comes from the mouse or the keyboard has no code
- Sizes that only frame the image stay out, and the ones that cut the content stay in
- Only what is used again gets a name
- The story module is left as it was
"""

import shutil
from dataclasses import replace

import pytest

from docs_site.example import with_imports
from docs_site.motion import frames
from docs_site.story_code import story_code
from tests.stories.registry import MOTION, REGISTRY
from tests.support import images
from tests.support.snapshot import SnapshotHost
from tests.support.story import DSStoryState, component_slug

_FROM_INPUT = (DSStoryState.HOVER, DSStoryState.FOCUS, DSStoryState.PRESSED)
_WITH_CODE = [story for story in REGISTRY if story.state not in _FROM_INPUT]
_MOVING_WITH_CODE = [story for story in MOTION if story.state not in _FROM_INPUT]


def _story(story_id):
    return next(story for story in REGISTRY if story.id == story_id)


def _draw(qtbot, story):
    host = SnapshotHost()
    qtbot.addWidget(host)
    widget = host.mount(story)
    if story.interact:
        story.interact(widget)
    return host.grab_png(), (widget.width(), widget.height())


def _run(code, component):
    scope = {}
    exec(with_imports(code), scope)
    return scope.get(component_slug(component).removeprefix("ds_"), scope.get("area"))


def _with_code(story, code, size, **changes):
    """The story, built by `code` in the size of the original widget."""

    def build():
        widget = _run(code, story.component)
        widget.setFixedSize(*size)
        return widget

    return replace(story, build=build, **changes)


class TestStoryCode:
    @pytest.mark.parametrize("story", _WITH_CODE, ids=lambda story: story.id)
    def test_the_code_draws_the_same_image_as_the_story(
        self, qtbot, story, tmp_path, monkeypatch
    ):
        # Given
        shutil.copy(images._FIXTURES / "logo-icone.png", tmp_path / "foto.png")
        shutil.copy(images._FIXTURES / "loading.gif", tmp_path / "animacao.gif")
        monkeypatch.chdir(tmp_path)
        code = story_code(story)
        expected, size = _draw(qtbot, story)

        # The submit of the form only sets the error, which the code already sets.
        interact = None if story.state is DSStoryState.ERROR else story.interact
        # When
        drawn, _ = _draw(qtbot, _with_code(story, code, size, interact=interact))
        # Then
        assert drawn == expected

    @pytest.mark.parametrize("story", _MOVING_WITH_CODE, ids=lambda story: story.id)
    def test_the_code_draws_the_same_recording_as_the_moving_story(
        self, qtbot, story, tmp_path, monkeypatch
    ):
        # Given
        shutil.copy(images._FIXTURES / "loading.gif", tmp_path / "animacao.gif")
        monkeypatch.chdir(tmp_path)
        _, size = _draw(qtbot, story)
        # When
        drawn = frames(_with_code(story, story_code(story), size))
        # Then
        assert drawn == frames(story)

    def test_what_the_interaction_changes_is_in_the_code(self, qapp):
        # When / Then
        assert "text_input.set_status(" in story_code(
            _story("ds_dialog/formulario-error")
        )

    def test_a_state_from_the_mouse_has_no_code(self, qapp):
        # When / Then
        assert story_code(_story("ds_button/primary-hover")) is None

    def test_a_size_that_only_frames_the_image_stays_out(self, qapp):
        # When / Then
        assert "setFixed" not in story_code(_story("ds_status_bar/no-dot-default"))

    def test_a_size_that_cuts_the_content_stays_in(self, qapp):
        # When
        code = story_code(_story("ds_button/primary-elided-text-default"))
        # Then
        assert code.endswith("button.setFixedWidth(120)")

    def test_only_what_is_used_again_gets_a_name(self, qapp):
        # When / Then
        assert story_code(_story("ds_container/soft-default")) == (
            "container = DSContainer(style=DSContainerStyle.SOFT)\n"
            "layout = QVBoxLayout(container)\n"
            'layout.addWidget(DSLabel("Resumo do pedido"))'
        )

    def test_the_story_module_is_left_as_it_was(self, qapp):
        # Given
        story = _story("ds_button/primary-default")
        before = dict(story.build.__globals__)
        # When
        story_code(story)
        # Then
        assert story.build.__globals__ == before
