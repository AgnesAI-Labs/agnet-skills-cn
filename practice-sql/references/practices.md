# Schema design practices

Grounded on 2026-12-12.

Read this file when the task reviews existing schema or designs a public API such as tables, columns, or migration shapes. Each row pairs a bad practice with the best practice and names the failure the bad one causes. Engine differences are marked per row.

## Surrogate keys carry identity, natural keys carry uniqueness

| Bad practice | Best practice | Failure it avoids |
|---|---|---|
| `VARCHAR` order reference as the primary key on all four engines | surrogate integer primary key plus `UNIQUE` on the natural reference | renames and merges rewrite every child row instead of one unique row |
| composite primary key mirrored into five child tables | surrogate key in children, composite `UNIQUE` on the parent | one column change fans out into five foreign keys |
| SQLite `INTEGER PRIMARY KEY` assumed to behave like other engines | know it aliases the `rowid`: inserts must hold an integer or a value losslessly convertible to one, else a `datatype mismatch` error aborts the statement | text or blob keys silently landing where integer math was assumed |

## Money uses exact types, never float

| Bad practice | Best practice | Failure it avoids |
|---|---|---|
| `REAL` or `FLOAT` for amounts on any engine | `numeric` on PostgreSQL, `DECIMAL` on MySQL and MariaDB, `decimal` on SQL Server | float rounding accumulating across ledger rows |
| `money` on SQL Server picked for convenience | `decimal(19, 4)` or the project's agreed precision; `money` spans `-922,337,203,685,477.5808` to `922,337,203,685,477.5807` with fixed storage behavior worth reading before adopting | rounding errors through truncation in calculations (SQL Server docs advise decimal with at least four decimal places) |
| `REAL` for cents on SQLite | `INTEGER` cents, since `STRICT` tables restrict column types (see `references/sqlite.md`) and `REAL` forces floating-point representation | fractional-cent drift in totals |

## Time uses instant types, never bare local time

| Bad practice | Best practice | Failure it avoids |
|---|---|---|
| `timestamp without time zone` for event instants on PostgreSQL | `timestamptz`, which converts to UTC on write and back on read | the same row reading differently under two session zones |
| `DATETIME` for instants on MySQL or MariaDB when the app spans zones | `TIMESTAMP` only inside its supported range (see `references/common-failures.md` and `references/mysql-mariadb.md`), else `DATETIME` plus an explicit zone column | silent shifts on zone changes and rejected 2040 dates |
| `datetime` for instants on SQL Server | `datetimeoffset`, which keeps the UTC offset in `-14:00` to `+14:00` | offsets lost between write and read |
| free-form date text on SQLite | ISO-8601 `TEXT` (`YYYY-MM-DD HH:MM:SS`) or `INTEGER` epoch, since SQLite has no datetime storage type | string sorts that disagree with time order |

## Nullability and defaults are decided per column

| Bad practice | Best practice | Failure it avoids |
|---|---|---|
| nullable columns with no default and no documented meaning on any engine | `NOT NULL` with a real default where the domain has one, nullable only where unknown is a real state | three-valued-logic bugs spreading from columns that are never legitimately unknown |
| `NOT NULL` added without a backfill on a populated table | backfill first, then add the constraint in the online two-step form from the engine file | the migration failing mid-window on existing nulls |
| check rules enforced only in the app | `CHECK` in the database: MySQL enforces it unless declared `NOT ENFORCED`; PostgreSQL validates `NOT VALID` constraints without blocking writers | two writers disagreeing on what valid means |

## Constraints live in the database, not only in code

| Bad practice | Best practice | Failure it avoids |
|---|---|---|
| foreign keys skipped for speed on any engine | real `FOREIGN KEY` rows, added `NOT VALID` then validated on live tables per the engine file | orphaned rows no test ever catches |
| uniqueness checked with read-then-insert | `UNIQUE` or primary-key constraint and handle the violation error | duplicates under concurrency that serial tests never reproduce |
| enum values as free text | a `CHECK` list, a real enum, or a lookup table with a foreign key | typos becoming permanent categories in reports |

## Names stay lowercase, short, and quotable

| Bad practice | Best practice | Failure it avoids |
|---|---|---|
| `CamelCase` table names shared between Linux and Windows MySQL hosts | lowercase names everywhere; the per-OS values and the init-only rule are listed in `references/common-failures.md` | `table not found` after a host move |
| spaces and reserved words as identifiers on any engine | short lowercase names; quote only at the boundary with `"..."`, backticks, or `QUOTENAME` | every query paying the quoting tax and one missed quote breaking a migration |
| newly reserved engine keywords as bare identifiers | quote or avoid keywords reserved in newer releases (see the engine file, for example MariaDB 12.3 in `references/mysql-mariadb.md`) | syntax errors when upgrading to a newer server line |

## Sources

- https://www.sqlite.org/lang_createtable.html
- https://www.sqlite.org/stricttables.html
- https://www.sqlite.org/datatype3.html
- https://dev.mysql.com/doc/refman/8.4/en/datetime.html
- https://dev.mysql.com/doc/refman/8.4/en/create-table-check-constraints.html
- https://dev.mysql.com/doc/refman/8.4/en/identifier-case-sensitivity.html
- https://learn.microsoft.com/en-us/sql/t-sql/data-types/money-and-smallmoney-transact-sql
- https://learn.microsoft.com/en-us/sql/t-sql/data-types/datetimeoffset-transact-sql
- https://learn.microsoft.com/en-us/sql/t-sql/functions/quotename-transact-sql
- https://www.postgresql.org/docs/19/datatype-datetime.html
- `references/postgresql.md`, `references/mysql-mariadb.md` in this skill
