# Python practices

Grounded on 2026-12-12.

These rows apply when the task reviews existing code or designs a public API. Forms used on every task stay in `SKILL.md`.

| Bad practice | Best practice | Failure the bad form causes |
| --- | --- | --- |
| `def f(items=[])` with a mutable default | `def f(items=None)` and build a new list inside, or `field(default_factory=list)` in a dataclass <https://docs.astral.sh/ruff/rules/> <https://docs.python.org/3/library/dataclasses.html> | Callers share one list across calls and see items from earlier calls; `ruff` reports this as `mutable-parameter-default` (`B006`). |
| `datetime.now()` or `datetime.utcnow()` with no zone | `datetime.now(UTC)` with `from datetime import UTC` <https://docs.python.org/3/library/datetime.html> <https://docs.astral.sh/ruff/rules/> | Naive and aware datetimes raise `TypeError` on comparison and wall times shift across DST; `ruff` reports `utcnow` as `DTZ003` and `now` without `tz` as `DTZ005`. |
| `os.path.join(a, b)` plus string splits for paths | `Path(a) / b`, `p.parent`, `p.suffix`, `p.resolve()` <https://docs.python.org/3/library/pathlib.html> | Separator and `..` handling differs per platform and string code misses it; `Path` keeps one flavour with `/` joining. |
| `@lru_cache` on an instance method | A module-level cached function, or `cached_property` for a per-instance value <https://docs.python.org/3/library/functools.html> <https://docs.astral.sh/ruff/rules/> | The cache holds `self` alive for every instance and leaks memory; `ruff` reports this as `cached-instance-method` (`B019`). |
| Bare `except:` or `except Exception: pass` | `except (ValueError, OSError) as e:` then log it or `raise ... from e` <https://docs.astral.sh/ruff/rules/> | Real bugs vanish silently and the traceback is lost; `ruff` reports blind catches as `BLE001` and silent passes as `S110`. |
| `mkdtemp()` or `mkstemp()` without cleanup | `with TemporaryDirectory() as d:` or `with NamedTemporaryFile() as f:` <https://docs.python.org/3/library/tempfile.html> | Manual handles leak files on exceptions; managed helpers close and delete on block exit. |
| `assert response.ok` to validate at runtime | `if not response.ok: raise ValueError(...)` with an explicit check <https://docs.python.org/3/library/devmode.html> <https://docs.astral.sh/ruff/rules/> | `python -O` removes `assert` statements so the check disappears in optimized runs; `ruff` reports `assert` use as `S101`. |

```python
from dataclasses import dataclass, field

@dataclass
class Cart:
    items: list[str] = field(default_factory=list)
```

```python
from contextlib import suppress
from pathlib import Path

with suppress(FileNotFoundError):
    Path("scratch.tmp").unlink()
```

## Sources

- Mutable defaults and `B006`: <https://docs.astral.sh/ruff/rules/> with `field(default_factory=...)` in <https://docs.python.org/3/library/dataclasses.html>
- Naive datetimes and `DTZ003`/`DTZ005`: <https://docs.python.org/3/library/datetime.html>
- Path handling: <https://docs.python.org/3/library/pathlib.html>
- `lru_cache`, `cached_property`, and `B019`: <https://docs.python.org/3/library/functools.html>
- Blind except and silent pass: <https://docs.astral.sh/ruff/rules/>
- Temp files: <https://docs.python.org/3/library/tempfile.html>
- `assert` removal under `-O` and `S101`: <https://docs.python.org/3/library/devmode.html>
