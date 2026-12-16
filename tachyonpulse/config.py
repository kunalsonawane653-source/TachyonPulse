from dataclasses import dataclass


@dataclass
class ProfilerConfig:
    enabled: bool = True
    max_events: int = 10000
    sample_rate: float = 1.0

    def __post_init__(self):
        if self.max_events <= 0:
            raise ValueError("max_events must be positive")

        if not 0 < self.sample_rate <= 1:
            raise ValueError("sample_rate must be between 0 and 1")