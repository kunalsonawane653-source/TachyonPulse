from collections import deque
from threading import Lock

from tachyonpulse.models import ProfileEvent


class EventCollector:
    def __init__(self, max_events: int = 10000):
        if max_events <= 0:
            raise ValueError("max_events must be positive")

        self._events = deque(maxlen=max_events)
        self._lock = Lock()

    def add(self, event: ProfileEvent) -> None:
        with self._lock:
            self._events.append(event)

    def get_events(self) -> list[ProfileEvent]:
        with self._lock:
            return list(self._events)

    def clear(self) -> None:
        with self._lock:
            self._events.clear()

    def __len__(self) -> int:
        with self._lock:
            return len(self._events)