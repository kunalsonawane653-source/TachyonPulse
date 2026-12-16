import asyncio
import time
from concurrent.futures import ThreadPoolExecutor

from tachyonpulse.async_profiler import AsyncProfiler
from tachyonpulse.collector import EventCollector
from tachyonpulse.thread_profiler import ThreadProfiler


async def async_task():
    await asyncio.sleep(0.1)


def sync_task():
    time.sleep(0.1)


async def main():
    collector = EventCollector()

    async_profiler = AsyncProfiler(collector)
    thread_profiler = ThreadProfiler(collector)

    async with async_profiler.profile("async-task"):
        await async_task()

    with ThreadPoolExecutor() as executor:
        await asyncio.get_running_loop().run_in_executor(
            executor,
            thread_profiler.profile_call,
            "thread-task",
            sync_task,
        )

    for event in collector.get_events():
        print(event)


if __name__ == "__main__":
    asyncio.run(main())