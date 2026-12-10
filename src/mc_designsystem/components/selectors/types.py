from collections.abc import Hashable
from dataclasses import dataclass


@dataclass(frozen=True)
class DSSelectorOption:
    key:     Hashable
    text:    str
    enabled: bool = True
