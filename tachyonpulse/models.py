from dataclasses import dataclass
from typing import Literal


@dataclass
class ProfileEvent:
    name: str
    kind: Literal["async", "thread"]
    start_ns: int
    end_ns: int
    duration_ns: int
    success: bool = True

    @property
    def duration_ms(self) -> float:
        return self.duration_ns / 1_000_000