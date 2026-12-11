from collections.abc import Hashable
from typing import Protocol


class SelectableOption(Protocol):
    key:     Hashable
    text:    str
    enabled: bool
