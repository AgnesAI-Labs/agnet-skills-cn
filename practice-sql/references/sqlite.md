# SQLite

Grounded on 2026-12-12; the `sqlfluff` version was rechecked on 2026-12-22.

## Versions and support

SQLite ships one line called `3`, with `Y` increments for features and `Z` for fixes. There is no LTS channel. The project states support intent through 2050 with stable file format and `C` API. The public record for cycle `3` shows `eol` false and latest `3.55.0` dated 2026-12-07. Check the running build with `SELECT sqlite_version();` and `PRAGMA compile_options;` before using new syntax.

| Line | Latest patch | Released | Supported until | Source |
|---|---|---|---|---|
| `3.55` | `3.55.0` | 2026-12-07 | supported, no EOL date published, project intent through 2050 | https://sqlite.org/chronology.html |
| `3.53` branch | `3.53.7` | 2026-12-04 | patch branch, no separate EOL date published | https://sqlite.org/chronology.html |
| `3.50` branch | `3.50.8` | 2026-11-13 | patch branch, no separate EOL date published | https://sqlite.org/chronology.html |
| `3.44` branch | `3.44.7` | 2026-11-13 | patch branch, no separate EOL date published | https://sqlite.org/chronology.html |

## What changed

| Stale form | Current form | Since |
|---|---|---|
| `ALTER TABLE` renames table only, leaves triggers and views stale | `ALTER TABLE RENAME` rewrites triggers and views, and rewrites `FOREIGN KEY` parents unless `PRAGMA legacy_alter_table=ON` | `3.25.0`, `3.26.0` |
| No column rename or drop | `ALTER TABLE RENAME COLUMN`, then `ALTER TABLE DROP COLUMN` | `3.25.0`, `3.35.0` |
| `ADD COLUMN` skips old rows | `ADD COLUMN` with `CHECK` or with `NOT NULL` on a generated column tests old rows and fails on violation | `3.37.0` |
| `ALTER TABLE` cannot touch constraints | `ALTER TABLE ALTER COLUMN SET NOT NULL`, `DROP NOT NULL`, add or drop `CHECK`, plus `REINDEX EXPRESSIONS` for stale expression indexes | `3.53.0` |
| `ROWID` style names accepted as columns | `ALTER TABLE` errors on add, drop, or rename of `ROWID`, `_ROWID_`, `OID` | `3.54.0` |
| `RENAME COLUMN` misses join syntax | `RENAME COLUMN` updates a `USING` column in a self join, and errors when a `USING` or `NATURAL JOIN` rename cannot be done correctly | `3.55.0` |
| Double quoted literals silently accepted | warning in error log, then `SQLITE_DBCONFIG_DQS_DDL` and `SQLITE_DBCONFIG_DQS_DML`, compile with `SQLITE_DQS=0`, CLI disables them by default | `3.27.0`, `3.29.0`, `3.41.0` |
| No `RETURNING` | `RETURNING` on top level `INSERT`, `UPDATE`, `DELETE`, reports both paths of `UPSERT` | `3.35.0` |
| `UPSERT` single clause with target required | multiple `ON CONFLICT` clauses in order, last clause may omit target, `DO UPDATE` always uses `ABORT` | `3.24.0`, `3.35.0` |
| Flexible typing only | `STRICT` tables with only `INT`, `INTEGER`, `REAL`, `TEXT`, `BLOB`, `ANY`, lossy insert raises `SQLITE_CONSTRAINT_DATATYPE`, `PRAGMA integrity_check` verifies types | `3.37.0` |
| No `VACUUM INTO` | `VACUUM INTO`, plus `reserve=N` URI parameter on the target | `3.27.0`, `3.53.0` |
| JSON opt in extension | JSON built in, `->` and `->>`, JSONB, `jsonb_each` and `jsonb_tree`, `json_pretty`, `json_array_insert` and `jsonb_array_insert`, `->>` negative index from end, oversize integers read as float, JSON5 unquoted label may be a keyword | `3.38.0`, `3.42.0`, `3.45.0`, `3.46.0`, `3.47.0`, `3.51.0`, `3.53.0`, `3.55.0` |
| Float to text keeps 15 digits | float to text keeps 17 digits, `SQLITE_DBCONFIG_FP_DIGITS` is now a no-op | `3.53.0`, `3.55.0` |
| `integrity_check` baseline | `integrity_check` finds surplus partial index entries, `quick_check` finds out of order `WITHOUT ROWID` primary keys | `3.55.0` |
| FTS5 `secure-delete` on `contentless-delete` ignored | FTS5 `secure-delete` on `contentless-delete` is an error | `3.55.0` |
| DDL during same connection write or prepare | DDL blocked while the same connection writes the table or while `sqlite3_prepare` runs on it | `3.55.0` |
| Expression depth limit counts expressions | `SQLITE_LIMIT_EXPR_DEPTH` also counts subqueries and generated column chains, new `SQLITE_LIMIT_CTES`, new `SQLITE_LIMIT_SCHEMA` and `SQLITE_LIMIT_TRIGGER_STEPS` | `3.54.0`, `3.55.0` |
| Old `SQLITE_MAX_MMAP_SIZE` default | `SQLITE_MAX_MMAP_SIZE` default is 64 GiB | `3.55.0` |
| WAL reset race present from `3.7.0` | fixed, use `3.51.3` or backports `3.44.6` and `3.50.7` or later | `3.51.3` |
| CLI ends SQL with a `go` or `/` line | discontinued unless compiled with `SQLITE_SHELL_LEGACY_COMMAND_TERMINATOR` | `3.54.0` |

