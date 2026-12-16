from contextlib import asynccontextmanager

from tachyonpulse.clock import now_ns
from tachyonpulse.collector import EventCollector
from tachyonpulse.models import ProfileEvent


class AsyncProfiler:
    def __init__(self, collector: EventCollector):
        self.collector = collector

    @asynccontextmanager
    async def profile(self, name: str):
        start = now_ns()
        success = False

        try:
            yield
            success = True
        finally:
            end = now_ns()

            self.collector.add(
                ProfileEvent(
                    name=name,
                    kind="async",
                    start_ns=start,
                    end_ns=end,
                    duration_ns=end - start,
                    success=success,
                )
            )