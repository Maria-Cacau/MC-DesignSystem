"""Scenarios of DSReadOnly (helpers/read_only/read_only.py):

- Host starts editable
- Each change reads back and runs the hook once, already with the new state
- Setting the same state runs no hook
- State is kept per instance
"""

import pytest

from tests.mocks import ReadOnlyHostSpy


@pytest.fixture
def host(add):
    return add(ReadOnlyHostSpy())


class TestReadOnlyMixin:
    def test_host_starts_editable(self, host):
        # When / Then
        assert host.read_only is False
        assert host.seen == []

    def test_each_change_runs_the_hook_with_the_new_state(self, host):
        # When
        host.set_read_only(True)
        # Then
        assert host.read_only is True
        # When
        host.set_read_only(False)
        # Then
        assert host.read_only is False
        assert host.seen == [True, False]

    @pytest.mark.parametrize("state", [True, False])
    def test_setting_the_same_state_runs_no_hook(self, host, state):
        # Given
        host.set_read_only(state)
        host.seen.clear()
        # When
        host.set_read_only(state)
        # Then
        assert host.seen == []

    def test_state_is_kept_per_instance(self, host, add):
        # Given
        other = add(ReadOnlyHostSpy())
        # When
        host.set_read_only(True)
        # Then
        assert other.read_only is False
