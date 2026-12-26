# Python versions and sources

Grounded on 2026-12-22.

## Versions

| Item | Version | Released | Supported until | Source |
| --- | --- | --- | --- | --- |
| Python 3.15 | 3.15.3 | 2026-12-08 | 2031-10-31 | `https://endoflife.date/api/v1/products/python/` |
| Python 3.14 | 3.14.11 | 2026-12-08 | 2030-10-31 | `https://endoflife.date/api/v1/products/python/` |
| `uv` | 0.14.0 | 2026-12-17 | rolling | `https://pypi.org/pypi/uv/json` |
| `ruff` | 0.17.8 | 2026-12-17 | rolling | `https://pypi.org/pypi/ruff/json` |
| `ty` | 1.5.0 | 2026-12-17 | rolling | `https://github.com/astral-sh/ty/releases` |
| `pytest` | 9.2.0 | 2026-10-27 | rolling; needs Python 3.10 or newer | `https://pypi.org/pypi/pytest/json` |
| `hypothesis` | 6.177.3 | 2026-12-22 | rolling; needs Python 3.11 or newer | `https://pypi.org/pypi/hypothesis/json` |
| `pydantic` | 2.14.4 | 2026-11-19 | rolling; needs Python 3.10 or newer | `https://pypi.org/pypi/pydantic/json` |
| `polars` | 2.2.0 | 2026-11-24 | rolling; needs Python 3.11 or newer | `https://pypi.org/pypi/polars/json` |

`ty` 1.0.0 was uploaded to PyPI on 2026-12-01 and 1.5.0 on 2026-12-17 (`https://pypi.org/pypi/ty/json`). `--target-version` accepts 3.7 through 3.15.

## Maintenance checks for picks

- `uv`: single binary on PyPI.
- `ruff`: 0.17.8 lists Python 3.15 in its PyPI classifiers (`https://pypi.org/pypi/ruff/json`).
- `ty`: check the versioning page and the release list. The pick stands on `ty` being a stable 1.x that checks untyped code; if `mypy` or `pyright` again becomes the only checker for something `ty` lacks, record it here.
- `polars`: check that it keeps a current stable release with active upkeep before keeping it over `pandas`.

## Tool reference

| Command | Result |
| --- | --- |
| `uv init` | New project with `pyproject.toml`. |
| `uv add <pkg>` | Dependency recorded and `uv.lock` updated. |
| `uv run <cmd>` | Lock, sync `.venv`, then run inside it. |
| `uv sync` | Install the locked set into `.venv`. |
| `uv lock --check` | Fail when `uv.lock` is stale. |
| `uv python install 3.15` | Install the interpreter; `uv python pin 3.15` records it. |
| `uvx <tool>` | Run a tool once without installing it. |
| `uv run ruff check .` | Lint; `--fix` applies safe fixes. |
| `uv run ruff format .` | Format in place; `--check` only reports. |
| `uv run ty check` | Type-check the project root; `--fix` applies fixes. |

A project root holds `pyproject.toml`, `uv.lock`, `.python-version`, and `.venv`. `.venv` is the managed environment and stays out of version control. Minimal `pyproject.toml`:

```toml
[project]
name = "example"
version = "0.1.0"
requires-python = ">=3.14"
dependencies = ["pydantic>=2.14"]
```

Library notes:

- Parse untrusted input with `pydantic.BaseModel`, `model_validate`, or `model_validate_json`; read it back with `model_dump`. Set `extra="forbid"` on payloads that must carry no unknown keys.
- Property tests use `@given` and `strategies` from `hypothesis`:

```python
from hypothesis import given, strategies as st

@given(st.lists(st.integers()))
def test_sorted_is_ordered(xs: list[int]) -> None:
    out = sorted(xs)
    assert len(out) == len(xs)
    assert all(a <= b for a, b in zip(out, out[1:]))
```

- Frozen records use `@dataclasses.dataclass(frozen=True)`.

## Sources

https://devguide.python.org/versions/
https://docs.python.org/3/whatsnew/3.15.html
https://docs.python.org/3/whatsnew/3.14.html
https://docs.python.org/3/whatsnew/3.13.html
https://docs.python.org/3/whatsnew/3.12.html
https://docs.python.org/3/whatsnew/3.11.html
https://docs.python.org/3/whatsnew/3.10.html
https://docs.python.org/3/whatsnew/3.9.html
https://docs.python.org/3/builtins/functions.html
https://endoflife.date/api/v1/products/python/
https://docs.astral.sh/uv/concepts/projects/layout/
https://docs.astral.sh/uv/concepts/projects/sync/
https://pypi.org/pypi/uv/json
https://docs.astral.sh/ruff/linter/
https://docs.astral.sh/ruff/formatter/
https://docs.astral.sh/ruff/default-rules/
https://pypi.org/pypi/ruff/json
https://docs.astral.sh/ty/
https://docs.astral.sh/ty/reference/versioning/
https://docs.astral.sh/ty/reference/cli/
https://github.com/astral-sh/ty/releases
https://pypi.org/pypi/ty/json
https://docs.pytest.org/en/stable/
https://pypi.org/pypi/pytest/json
https://hypothesis.readthedocs.io/en/latest/
https://pypi.org/pypi/hypothesis/json
https://pydantic.dev/docs/validation/latest/concepts/models/
https://pypi.org/pypi/pydantic/json
https://pypi.org/pypi/polars/json
https://docs.python.org/3/library/dataclasses.html
