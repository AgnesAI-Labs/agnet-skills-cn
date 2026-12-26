# Testing across engines

Grounded on 2026-12-12.

Read this file when the task writes or repairs tests. Commands run under `timeout` and against a scratch database, never the live one. Tool versions and exit codes come from the engine files in this skill.

## Migration tests run on a scratch copy first

| Engine | Tool and command | What fails the check |
|---|---|---|
| PostgreSQL | `pg_prove -d "$SCRATCH_URL" --ext .sql t/*.sql` over `pgTAP` assertions | any failed assertion, plan mismatch, or `psql` error; prefer `throws_ok` and `col_type_is` over expected-output files |
| MySQL, MariaDB | restore the dump to a scratch server, then `CHECK TABLE app.orders` per table | any final `status` row whose `Msg_text` is not `OK` or `Table is already up to date`; the client exits 0 even when the check fails, so read the output |
| SQL Server | `tSQLt` via `sqlcmd -b -V 16 ... -Q "EXEC tSQLt.RunAll;"` against a scratch database | any failing or erroring test: `tSQLt.RunAll` raises `Msg 50000, Level 16` with the summary, and `sqlcmd -b` exits `1` on severity > 10 |

## Data diffs prove a backfill left the other columns alone

`reladiff` 0.6.0 compares two tables by hash and needs Python 3.8 or newer (`pip install reladiff`).

```sh
out=$(timeout 600 reladiff "$BEFORE_URL" orders "$AFTER_URL" orders -k id -c customer_id -c status -c created_at 2>&1) \
  && ! printf '%s\n' "$out" | grep -qE 'ERROR|^[+-] '
# -k names the key column; each -c names a column the backfill must not change.
# Any "+" or "-" line is a diff; any ERROR line fails, because reladiff exits 0 after an error.
```

| Check | Shape |
|---|---|
| Same-table before and after on one engine | point both URIs at the before and after snapshots and diff on the primary key |
| Cross-engine move | point each URI at its engine; diff on the shared key and compared columns |

## Property tests compare the query against a plain reference

Hypothesis (`pip install hypothesis`, `@given` as the entry point) generates the rows; a short Python function recomputes the expected result; the test runs the query on a scratch database and compares.

```python
from hypothesis import given, strategies as st

@given(st.lists(st.integers(min_value=0, max_value=99), max_size=50))
def test_distinct_count_matches_reference(rows):
    expected = len(set(rows))
    assert query_distinct_count(rows) == expected
```

| Rule | Shape |
|---|---|
| Reference stays trivial | set logic, sorting, or arithmetic in plain Python, never a second query |
| Data runs on scratch | load the generated rows into the scratch database inside the test, then run the real SQL text |
| Shrinking is kept | let Hypothesis shrink the failing case; paste the shrunk case as a regression example |
| Runner stays the repo runner | run under the project's configured runner with a `timeout`; the exact runner flags are the repo's, not this file's |

## Invariants beat snapshots

| Smell | Better test |
|---|---|
| expected-output file that pins row order without `ORDER BY` | assert the set of rows, or add `ORDER BY` first |
| one golden dump for a whole schema | one assertion per invariant (`col_type_is`, `throws_ok` on PostgreSQL; `tSQLt` assertions on SQL Server) |
| time-dependent test using `now()` | freeze to a fixed instant per engine (`timestamptz` literal, `DATETIME`, `datetimeoffset`, ISO-8601 text) |
| test that passes only under one collation | run the same assertion under the project's collation and a second one; cross-index `references/common-failures.md` for the `PAD SPACE` and `NOCASE` rows |
| shared-database test with no cleanup | wrap in a transaction with rollback, or generate unique key prefixes per test |

## Sources

- https://hypothesis.readthedocs.io/en/latest/quickstart.html
- https://github.com/erezsh/reladiff
- https://dev.mysql.com/doc/refman/8.4/en/check-table.html
- https://tsqlt.org/user-guide/test-creation-and-execution/runall/
- https://learn.microsoft.com/en-us/sql/tools/sqlcmd/sqlcmd-utility
- `references/postgresql.md`, `references/mysql-mariadb.md`, `references/sql-server.md` in this skill
