import pytest

from tachyonpulse.async_profiler import AsyncProfiler
from tachyonpulse.collector import EventCollector


@pytest.mark.asyncio
async def test_async_profile_records_event():
    collector = EventCollector()
    profiler = AsyncProfiler(collector)

    async with profiler.profile("sample-task"):
        pass

    events = collector.get_events()

    assert len(events) == 1
    assert events[0].name == "sample-task"
    assert events[0].kind == "async"
    assert events[0].success is True


@pytest.mark.asyncio
async def test_async_profile_records_failure():
    collector = EventCollector()
    profiler = AsyncProfiler(collector)

    with pytest.raises(ValueError):
        async with profiler.profile("failed-task"):
            raise ValueError("test")

    assert len(collector.get_events()) == 1
    assert collector.get_events()[0].success is False