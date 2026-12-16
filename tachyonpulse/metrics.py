import math
from statistics import mean


def percentile(values, percent):
    if not values:
        return 0.0

    ordered = sorted(values)

    if not 0 <= percent <= 100:
        raise ValueError("percent must be between 0 and 100")

    index = math.ceil((percent / 100) * len(ordered)) - 1
    return ordered[max(0, index)]


def summarize(durations_ms):
    if not durations_ms:
        return {
            "count": 0,
            "mean": 0,
            "p50": 0,
            "p95": 0,
            "p99": 0,
        }

    return {
        "count": len(durations_ms),
        "mean": mean(durations_ms),
        "p50": percentile(durations_ms, 50),
        "p95": percentile(durations_ms, 95),
        "p99": percentile(durations_ms, 99),
    }