## Safeguards on this engine

- Set `PRAGMA foreign_keys=ON;` on every connection after open and before any write. Enforcement is off by default for backwards compatibility, it is per connection, and a change inside a transaction is a silent no-op. Verify with `PRAGMA foreign_keys;` and expect `1`. List constraints with `PRAGMA foreign_key_list(t);`. Compile default on with `SQLITE_DEFAULT_FOREIGN_KEYS=1` when the app owns the build.
- Declare rigid tables with `STRICT` when ported code assumes rigid types. Only `INT`, `INTEGER`, `REAL`, `TEXT`, `BLOB`, `ANY` are allowed. Default affinity still converts `'500.0'` to integer in `NUMERIC` and `INTEGER` columns, stores full length in `VARCHAR(10)`, maps `BOOLEAN` and `DATE` to `NUMERIC`, allows any storage class in `BLOB`, and allows `NULL` in a plain `PRIMARY KEY`. `INTEGER PRIMARY KEY` is a `ROWID` alias while `INT PRIMARY KEY` is not. Add `NOT NULL` to each primary key column outside `STRICT` and `WITHOUT ROWID`. Verify with `PRAGMA integrity_check;` and `PRAGMA quick_check;`.

```sql
CREATE TABLE member(id INTEGER PRIMARY KEY, code TEXT NOT NULL, score REAL) STRICT;
PRAGMA foreign_keys=ON;
PRAGMA foreign_keys;
```

- Use `WAL` for concurrent readers plus one writer. Set `PRAGMA journal_mode=WAL;` once since the mode persists. Expect readers to not block the writer and the writer to not block readers, with only one writer at a time. Set `PRAGMA busy_timeout=5000;` on every connection so lock waits sleep instead of returning `SQLITE_BUSY` at once. Open write work with `BEGIN IMMEDIATE;` so a held write lock fails at begin. Run `PRAGMA wal_checkpoint(TRUNCATE);` from idle time when the `-wal` file stays large. Keep the `-wal` and `-shm` files with the database file. Never place a `WAL` database on a network filesystem. Keep `PRAGMA synchronous=NORMAL;` or higher in `WAL`; use `FULL` when a committed transaction must survive power loss. Never use `PRAGMA journal_mode=OFF;` or `PRAGMA synchronous=OFF;` on real data since a crash can then corrupt the file.
- SQLite has no server-side statement timeout. Bound long reads with `timeout` around the client call and keep transactions short instead.
- Treat schema changes as blocking. `ADD COLUMN` with no new constraint is metadata only and fast. `ADD COLUMN` with `CHECK` or new `NOT NULL` rules reads old rows since `3.37.0`. `DROP COLUMN` rewrites the table and fails when the column is a primary key, has a `UNIQUE` constraint, is indexed, appears in a partial index `WHERE`, appears in a table or column `CHECK`, is used by a `FOREIGN KEY`, feeds a generated column, or appears in a trigger or view. The 12 step rebuild takes an `EXCLUSIVE` lock, blocks other writers, and needs about twice the database size in free disk. Wrap it in `BEGIN IMMEDIATE;` through `COMMIT;`.

