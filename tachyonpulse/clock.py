import time


def now_ns() -> int:
    """Return high-resolution monotonic time."""
    return time.perf_counter_ns()


def elapsed_ns(start_ns: int, end_ns: int) -> int:
    return max(0, end_ns - start_ns)


def elapsed_ms(start_ns: int, end_ns: int) -> float:
    return elapsed_ns(start_ns, end_ns) / 1_000_000