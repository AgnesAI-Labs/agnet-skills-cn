# Common failures across engines

Grounded on 2026-12-12.

Read this file when a build, test, or run fails and the cause is not yet known. Each row gives the symptom, the cause, the fix, and how to confirm. Rows that name no engine apply to all four; the engine column says otherwise.

## The index is ignored because the predicate converts the column

| Engine | Symptom | Cause | Fix and confirm |
|---|---|---|---|
| MySQL, MariaDB | `EXPLAIN` shows a full scan on a query with an indexed column | comparing a string column to a number compares both operands as floating-point numbers on every row (even in strict SQL mode), so an index on the string column cannot be used | bind the literal in the column type; re-run `EXPLAIN` and check for index use |
| PostgreSQL | `text = integer` comparison rejected instead of scanned | no implicit cast from `text` to `integer` in the comparison | cast the literal or bind the right type; re-run the plan |
| SQL Server | indexed `varchar` filter scans after a parameter type change | higher-precedence parameter types (such as `nvarchar` or `int`) force implicit conversion of the lower-precedence `varchar` column | match the parameter type to the column type; `TRY_CAST` returns null instead of failing on dirty values |
| SQLite | `WHERE text_col = 5` matches nothing instead of erroring | `NUMERIC` affinity converts `'5'`-like text, but unrelated text never equals a number | store one shape per column, or add `STRICT` on new tables so mixed shapes fail at write time |

## Not in with a null returns no rows

| Engine | Symptom | Cause | Fix and confirm |
|---|---|---|---|
| All four | `WHERE id NOT IN (SELECT ...)` returns zero rows though most ids are absent from the subquery | one `NULL` in the subquery result makes every `NOT IN` comparison unknown under three-valued logic | use `NOT EXISTS` with a correlated equality, or add `WHERE col IS NOT NULL` inside the subquery; confirm by counting the subquery nulls first |

```sql
SELECT count(*) FROM legacy WHERE legacy.code IS NULL;
-- any nonzero count here explains an empty NOT IN result over legacy.code
```

## Group by strictness differs by engine

| Engine | Symptom | Cause | Fix and confirm |
|---|---|---|---|
| PostgreSQL | grouping query rejected | every selected column must be grouped, aggregated, or functionally dependent on the grouping key | add the column to `GROUP BY` or wrap it in an aggregate |
| MySQL, MariaDB | same query accepted on one server, rejected on another | `ONLY_FULL_GROUP_BY` in the default `sql_mode` rejects it; installers and option files can override the default | read `SELECT @@SESSION.sql_mode`, then add the column to `GROUP BY` or aggregate it |
| SQLite | bare column in an aggregate query returns a value from some row of the group | SQLite allows bare columns; the picked row is not defined by the query | add the column to `GROUP BY` or aggregate it, so the result does not depend on engine leniency |
| SQL Server | grouping query rejected with error 8120 (`Column '...' is invalid in the select list because it is not contained in either an aggregate function or the GROUP BY clause`) | non-aggregated, non-grouped columns are not allowed | add the column to `GROUP BY` or wrap it in an aggregate |

## Collation and case sensitivity differ by engine

| Engine | Symptom | Cause | Fix and confirm |
|---|---|---|---|
| PostgreSQL | `WHERE name LIKE 'Mc%'` misses `mcdonald` | `LIKE` is case-sensitive; `ILIKE` (or `~~*`) matches case-insensitively per the active locale | use `ILIKE`, or the `citext` case-insensitive string type for the column |
| MySQL, MariaDB | `'abc' = 'abc '` is true on one table and false on another | `PAD SPACE` collations ignore trailing spaces, `NO PAD` collations (all `utf8mb4_0900_ai_ci`-family UCA 9.0.0 collations) treat them as significant | read the collation with `SHOW FULL COLUMNS`, then compare with explicit `COLLATE` or trimmed values |
| MySQL, MariaDB | table not found after moving servers | `lower_case_table_names` is 0 on Unix, 1 on Windows, 2 on macOS, and can only be set at server init | keep table names lowercase and read them back with the same case everywhere |
| SQL Server | case-sensitive match expected, case-insensitive result returned, or the reverse | sensitivity comes from the database collation | read it with `SERVERPROPERTY('Collation')` and match the query to its `_CI_` or `_CS_` mark |
| SQLite | `WHERE name = 'McDonald'` misses `mcdonald`, or `LIKE 'Mc%'` cannot use the index | `=` uses `BINARY` collation (case-sensitive); the `LIKE` index optimization needs a `BINARY` index when `case_sensitive_like` is on, or a `NOCASE` index when it is off | declare `COLLATE NOCASE` on the column and index, or compare with matching case |

```sql
SELECT SERVERPROPERTY('Collation');
-- the returned name tells whether _CI_ or _CS_ rules apply to comparisons
```

## Timestamps shift or overflow across engines