```sql
PRAGMA foreign_keys=OFF;
BEGIN IMMEDIATE;
SELECT type, sql FROM sqlite_schema WHERE tbl_name = 'member';
-- Save the type and sql definitions returned above for every index, trigger, and view on member before the rebuild.
-- Drop every view that reads member first: DROP TABLE leaves the view invalid and the rename then fails.
DROP VIEW IF EXISTS member_view;
CREATE TABLE new_member(id INTEGER PRIMARY KEY, code TEXT NOT NULL);
INSERT INTO new_member(id, code) SELECT id, code FROM member;
DROP TABLE member;
ALTER TABLE new_member RENAME TO member;
-- Rebuild the objects saved above, as recorded in sqlite_schema.
CREATE INDEX idx_member_code ON member(code);
CREATE TRIGGER trg_member_after_insert AFTER INSERT ON member BEGIN SELECT 1; END;
CREATE VIEW member_view AS SELECT id, code FROM member;
-- Recreate each dropped view from its saved definition, with the new column names where the edit changed them.
PRAGMA foreign_key_check;
COMMIT;
PRAGMA foreign_keys=ON;
```

- Run `PRAGMA integrity_check;` and expect one row holding `ok`. Use `PRAGMA quick_check;` for the faster pass that skips `UNIQUE` and index content checks. Run `PRAGMA foreign_key_check;` and expect zero rows, or `PRAGMA foreign_key_check(t);` for one table. The check returns table holding the `REFERENCES` clause, `rowid` of the bad child row, referenced table, and constraint index. Run these after a rebuild, after a crash, and on a backup copy before trusting it.
- Keep DDL in one transaction and alone on its connection. DDL is blocked when the same connection is part way through writing the table or when `sqlite3_prepare` runs on it since `3.55.0`. `VACUUM` fails with an open transaction or unfinalized statement on the connection. `COMMIT` can return `SQLITE_BUSY` while readers are active and the transaction stays active, so retry after readers clear. Never change `PRAGMA schema_version` by hand and never leave `PRAGMA writable_schema=ON` set since both can corrupt or strand the schema.
- Copy before a destructive change and verify the copy. `VACUUM INTO` writes a compact consistent snapshot and the target must not exist or must be an empty file. The backup API copies incrementally and `sqlite3_rsync` copies a live database over `ssh`. A plain file copy with `cp` is safe only while no connection has a transaction in progress; copying the `-journal` or `-wal` file along does not make a copy taken during a transaction consistent. When the last write transaction failed, copy the `-journal` or `-wal` file together with the database file. Verify with an open plus `PRAGMA integrity_check;` plus `PRAGMA foreign_key_check;` on the copy.

```sql
VACUUM INTO 'backup-2026-12-12.db';
PRAGMA integrity_check;
PRAGMA foreign_key_check;
```

- Preview every destructive `UPDATE` or `DELETE` with a `SELECT` using the same `WHERE`, or with `BEGIN IMMEDIATE;` followed by `ROLLBACK;`. Add `RETURNING` to see touched rows, but do not rely on its order. Use `EXPLAIN QUERY PLAN` before a large `UPDATE` that feeds expression indexes.

```sql
SELECT id, code FROM member WHERE code = 'drop-me';
BEGIN IMMEDIATE;
DELETE FROM member WHERE code = 'drop-me' RETURNING id, code;
ROLLBACK;
```

- Open read paths as read only. Set `PRAGMA query_only=ON;` for reporting, preview, and migration dry runs; writes then fail with `SQLITE_READONLY`. Open URI filenames with `mode=ro` and immutable media with `immutable=1`. SQLite has no server roles, so least privilege is file permissions plus a read only connection plus `SQLITE_DBCONFIG_DEFENSIVE` on plus `PRAGMA trusted_schema=OFF;` plus an authorizer that returns `SQLITE_OK` for `SQLITE_SELECT`, `SQLITE_READ`, and each `SQLITE_FUNCTION` the queries call, and `SQLITE_DENY` for every other action. An authorizer that allows only `SQLITE_READ` rejects every `SELECT` with `not authorized`.
- Write strings with `'...'` and identifiers with `"..."`, `[...]`, or backticks. Double quoted text that matches no identifier silently becomes a string literal under the default `SQLITE_DQS=3`, which masks a misspelled identifier. Compile with `SQLITE_DQS=0`, or set `SQLITE_DBCONFIG_DQS_DDL` and `SQLITE_DBCONFIG_DQS_DML` to `0` per connection. The CLI since `3.41.0` already disables them; inspect with `.dbconfig`.
- Gate version dependent syntax on the running version. `RETURNING` needs `3.35.0` or later, works only at the top level of `INSERT`, `UPDATE`, `DELETE`, allows no top level aggregates or window functions, emits rows in arbitrary order, omits trigger side effects, and cannot feed another query. `UPSERT` needs `3.24.0` or later and generalized form needs `3.35.0` or later; give a target on every clause but the last, read proposed values with `excluded`, and add `WHERE true` when the source is a `SELECT` so `ON` is parsed as upsert not join. JSON needs `3.38.0` or later for built in functions and `->` with `->>`; JSONB needs `3.45.0` or later; `jsonb_each` and `jsonb_tree` need `3.51.0` or later; `json_array_insert` needs `3.53.0` or later; `json_pretty` needs `3.46.0` or later; negative `->>` index from the end needs `3.47.0` or later; nesting past 1000 levels is invalid; `json_valid(X, 6)` tests JSON5 text or JSONB plausibility.

