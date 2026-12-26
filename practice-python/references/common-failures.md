# Python common failures

Grounded on 2026-12-12.

Read this when a build, test, or run fails and the cause is not yet known. In a `uv` project, prefix each `python`, `pytest`, `ruff`, and `ty` command below with `uv run`; a bare command resolves outside the synced `.venv` unless that environment is active.

| Symptom | Cause | Fix and confirm |
| --- | --- | --- |
| `uv sync --locked` fails with a stale lockfile error | `pyproject.toml` changed after the last `uv lock` <https://docs.astral.sh/uv/concepts/projects/sync/> | Run `uv lock`, then `timeout 180 uv sync --locked`; confirm `uv lock --check` exits zero. |
| `ModuleNotFoundError: No module named 'distutils'` while building an old pin | Old `setuptools` or old `numpy` predates Python 3.12 removal <https://docs.astral.sh/uv/reference/troubleshooting/build-failures/> | Add a floor such as `numpy>1.19.5`, re-lock, and rebuild; confirm the build log no longer imports `distutils`. |
| `NameError` or pickling errors from `ProcessPoolExecutor` on Linux after moving to 3.14 | `forkserver` replaced `fork` as the default start method for `ProcessPoolExecutor` on Unix except macOS <https://docs.python.org/3/whatsnew/3.14.html> | Guard entry with `if __name__ == "__main__":`, pass `mp_context=multiprocessing.get_context("fork")` to the executor only where needed, and keep globals picklable; confirm with `python -m pytest` on the pool test. |
| `pytest` collects no tests in a new layout | Files do not match `test_*.py` or `*_test.py`, or `testpaths` points elsewhere <https://docs.pytest.org/en/stable/explanation/goodpractices.html> | Rename to `test_*.py`, set `testpaths`, and run `pytest --collect-only -q` to list what collection finds. |
| `ResourceWarning: unclosed file` under `python -X dev` | A file or socket was opened without `with` and left for the garbage collector <https://docs.python.org/3/library/devmode.html> | Wrap opens in `with open(...) as f:` and re-run with `python -X dev -X tracemalloc=5` to show the allocation line. |
| `RuntimeWarning: coroutine 'test' was never awaited` | The test called `test()` instead of `await test()` or `asyncio.create_task(test())` <https://docs.python.org/3/library/asyncio-dev.html> | Await the coroutine or schedule it, then re-run with `PYTHONASYNCIODEBUG=1` to surface the creation traceback. |
| `Task exception was never retrieved` after `asyncio.run` | A background task failed and nobody awaited it or read its exception <https://docs.python.org/3/library/asyncio-dev.html> | Keep the `Task` object, await it in a `TaskGroup`, and re-run with debug mode to print where the task was created. |
| `ty check --error-on-warning` exits 1 on warnings only | Warnings are promoted to failures by the flag <https://docs.astral.sh/ty/reference/cli/> | Run plain `ty check` to list them, fix each warning, then re-run with `--error-on-warning` to confirm zero. |

```sh
uv lock --check
python -X dev -m pytest -q
PYTHONASYNCIODEBUG=1 python -m pytest tests/test_async.py -q
```

## Sources

- Lock and sync behavior: <https://docs.astral.sh/uv/concepts/projects/sync/>
- Build failure text and `distutils` hint: <https://docs.astral.sh/uv/reference/troubleshooting/build-failures/>
- `forkserver` default on POSIX: <https://docs.python.org/3/whatsnew/3.14.html>
- Test discovery rules: <https://docs.pytest.org/en/stable/explanation/goodpractices.html>
- `ResourceWarning` and `-X dev`: <https://docs.python.org/3/library/devmode.html>
- Never-awaited coroutines and never-retrieved exceptions: <https://docs.python.org/3/library/asyncio-dev.html>
- `--error-on-warning` flag: <https://docs.astral.sh/ty/reference/cli/>
