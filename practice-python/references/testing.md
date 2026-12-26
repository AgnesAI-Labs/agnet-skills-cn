# Python testing

Grounded on 2026-12-12.

Read this when the task writes or repairs tests. In a `uv` project, prefix each command below with `uv run`, as in `uv run pytest -q`; a bare command resolves outside the synced `.venv` unless that environment is active.

| Tool | Exact command | Use it for |
| --- | --- | --- |
| `pytest` selection | `pytest tests/test_app.py::TestClass::test_method -q` <https://docs.pytest.org/en/stable/how-to/usage.html> | One test, one class, or one parametrized case such as `test_f[x1,y2]`. |
| `pytest` keyword and marker filter | `pytest -k "MyClass and not slow" -m "not slow" -q` <https://docs.pytest.org/en/stable/how-to/usage.html> <https://docs.pytest.org/en/stable/how-to/mark.html> | The subset that matches a name or a registered marker. |
| Slow-test triage | `pytest --durations=10 --durations-min=1.0 -q` <https://docs.pytest.org/en/stable/how-to/usage.html> | The ten slowest tests over one second. |
| Failure-first rerun | `pytest --lf -q` then `pytest --ff -q` <https://docs.pytest.org/en/stable/how-to/cache.html> | Only last failures, or failures first then the rest. |
| Strict markers | `addopts = ["--strict-markers"]` with a `markers` list <https://docs.pytest.org/en/stable/how-to/mark.html> | A typo such as `@pytest.mark.sloow` fails instead of silently doing nothing. |
| Coverage gate | `pytest --cov=myproj --cov-fail-under=90 tests/` <https://pypi.org/pypi/pytest-cov/json> | Fail the run when line coverage drops below the floor. |
| Parallel run | `pytest -n auto -q` <https://pypi.org/pypi/pytest-xdist/json> | Spread tests across CPUs; confirm shared fixtures are process safe first. |
| Async tests | `@pytest.mark.asyncio` on `async def test_...` <https://pypi.org/pypi/pytest-asyncio/json> | Awaiting async code inside the test body. |
| Property tests | `@given(st.lists(st.integers()))` from `hypothesis` <https://hypothesis.readthedocs.io/en/latest/stateful.html> | Random inputs plus shrinking to the smallest failing case. |
| Ghostwritten tests | `hypothesis write my_package.my_func` <https://hypothesis.readthedocs.io/en/latest/reference/integrations.html> | Property tests drafted from annotations and docstrings; review before keeping |

Test smells specific to this stack:

- `pytest.raises(ValueError)` with no `match` passes on the wrong error; add `match="..."` and keep one statement per block; `ruff` flags these as `PT011` and `PT012` <https://docs.astral.sh/ruff/rules/>.
- Patching `os.getcwd` when the code did `from os import getcwd`; patch where it is looked up such as `mymodule.getcwd` <https://docs.python.org/3/library/unittest.mock.html> <https://docs.pytest.org/en/stable/how-to/monkeypatch.html>.
- Hardcoded `/tmp/out` paths that collide on shared hosts; use the `tmp_path` fixture instead <https://docs.pytest.org/en/stable/explanation/goodpractices.html>.
- `print` debugging left in the test; use `assert` introspection output or `-vv` to see values <https://docs.pytest.org/en/stable/how-to/assert.html>.
- One `test_50.py`-style file with 50 cases in a loop; use `parametrize` so each case gets a node id and `--lf` can rerun one <https://docs.pytest.org/en/stable/how-to/cache.html>.

```python
import pytest

def share(part: float, total: float) -> float:
    return part / total

def test_share() -> None:
    assert share(1, 4) == 0.25
    with pytest.raises(ZeroDivisionError, match="division by zero"):
        share(1, 0)
```

```python
import os
from pathlib import Path

def report_path() -> Path:
    return Path(os.environ["OUT"]) / "report.txt"

def test_report_path_follows_out(monkeypatch, tmp_path) -> None:
    monkeypatch.setenv("OUT", str(tmp_path))
    assert report_path() == tmp_path / "report.txt"
```

## Sources

- Invocation, selection, and durations: <https://docs.pytest.org/en/stable/how-to/usage.html>
- Markers and strict markers: <https://docs.pytest.org/en/stable/how-to/mark.html>
- Reruns and cache: <https://docs.pytest.org/en/stable/how-to/cache.html>
- Layout and discovery: <https://docs.pytest.org/en/stable/explanation/goodpractices.html>
- `monkeypatch` helpers: <https://docs.pytest.org/en/stable/how-to/monkeypatch.html>
- `patch` and where to patch: <https://docs.python.org/3/library/unittest.mock.html>
- Assertion introspection and `approx`: <https://docs.pytest.org/en/stable/how-to/assert.html>
- Stateful and ghostwritten properties: <https://hypothesis.readthedocs.io/en/latest/stateful.html> <https://hypothesis.readthedocs.io/en/latest/reference/integrations.html>
- `pytest-cov`, `pytest-xdist`, `pytest-asyncio` pins: <https://pypi.org/pypi/pytest-cov/json> <https://pypi.org/pypi/pytest-xdist/json> <https://pypi.org/pypi/pytest-asyncio/json>
- `PT006`, `PT011`, `PT012`: <https://docs.astral.sh/ruff/rules/>