## Traps

| Statement that looks safe | Failure it causes |
|---|---|
| `PRAGMA foreign_keys=ON;` inside `BEGIN` through `COMMIT` | change is a silent no-op and later writes skip foreign key checks, leaving orphans |
| New connection without `PRAGMA foreign_keys=ON;` then `INSERT` into a child table | insert succeeds with no parent row since enforcement defaults off per connection |
| `"active"` in a `WHERE` clause when no such column exists | double quoted text falls back to a string literal, so `col = "col"` is always true and returns every row |
| `CREATE TABLE t(code VARCHAR(10))` then long insert | value is stored whole with no truncation, unlike rigid engines |
| `PRIMARY KEY` on `TEXT` without `STRICT` or `WITHOUT ROWID` | `NULL` is accepted in the key because of the legacy `NULL` in primary key quirk, breaking identity |
| `INT PRIMARY KEY` declared to alias `ROWID` | no alias is created since only `INTEGER PRIMARY KEY` aliases `ROWID`, so expected `rowid` behavior is missing |
| `DELETE FROM t;` with no `WHERE` | removes every row, and without `RETURNING` there is no per row record of what was lost |
| `INSERT OR REPLACE` on conflict | conflicting row is deleted then inserted, delete triggers fire only with recursive triggers on, and change counters and hooks skip the deleted row |
| `INSERT OR IGNORE` on conflict | conflicting row is silently skipped with no error, hiding a broken assumption |
| `UPDATE t SET x = x + 1;` over a `UNIQUE` column | statement can fail with transient uniqueness violation depending on planner row order; update rows one at a time in key order instead |
| Aggregate with bare column outside `GROUP BY`, or `min` and `max` idiom | SQLite picks values from an arbitrary matching row, other engines reject the query, so ported logic silently changes meaning |
| `SELECT` with no `ORDER BY` used for pages | row order is arbitrary and can shift across releases and runs, breaking pagination |
| `AUTOINCREMENT` added for speed | adds `sqlite_sequence` overhead, still leaves gaps after failed inserts, fails with `SQLITE_FULL` after max `ROWID`, and is rejected on `WITHOUT ROWID` and non `INTEGER PRIMARY KEY` columns |
| `ADD COLUMN` with volatile `DEFAULT` plus an index | stored index can disagree with recomputed default, surfacing as stale expression index corruption; fix with `REINDEX EXPRESSIONS` on `3.53.0` or later |
| `VACUUM` to reclaim space | rewrites the file, needs about twice the size free, can change `ROWID` values in tables without `INTEGER PRIMARY KEY`, and fails with an open transaction |
| File copy of a live database without its `-wal` file | backup holds mixed old and new pages and can be corrupt; use `VACUUM INTO`, backup API, or `sqlite3_rsync` |
| `WAL` database on NFS, mixed locking protocols, `close` on the file from another thread, `fork` with an open connection, unlink or rename while open | locks are lost or split across names and concurrent writers corrupt the file |
| `PRAGMA synchronous=OFF;` for speed | OS may reorder writes and a power loss can corrupt the database |
| `PRAGMA writable_schema=ON;` plus hand edit of `sqlite_schema` | one typo leaves schema text unparsable and the database unreadable |
| `PRAGMA encoding='UTF-16';` after create | silently ignored since encoding is fixed at create time, later reads assume the wrong text form |
| `REFERENCES other_db.parent(id)` | foreign keys do not cross schema boundaries, so the intended parent check does not apply as written |
| `MATCH FULL` on a composite key | parsed but not enforced since every key behaves as `MATCH SIMPLE`, so `NULL` child parts skip the check |
| Single path `json_extract(doc, '$.a')` treated like MySQL | returns SQL `NULL`, `TEXT`, `INTEGER`, or `REAL` for scalars while multi path form returns a JSON array, breaking type assumptions |
| `RETURNING` used for ordering or chaining | rows come back arbitrary, trigger edits are missing, and output cannot feed another table or query |
| `ON CONFLICT DO UPDATE` expected to skip like `DO NOTHING` | `DO UPDATE` uses `ABORT`, so one bad row rolls back the whole `INSERT` |
| `COMMIT` assumed durable after return | in `WAL` with `NORMAL` a power loss can roll back a committed transaction while keeping the file consistent |
| `LIKE` for Unicode case search | only ASCII folds by default, so Unicode matches are missed unless an ICU build or custom collation is used |

