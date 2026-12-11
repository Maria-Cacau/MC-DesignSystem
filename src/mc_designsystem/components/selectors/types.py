from collections.abc import Hashable
from dataclasses import dataclass, field


@dataclass(frozen=True)
class DSSelectorOption:
    key:     Hashable
    text:    str
    enabled: bool = True


@dataclass(frozen=True)
class DSSegmentedOption:
    key:     Hashable
    text:    str = field(compare=False)
    enabled: bool = field(default=True, compare=False)
