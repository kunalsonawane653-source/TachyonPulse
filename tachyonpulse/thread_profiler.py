from tachyonpulse.clock import now_ns
from tachyonpulse.collector import EventCollector
from tachyonpulse.models import ProfileEvent


class ThreadProfiler:
    def __init__(self, collector: EventCollector):
        self.collector = collector

    def profile_call(self, name, function, *args, **kwargs):
        start = now_ns()
        success = False

        try:
            result = function(*args, **kwargs)
            success = True
            return result
        finally:
            end = now_ns()

            self.collector.add(
                ProfileEvent(
                    name=name,
                    kind="thread",
                    start_ns=start,
                    end_ns=end,
                    duration_ns=end - start,
                    success=success,
                )
            )