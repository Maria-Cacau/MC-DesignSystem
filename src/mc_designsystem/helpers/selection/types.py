from collections.abc import Hashable
from typing import Protocol


class DSSelectableOption(Protocol):
    key:     Hashable
    text:    str
    enabled: bool
