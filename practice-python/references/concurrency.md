# Python concurrency

Grounded on 2026-12-12.

Read this when the task adds threads, async tasks, shared state, locks, channels, or cancellation.

Python concurrency has three lanes: `threading` shares memory under the GIL except on free-threaded builds, `asyncio` runs one event loop per thread with cooperative awaits, and `multiprocessing` plus subinterpreters isolate memory and copy values across. Blocking the event loop stalls every task on it, and sharing mutable state across threads or interpreters needs an explicit channel. Pick the lane that matches CPU, IO, or isolation needs before adding primitives <https://docs.python.org/3/library/threading.html> <https://docs.python.org/3/library/asyncio-dev.html> <https://docs.python.org/3/library/concurrent.interpreters.html>.

| Hazard | Unsafe form | Safe form and detector |
| --- | --- | --- |
| CPU-bound threads that never speed up | `threading.Thread` pool over pure-Python number crunching <https://docs.python.org/3/library/threading.html> | `ProcessPoolExecutor`, `multiprocessing.Pool`, or `InterpreterPoolExecutor`; on a free-threaded build confirm `sys._is_gil_enabled()` is false before relying on threads <https://docs.python.org/3/howto/free-threading-python.html> |
| Blocking the event loop | `time.sleep(1)`, `requests.get(url)`, or `open(path).read()` inside `async def` <https://docs.python.org/3/library/asyncio-dev.html> | `await asyncio.to_thread(blocking_io)` or `loop.run_in_executor(pool, fn)`; `ruff` flags these as `ASYNC251`, `ASYNC210`, `ASYNC230` <https://docs.astral.sh/ruff/rules/> |
| Fire-and-forget task with no reference | Bare `asyncio.create_task(coro())` with no variable <https://docs.python.org/3/library/asyncio-task.html> | `async with asyncio.TaskGroup() as tg: tg.create_task(coro())`, or keep a set plus `add_done_callback(set.discard)`; `ruff` flags dangling tasks as `RUF006` <https://docs.astral.sh/ruff/rules/> |
| Cross-thread queue misuse | Passing `asyncio.Queue` to another thread <https://docs.python.org/3/library/asyncio-queue.html> | `queue.Queue` for threads, `loop.call_soon_threadsafe(cb)` for loop calls, `asyncio.run_coroutine_threadsafe(coro, loop)` from other threads <https://docs.python.org/3/library/asyncio-dev.html> |
| Unbounded async queue growth | `asyncio.Queue()` with default infinite `maxsize` and no shutdown <https://docs.python.org/3/library/asyncio-queue.html> | `asyncio.Queue(maxsize=N)` with `await put`, `task_done` plus `join`, and `shutdown()` on teardown (added in 3.13) |
| Swallowed cancellation | `except CancelledError: pass` without re-raise <https://docs.python.org/3/library/asyncio-task.html> | `try/finally` for cleanup, then re-raise `CancelledError`; the asyncio docs say suppressing it is actively discouraged, and if it must be suppressed, also call `task.uncancel()`; prefer `async with asyncio.timeout(t)` over manual cancel |
| Shared iterator across threads | Two threads calling `next(it)` on one iterator <https://docs.python.org/3/howto/free-threading-python.html> | One iterator per thread or a `threading.Lock` around `next`; duplicate or missing items mean the sharing is wrong |

```python
import asyncio

async def main() -> None:
    async with asyncio.TaskGroup() as tg:
        tg.create_task(asyncio.sleep(0, result="a"))
        tg.create_task(asyncio.sleep(0, result="b"))
```

```python
import asyncio

def blocking_parse(blob: bytes) -> int:
    return len(blob)

async def main() -> None:
    blob = b"hello"
    result = await asyncio.to_thread(blocking_parse, blob)
```

## Sources

- GIL, threads, and free-threaded behavior: <https://docs.python.org/3/library/threading.html> <https://docs.python.org/3/howto/free-threading-python.html>
- Blocking code and cross-thread calls: <https://docs.python.org/3/library/asyncio-dev.html>
- Task references, groups, and cancellation: <https://docs.python.org/3/library/asyncio-task.html>
- Queue thread safety, `maxsize`, and `shutdown`: <https://docs.python.org/3/library/asyncio-queue.html>
- Interpreter isolation and queue sharing: <https://docs.python.org/3/library/concurrent.interpreters.html>
- Rule codes `RUF006`, `ASYNC210`, `ASYNC230`, `ASYNC251`: <https://docs.astral.sh/ruff/rules/>
