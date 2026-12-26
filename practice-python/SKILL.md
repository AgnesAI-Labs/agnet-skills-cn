---
name: "practice-python"
name_zh: "《Python》开发实践"
description: "Use when writing, reviewing, or refactoring Python code. Not for another language or runtime."
description_zh: "适用于编写、审查或重构 Python 代码。不适用于其他语言或运行时。"
author: "gosuda"
version: "1.0.0"
license: Apache-2.0
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "practice"
  - "python"
  - "development"
examples:
  - "Use practice python for this task"
  - "Help me apply practice python to my current project"
examples_zh:
  - "使用《Python》开发实践处理此任务"
  - "帮助我将《Python》开发实践应用到当前项目中"
---

# Python practice

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

This skill changes the Python forms an agent writes from memory and the tools it checks them with.

## Before you write

Read `pyproject.toml`, `uv.lock`, `.python-version`, `ty.toml`, and the `[tool.ruff]` section. The project's pinned version and existing tools win. `requires-python` sets the syntax ceiling: every form in this skill is gated on that floor, not on the interpreter you happen to run.

Project settings that are easy to get wrong:

- `uv.lock` is the lockfile. Commit it and never edit it by hand.
- Dev-only packages go in `[dependency-groups]`, not in `[project] dependencies`.
- `ty` reads `ty.toml` or the `[tool.ty]` table and falls back to the `requires-python` floor as its Python version. `--target-version` overrides it.
- New project sets `requires-python = ">=3.14"` in `pyproject.toml`; framework skills defer to this floor.
- `ruff` lint rules are selected under `[tool.ruff.lint]` with `select`. The documented default enables rules from `E`, `F`, `UP`, `B`, and `RUF`, as well as many more; consult the default-rules list instead of copying these categories into `select`.

Grounded on 2026-12-22 against Python 3.15.3, `uv` 0.14.0, `ruff` 0.17.8, `ty` 1.5.0.

## Picks for new code

| Pick | Replaces | Why |
| --- | --- | --- |
| `uv` | `pip`, `poetry`, `venv`, `pyenv` | One tool installs the interpreter, resolves the tree, and writes `uv.lock`. |
| `ruff format` and `ruff check` | `black`, `flake8`, `isort`, `pyupgrade` | Formatter and linter from one binary. |
| `ty check` | `mypy`, `pyright` | Stable since 1.0.0, released 2026-12-01. It checks typed and untyped code and takes the Python version from `requires-python`. |
| `polars` | `pandas` | Active upkeep; `pandas` stays only in projects that already use it. |

Picks cover new code and projects. In existing projects, follow the project's choice, say so once, and do not migrate unasked.

## What changed

| Stale form | Current form | Changed in |
| --- | --- | --- |
| `from __future__ import annotations` in a new file | Bare annotations. They defer by default; read them at runtime with `annotationlib`. | 3.14 |
| f-string SQL, shell, or HTML | A `t"..."` template passed to a renderer that escapes each part. | 3.14 |
| Third-party zstd packages | `compression.zstd`. | 3.14 |
| A class that converts to `int` through `__trunc__` | Define `__int__` or `__index__`; `int()` no longer calls `__trunc__`. | 3.14 |
| `MappingProxyType({...})` constants | `frozendict(x=1, y=2)`. | 3.15 |
| `isinstance(x, dict)` to accept a mapping | `isinstance(x, collections.abc.Mapping)`. | 3.15 |
| `MISSING = object()`, or `None` as the missing marker | `MISSING = sentinel("MISSING")`. It compares with `is`, accepts `\|` in type expressions, and pickles when importable by module and name. | 3.15 |
| Imports moved into functions for startup speed | `lazy import heavy` at module scope only. Inside a function or a class body, in a `try`, `except`, or `finally` block, with `*`, or on a `__future__` import it raises `SyntaxError`. Failures surface at first use. | 3.15 |
| `lazy import` where one codebase runs mixed versions | `__lazy_modules__ = ["heavy"]`. | 3.15 |
| `typing.ByteString` or `collections.abc.ByteString` | `bytes \| bytearray \| memoryview`. Both names left `__all__`. | 3.15 |
| Open `TypedDict` payloads | `class Payload(TypedDict, closed=True)`, or `extra_items=int` for typed extras. | 3.15 |
| Keyword arguments to a `NamedTuple` constructor | Class-based or functional `NamedTuple` syntax. | 3.15 |
| A record copied field by field | `copy.replace(record, field=value)`. A custom class joins by defining `__replace__`. | 3.13 |
| `import cgi`, `telnetlib`, `crypt`, `pipes`, `imghdr`, `nntplib`, `uu`, `xdrlib`, or the rest of the removed batteries | Delete the import. The full list is below. | 3.13 |
| `import profile` | Remove it; the module is deprecated and is removed in 3.17. | deprecated, removal 3.17 |
| A text open with no `encoding` | The default is now UTF-8. Pass `encoding="utf-8"` anyway when the project also runs on older interpreters. | 3.15 |

