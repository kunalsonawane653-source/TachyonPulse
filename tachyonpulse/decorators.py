from functools import wraps

from tachyonpulse.clock import now_ns
from tachyonpulse.collector import EventCollector
from tachyonpulse.models import ProfileEvent


def profile_async(name: str, collector: EventCollector):
    def decorator(function):
        @wraps(function)
        async def wrapper(*args, **kwargs):
            start = now_ns()
            success = False

            try:
                result = await function(*args, **kwargs)
                success = True
                return result
            finally:
                end = now_ns()
                collector.add(
                    ProfileEvent(
                        name=name,
                        kind="async",
                        start_ns=start,
                        end_ns=end,
                        duration_ns=end - start,
                        success=success,
                    )
                )

        return wrapper

    return decorator