## Tools and checks

| Tool | Command | Time bound | Fails with |
|---|---|---|---|
| `sqlfluff` `4.6.1` linter | `timeout 120 sqlfluff lint --dialect sqlite .` | 120 s | exit `1` when violations or unparsable files exist, exit `2` when the tool itself errors |
| `atlas migrate lint` `1.4.0` migration linter | `timeout 120 atlas migrate lint --dev-url "sqlite://file?mode=memory" --latest 1` | 120 s | non-zero exit when a check configured as an error fails |
| `atlas schema test` `1.4.0` test runner | `timeout 300 atlas schema test --env dev` | 300 s | non-zero exit when a case fails, with the failing `exec`, `catch`, `assert`, or `script` command reported |

Verify every migration with `PRAGMA integrity_check;` expecting `ok` and `PRAGMA foreign_key_check;` expecting zero rows. Run `atlas migrate hash` after editing a migration file and re-lint before review.

## Sources

- https://sqlite.org/chronology.html
- https://sqlite.org/changes.html
- https://sqlite.org/releaselog/3_55_0.html
- https://sqlite.org/releaselog/3_54_0.html
- https://sqlite.org/releaselog/3_53_0.html
- https://sqlite.org/releaselog/3_38_0.html
- https://sqlite.org/releaselog/3_37_0.html
- https://sqlite.org/releaselog/3_35_0.html
- https://sqlite.org/releaselog/3_27_0.html
- https://sqlite.org/releaselog/3_26_0.html
- https://sqlite.org/releaselog/3_25_0.html
- https://endoflife.date/api/sqlite.json
- https://sqlite.org/lts.html
- https://sqlite.org/download.html
- https://sqlite.org/quirks.html
- https://sqlite.org/stricttables.html
- https://sqlite.org/datatype3.html
- https://sqlite.org/foreignkeys.html
- https://sqlite.org/lang_altertable.html
- https://sqlite.org/wal.html
- https://sqlite.org/lang_vacuum.html
- https://sqlite.org/backup.html
- https://sqlite.org/rsync.html
- https://sqlite.org/pragma.html
- https://sqlite.org/compile.html
- https://sqlite.org/c3ref/c_dbconfig_defensive.html
- https://sqlite.org/c3ref/busy_timeout.html
- https://sqlite.org/c3ref/busy_handler.html
- https://sqlite.org/c3ref/setlk_timeout.html
- https://sqlite.org/c3ref/interrupt.html
- https://sqlite.org/c3ref/set_authorizer.html
- https://sqlite.org/c3ref/open.html
- https://sqlite.org/uri.html
- https://sqlite.org/lang_transaction.html
- https://sqlite.org/transactional.html
- https://sqlite.org/lockingv3.html
- https://sqlite.org/howtocorrupt.html
- https://sqlite.org/lang_returning.html
- https://sqlite.org/lang_upsert.html
- https://sqlite.org/json1.html
- https://sqlite.org/lang_conflict.html
- https://sqlite.org/lang_attach.html
- https://sqlite.org/lang_detach.html
- https://sqlite.org/lang_delete.html
- https://sqlite.org/lang_createindex.html
- https://sqlite.org/autoinc.html
- https://sqlite.org/faq.html
- https://sqlite.org/cli.html
- https://docs.sqlfluff.com/en/stable/reference/dialects/sqlite
- https://docs.sqlfluff.com/en/stable/usage/cli
- https://atlasgo.io/concepts/url
- https://atlasgo.io/concepts/dev-database
- https://atlasgo.io/versioned/lint
- https://atlasgo.io/lint/analyzers
- https://atlasgo.io/cli-reference
- https://atlasgo.io/testing
- https://atlasgo.io/skills/atlas/references/lint.md
- https://atlasgo.io/skills/atlas/references/testing.md