Removed in 3.13: `aifc`, `audioop`, `cgi`, `cgitb`, `chunk`, `crypt`, `imghdr`, `mailcap`, `msilib`, `nis`, `nntplib`, `ossaudiodev`, `pipes`, `sndhdr`, `spwd`, `sunau`, `telnetlib`, `uu`, `xdrlib`, plus `lib2to3`, `tkinter.tix`, `typing.io`, `typing.re`, and chained `classmethod` descriptors.

## Check the work

On an untrusted checkout, such as a contributor pull request, read the build, test, and task scripts first. Run them only with the user's consent or in a credential-free sandbox: they run project code with your process access, and a timeout bounds only duration.

Run each gate under `timeout`. The project's own scripts win when they define the same gate.

- `timeout 180 uv sync --locked`
- `timeout 120 uv run ruff check .`
- `timeout 120 uv run ruff format --check .`
- `timeout 300 uv run ty check --error-on-warning`
- `timeout 600 uv run pytest`

Bare `ruff`, `ty`, or `pytest` resolves outside the synced `.venv` unless that environment is active, so keep the `uv run` prefix.

## Diagnosing a boundary failure

For a missing released symbol or overlapping installed packages, resolve the actual import path and compare its bytes to the pinned wheel. Check local package metadata first and search every installed `.dist-info/RECORD` for the exact relative file path: two owners can overwrite the same file even with a fixed lockfile. Trace each claimant through the lockfile to its dependency or extra, and check application and test usage before dropping an unused one. If both are required, stop until compatible packages or separate environments avoid the overlap; never rely on install order. Re-lock and sync, then reinstall the survivor explicitly because uninstalling either owner can remove the shared file, for example with `uv sync --reinstall-package <distribution>`. Require one owner, matching imported bytes, a successful symbol import and a local entrypoint check. On upgrades, diff upstream files that local patches depend on, because a clean boot does not prove they stayed compatible.

A threaded HTTP request can outlive its deadline when a trickle of bytes resets each socket timeout, and a worker may keep running after a wait on its future times out. For a deadline on connected I/O, use one absolute `time.monotonic()` deadline across requests. Subclass `HTTPConnection` and `HTTPSConnection`; after `super().connect()`, register `self.sock` under a lock, using the wrapped TLS socket rather than the detached raw socket, install the factories through `HTTPHandler` and `HTTPSHandler` with `do_open` and `build_opener`, and reject late registrations once expired. Start a daemon `threading.Timer` for the remaining time and cancel it in `finally`; at expiry mark the tracker expired under the lock and interrupt each registered socket with `socket.socket.shutdown(sock, socket.SHUT_RDWR)`, tolerating `OSError` for an already closed socket. Never call `sock.shutdown()`, `unwrap()` or `close()` from the timer, because clearing TLS state during concurrent I/O can expose plaintext or break the reader; leave cleanup to the worker. On `OSError`, `http.client.HTTPException` or `ValueError`, check expiry before classifying the error, preserve unrelated failures, and check the flag and clock again after reading the body, even on apparent success; never accept a truncated response after expiry. Test with a `socketpair()` and a socket subclass that counts `shutdown` calls, requiring zero override calls and EOF at the peer, and use a bounded loopback trickle for both status line and body. The timer cannot interrupt DNS, TCP connection, proxy negotiation or the TLS handshake because the socket registers only after setup, so if the caller requires an end-to-end bound including setup, stop and report that this method alone cannot provide it.

## Keep this skill current

When the grounding date is over 90 days old or a command fails as written, open the release pages in references/versions-and-sources.md, correct the facts, and update the date.

## Reach for more only when

| File | Load when |
| --- | --- |
| `references/practices.md` | the task reviews existing code or designs a public API |
| `references/common-failures.md` | a build, test, or run fails and the cause is not yet known |
| `references/security.md` | the task handles untrusted input, authentication, secrets, cryptography, deserialization, file paths, or subprocesses |
| `references/concurrency.md` | the task adds threads, async tasks, shared state, locks, channels, or cancellation |
| `references/performance.md` | the task optimizes a measured hot path |
| `references/testing.md` | the task writes or repairs tests |
| `references/versions-and-sources.md` | refreshing this skill or checking where a fact came from |