| Engine | Symptom | Cause | Fix and confirm |
|---|---|---|---|
| PostgreSQL | stored instant reads back shifted by the session zone | `timestamp without time zone` stores no zone | migrate instants to `timestamptz` (see `references/practices.md`); confirm with a session in a second zone |
| MySQL, MariaDB | 2038 dates rejected or shifted after a zone change | `TIMESTAMP` spans `1970-01-01 00:00:01` UTC to `2038-01-19 03:14:07` UTC and converts between the session zone and UTC; `DATETIME` converts nothing | use `DATETIME` with an explicit zone column, or `TIMESTAMP` only inside its range; confirm by reading the value under two session zones |
| SQL Server | offset lost between write and read | `datetime` and `datetime2` store no offset | migrate instants to `datetimeoffset` (see `references/practices.md`); confirm the offset survives a round trip |
| SQLite | date comparisons sort wrong or fail | mixed text formats or non-ISO dates sort lexicographically rather than chronologically | store one sortable format per `references/practices.md`; confirm ordering with a min and max probe |

## Integer division truncates

| Engine | Symptom | Cause | Fix and confirm |
|---|---|---|---|
| PostgreSQL | `SELECT 5 / 2` returns `2` | integral division truncates toward zero; `div(9, 4)` returns `2` | write `5.0 / 2` for a fractional result |
| MySQL, MariaDB | `SELECT 5 DIV 2` returns `2` | `DIV` discards the fractional part by definition | use `/` or cast an operand when the fraction matters |
| SQLite | `SELECT 5 / 2` returns `2` | integer divide yields an integer truncated toward zero | multiply or cast to `REAL` first when the fraction matters |
| SQL Server | `SELECT 5 / 2` returns `2` | dividing an integer dividend by an integer divisor returns an integer with any fractional part truncated | cast an operand to `decimal` or `float` when the fraction matters |

## Silent truncation and coercion by engine

| Engine | Symptom | Cause | Fix and confirm |
|---|---|---|---|
| MySQL, MariaDB | `'abc'` stored into an `INT` column as `0`; long strings cut off | without strict mode the engine adjusts the value with warning 1366 and continues | require `STRICT_TRANS_TABLES` or `STRICT_ALL_TABLES` in the migration session and compare `SHOW WARNINGS` after writes |
| PostgreSQL | `CAST('hello' AS varchar(3))` returns `'hel'` with no error | an explicit cast to `character varying(n)` truncates to `n` characters without raising | size the target from the source, or check `length()` before casting |
| SQL Server | conversion fails the statement or, with `TRY_CAST`, silently becomes null | error 8152 (`String or binary data would be truncated.`, or 2628 naming the table, column, and truncated value) and error 8115 (`Arithmetic overflow error converting ... to data type ...`) | use `TRY_CAST` only where null is an acceptable outcome, and count the nulls after |

## Sources

- https://www.postgresql.org/docs/19/functions-matching.html
- https://www.postgresql.org/docs/19/citext.html
- https://www.postgresql.org/docs/19/datatype-character.html
- https://www.postgresql.org/docs/19/functions-math.html
- https://www.postgresql.org/docs/19/datatype-datetime.html
- https://www.postgresql.org/docs/19/errcodes-appendix.html
- https://dev.mysql.com/doc/refman/8.4/en/arithmetic-functions.html
- https://dev.mysql.com/doc/refman/8.4/en/datetime.html
- https://dev.mysql.com/doc/refman/8.4/en/charset-binary-collations.html
- https://dev.mysql.com/doc/refman/8.4/en/charset-unicode-sets.html
- https://dev.mysql.com/doc/refman/8.4/en/identifier-case-sensitivity.html
- https://dev.mysql.com/doc/refman/8.4/en/create-table-check-constraints.html
- https://learn.microsoft.com/en-us/sql/t-sql/functions/serverproperty-transact-sql
- https://learn.microsoft.com/en-us/sql/t-sql/data-types/datetimeoffset-transact-sql
- https://learn.microsoft.com/en-us/sql/t-sql/functions/try-cast-transact-sql
- https://www.sqlite.org/lang_expr.html
- https://www.sqlite.org/lang_select.html
- https://www.sqlite.org/optoverview.html
- https://www.sqlite.org/stricttables.html
- https://www.sqlite.org/datatype3.html
- `references/mysql-mariadb.md` in this skill
- https://dev.mysql.com/doc/refman/8.4/en/type-conversion.html
- https://dev.mysql.com/doc/refman/8.4/en/sql-mode.html
- https://learn.microsoft.com/en-us/sql/t-sql/data-types/data-type-precedence-transact-sql
- https://learn.microsoft.com/en-us/sql/t-sql/language-elements/divide-transact-sql
- https://learn.microsoft.com/en-us/sql/relational-databases/errors-events/database-engine-events-and-errors-8000-to-8999
- https://learn.microsoft.com/en-us/sql/relational-databases/errors-events/database-engine-events-and-errors-2000-to-2999
