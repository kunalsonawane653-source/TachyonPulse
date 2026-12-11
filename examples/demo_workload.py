import asyncio
import time
from concurrent.futures import ThreadPoolExecutor


async def async_task(task_id):
    start = time.perf_counter()
    await asyncio.sleep(0.02)
    return task_id, time.perf_counter() - start


def blocking_task(task_id):
    start = time.perf_counter()
    time.sleep(0.02)
    return task_id, time.perf_counter() - start


async def main():
    async_results = await asyncio.gather(
        *(async_task(i) for i in range(5))
    )

    loop = asyncio.get_running_loop()

    with ThreadPoolExecutor(max_workers=3) as executor:
        thread_results = await asyncio.gather(
            *[
                loop.run_in_executor(executor, blocking_task, i)
                for i in range(5)
            ]
        )

    print("TachyonPulse Demo Completed")
    print("Async tasks:", len(async_results))
    print("Thread tasks:", len(thread_results))


if __name__ == "__main__":
    asyncio.run(main())