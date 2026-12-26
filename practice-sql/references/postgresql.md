# PostgreSQL

Grounded on 2026-12-12; the `sqlfluff` version was rechecked on 2026-12-22.

## Versions and support

PostgreSQL ships one major release roughly once a year and supports each major for five years. There is no LTS channel. Minor upgrades need only a binary swap and restart; major upgrades require `pg_upgrade`, logical replication, or a dump and restore. Target the project's pinned major plus its latest minor release. Check a named server's exact version with `SELECT version();`.

| Line | Latest patch | Released | Supported until | Source |
|---|---|---|---|---|
| 19 | 19.0 | 2026-11-19 | 2031-11-19 | https://www.postgresql.org/support/versioning/ |
| 18 | 18.7 | 2025-09-25 | 2030-11-14 | https://www.postgresql.org/support/versioning/ |
| 17 | 17.12 | 2024-09-26 | 2029-11-08 | https://www.postgresql.org/support/versioning/ |
| 16 | 16.16 | 2023-09-14 | 2028-11-09 | https://www.postgresql.org/support/versioning/ |
| 15 | 15.20 | 2022-10-13 | 2027-11-11 | https://www.postgresql.org/support/versioning/ |
| 14 and older | 14.25 final | 2021-09-30 | 2026-11-12 (unsupported) | https://endoflife.date/api/postgresql.json |

## What changed

| Area | Stale form | Current form | Version |
|---|---|---|---|
| Time-ordered UUID keys | `gen_random_uuid()` (scatters B-tree inserts) | `uuidv7()` (`uuidv4()` alias added for v4) | 18 |
| Generated columns | `STORED` by habit | omit storage keyword to get default `VIRTUAL` (built-in functions and types only; never rewrites on `ADD COLUMN`) | 18 |
| NULL in unique keys | plain `UNIQUE` (allows multiple NULLs) | `UNIQUE NULLS NOT DISTINCT` | 15 |
| Temporal range rules | application overlap checks | temporal `PRIMARY KEY` / `UNIQUE` (`WITHOUT OVERLAPS`) and `FOREIGN KEY` (`PERIOD`) | 18 |
| Non-blocking `NOT NULL` | `CHECK (col IS NOT NULL) NOT VALID`, validate, then `SET NOT NULL` | `ALTER TABLE ... ADD CONSTRAINT ... NOT NULL col NOT VALID`, then `VALIDATE CONSTRAINT`; pre-18 servers still use the validated `CHECK` path | 18 |
| Partitioned `NOT VALID` FK | one-step blocking `ADD FOREIGN KEY` | `ADD CONSTRAINT ... FOREIGN KEY ... NOT VALID` on partitioned tables | 18 |
| Unenforced constraints | dropping constraints during loads | `NOT ENFORCED` on `FOREIGN KEY` and `CHECK`; `ALTER CONSTRAINT ... [NOT] ENFORCED` for `CHECK` | 18, 19 |
| Get-or-create | read + insert, or `DO NOTHING` + second `SELECT` | `INSERT ... ON CONFLICT (key) DO SELECT ... RETURNING *` (`RETURNING` required; supports `FOR UPDATE`/`SHARE`) | 19 |
| Sync with deletes | separate `DELETE` and `INSERT` loops | `MERGE` with `WHEN NOT MATCHED BY SOURCE` | 15 (`MERGE`), 17 (`BY SOURCE`) |
| Rows touched by `MERGE` | follow-up query | `MERGE ... RETURNING merge_action(), ...` | 17 |
| Old and new DML values | pre-read before `UPDATE`/`DELETE` | `RETURNING WITH (OLD AS o, NEW AS n) o.col, n.col` | 18 |
| Window NULL skipping | manual lateral or subquery filter | `IGNORE NULLS` / `RESPECT NULLS` on `lead`, `lag`, `first_value`, `last_value`, `nth_value` | 19 |
| JSON unnesting and assembly | application loops and text assembly | `JSON_TABLE()` (17) and SQL/JSON constructors (16) | 16, 17 |
| Empty `json_array()` result | returned `NULL` on zero rows | returns empty JSON array `[]` | 19 |
| JSON export and partitioned `COPY` | text concatenation; `COPY (SELECT ...)` for partitions | `COPY ... TO ... (FORMAT json, FORCE_ARRAY)` (output only); `COPY TO` directly on partitioned tables | 19 |
| `COPY FROM` bad-row handling | aborting whole load; `\.` ending CSV input | `ON_ERROR ignore` (17) with `REJECT_LIMIT` (18), or `ON_ERROR SET_NULL` (19); server no longer treats `\.` as CSV EOF (18); `COPY FROM ... WHERE` disallows system columns (19) | 17, 18, 19 |
| Reversed multicolumn indexes | duplicate reversed B-tree index | B-tree skip scans use trailing columns when leading columns are unconstrained | 18 |
| Table bloat compaction | `VACUUM FULL` (deprecated in 19) or `CLUSTER` | `REPACK` or `REPACK (CONCURRENTLY)` (not MVCC-safe; full/concurrent/partitioned forms forbid transaction blocks) | 19 |
| `EXPLAIN` diagnostics | `EXPLAIN (ANALYZE, BUFFERS)` manually | `EXPLAIN ANALYZE` includes `BUFFERS` by default (18); `WAL` requires `ANALYZE` (13); `MEMORY` and `SERIALIZE` (17); `IO` for async I/O (19) | 17, 18, 19 |
| Lock wait logging | `log_lock_waits = off` | `log_lock_waits = on` by default | 19 |
| String literal escaping | `standard_conforming_strings = off` and `escape_string_warning` | `standard_conforming_strings` forced `on`; `escape_string_warning` removed; use `E'...'` for escapes and dollar-quoting for bodies | 19 |
| Password authentication | `md5` hashes | `scram-sha-256`; 18 deprecates `md5` on role changes and 19 warns on successful `md5` auth | 18, 19 |
| JIT compilation | `jit = on` by default | `jit = off` by default; enable only when large analytical plans prove a win | 19 |
| TOAST compression default | `default_toast_compression = pglz` | `lz4` by default when built with `--with-lz4` | 19 |
| Async I/O worker settings | `io_workers` (added in 18) | removed; replaced by `io_min_workers`, `io_max_workers`, `io_worker_idle_timeout`, `io_worker_launch_interval` | 19 |
| Lock table default | `max_locks_per_transaction = 64` | default `128`; lock allocation changed so double prior custom values to keep prior capacity | 19 |
| Standby read-your-writes | client retry loops on lag | `WAIT FOR LSN 'lsn'` with `standby_replay` (`NO_THROW` reports outcome instead of erroring) | 19 |
| Data checksums at init | off by default in `initdb` | enabled by default in `initdb` (`--no-data-checksums` to match non-checksum clusters during `pg_upgrade`) | 18 |
| Read-only FDW propagation | `READ ONLY` ignored by `postgres_fdw` | `READ ONLY` and `DEFERRABLE` pass through to `postgres_fdw` sessions, blocking remote writes | 19 |
| Maintenance `search_path` | inherited caller `search_path` | forced to `pg_catalog, pg_temp` during `VACUUM`, `ANALYZE`, `CLUSTER`, `CREATE INDEX`, `REINDEX`, `REFRESH MATERIALIZED VIEW`, `REPACK` | 17 |
| Transaction duration bound | no total-transaction timeout | `transaction_timeout` terminates sessions whose transaction exceeds the limit | 17 |
| Public schema default | `PUBLIC` held `CREATE` on `public` | `CREATE` on schema `public` revoked from `PUBLIC` by default | 15 |
| Hard errors and renames | unlogged partitioned tables; `RESTRICT` FK SQLSTATE `23503`; `VACUUM`/`ANALYZE` parent-only; `old_snapshot_threshold`; `db_user_namespace`; `blk_read_time`/`blk_write_time` in `pg_stat_statements`; CR/LF in DB/role/tablespace names; `btree_gist` `inet`/`cidr` opclasses | unlogged partitioned tables error (18); `RESTRICT` FK raises `23001` (18); `VACUUM`/`ANALYZE` recurse unless `ONLY` (18); `old_snapshot_threshold` and `db_user_namespace` removed (17); `shared_blk_read_time`/`shared_blk_write_time` (17); CR/LF disallowed (19); core GiST replaces `btree_gist` `inet`/`cidr` (19) | 17, 18, 19 |

## Safeguards on this engine

### Target database, isolation, and privileges

- Checking the connected database, role, and isolation level before running any write or DDL:

```sql
SELECT current_database(), current_user;
SHOW transaction_isolation;
```

PostgreSQL defaults to `READ COMMITTED`, treats `READ UNCOMMITTED` as `READ COMMITTED`, and supports `REPEATABLE READ` and `SERIALIZABLE` (plus `SERIALIZABLE READ ONLY DEFERRABLE` for long reports and backups).

- Verifying a role holds no write or DDL grants on a target schema or table:

```sql
SELECT has_schema_privilege('public', 'CREATE') AS can_create_in_public,
       has_table_privilege('myschema.mytable', 'INSERT, UPDATE, DELETE, TRUNCATE') AS can_write_table;
```

### Statement, lock, and idle transaction timeouts

All four client timeouts default to `0` (disabled). Never set `lock_timeout`, `statement_timeout`, or `transaction_timeout` globally in `postgresql.conf`; set them per migration session or per application role via `ALTER ROLE`.

- Set `lock_timeout` strictly shorter than `statement_timeout` (otherwise `statement_timeout` fires first). `lock_timeout` bounds each lock acquisition attempt, preventing a waiting DDL statement from stalling all queued readers and writers.
- Set `idle_in_transaction_session_timeout` on application and migration roles to kill idle open transactions that hold locks and block `VACUUM` from reclaiming dead tuples.
- On PostgreSQL 17+, set `transaction_timeout` when a bounded total transaction lifetime is needed; if shorter than or equal to `statement_timeout` or `idle_in_transaction_session_timeout`, the shorter limit wins.

```sql
SET lock_timeout = '2s';
SET statement_timeout = '30s';
SET idle_in_transaction_session_timeout = '60s';
```

Run migration scripts with `psql -X -v ON_ERROR_STOP=1 -1 -f migration.sql "$DATABASE_URL"`. `-X` ignores `~/.psqlrc`, `ON_ERROR_STOP=1` exits `3` at the first SQL error instead of continuing, and `-1` wraps the file in a single transaction (omit `-1` for commands disallowed in a transaction block). Raise application errors with `RAISE EXCEPTION '...' USING ERRCODE = '...'` so callers match SQLSTATE instead of message text.

### Transactional DDL and commands disallowed in a transaction

Most PostgreSQL DDL (`CREATE TABLE`, `ALTER TABLE`, `DROP TABLE`, non-concurrent `CREATE INDEX`, non-concurrent `DROP INDEX`) runs transactionally and rolls back cleanly on error. These commands cannot run inside a transaction block (including `psql -1`) and must run in their own autocommit migration step:

- `CREATE INDEX CONCURRENTLY` and `DROP INDEX CONCURRENTLY`
- `REINDEX ... CONCURRENTLY`, `REINDEX SCHEMA`, `REINDEX DATABASE`, `REINDEX SYSTEM`, and `REINDEX` on any partitioned table or partitioned index
- `REPACK (CONCURRENTLY)`, `REPACK` with no table name, `REPACK (ANALYZE)`, and `REPACK` on a partitioned table
- `ALTER TABLE ... DETACH PARTITION ... CONCURRENTLY`
- `VACUUM` (any form)
- `CREATE DATABASE` and `ALTER SYSTEM`

`ALTER TYPE ... ADD VALUE` can run inside a transaction block, but the newly added enum value cannot be referenced in the same transaction until after `COMMIT` (except when the enum type was created in the same transaction, since PostgreSQL 17).

### Lock levels and online schema changes

An `ACCESS EXCLUSIVE` lock conflicts with every lock mode, including `ACCESS SHARE` (`SELECT`). Even a fast metadata-only `ACCESS EXCLUSIVE` request blocks all subsequent readers and writers while it sits in the lock queue behind one slow query. Multiple actions in one `ALTER TABLE` acquire the strictest lock needed by any action.

| Statement | Lock acquired | Blocks reads | Blocks writes |
|---|---|---|---|
| `DROP TABLE`, `TRUNCATE`, `VACUUM FULL`, `CLUSTER`, non-concurrent `REPACK`, non-concurrent `REFRESH MATERIALIZED VIEW`, non-concurrent `DROP INDEX` (on table), most `ALTER TABLE` forms | `ACCESS EXCLUSIVE` | yes | yes |
| `REINDEX` (non-concurrent) | `ACCESS EXCLUSIVE` on index, `SHARE` on table | yes (planner locks every index) | yes |
| `CREATE INDEX` (non-concurrent) | `SHARE` | no | yes |
| `ALTER TABLE ... ADD FOREIGN KEY`, `CREATE TRIGGER`, `ENABLE`/`DISABLE TRIGGER` | `SHARE ROW EXCLUSIVE` (on both tables for FK) | no | yes |
| `REFRESH MATERIALIZED VIEW CONCURRENTLY` | `EXCLUSIVE` | no (plain `SELECT` runs) | yes |
| `CREATE INDEX CONCURRENTLY`, `REINDEX CONCURRENTLY`, `ALTER TABLE ... VALIDATE CONSTRAINT`, `ALTER TABLE ... SET STATISTICS`, `ALTER TABLE ... ATTACH PARTITION` (parent only), `ALTER TABLE ... DETACH PARTITION ... CONCURRENTLY` (parent only), `VACUUM` (no `FULL`/truncation), `ANALYZE` | `SHARE UPDATE EXCLUSIVE` | no | no |
| `REPACK (CONCURRENTLY)` | `SHARE UPDATE EXCLUSIVE`, then brief `ACCESS EXCLUSIVE` for file swap | brief swap only | brief swap only |

Follow these patterns on live tables, always guarded by `SET lock_timeout`:

- Adding a column with a default: a non-volatile `DEFAULT` (or `NULL`) is metadata-only and does not rewrite the table; it still requires a brief `ACCESS EXCLUSIVE` lock. A volatile `DEFAULT` (such as `clock_timestamp()`), a `STORED` generated column, an `IDENTITY` column, or a constrained domain rewrites the entire table and all indexes under `ACCESS EXCLUSIVE` and needs up to double the disk space. A `VIRTUAL` generated column (default in 18+) never rewrites the table.
- Adding `NOT NULL` without a blocking scan: on PostgreSQL 18+, add as `NOT VALID` and then validate. On PostgreSQL 17 and earlier (and valid on all supported lines), add a `NOT VALID` `CHECK`, validate it under `SHARE UPDATE EXCLUSIVE`, then run `SET NOT NULL` (which skips the full scan when a valid `CHECK` proves non-null) and drop the `CHECK` in a separate `ALTER TABLE`.

```sql
-- PostgreSQL 18+:
SET lock_timeout = '2s';
ALTER TABLE orders ADD CONSTRAINT orders_customer_id_nn NOT NULL customer_id NOT VALID;
RESET lock_timeout;
ALTER TABLE orders VALIDATE CONSTRAINT orders_customer_id_nn;

-- PostgreSQL 17 and earlier:
SET lock_timeout = '2s';
ALTER TABLE orders ADD CONSTRAINT orders_customer_id_nn CHECK (customer_id IS NOT NULL) NOT VALID;
RESET lock_timeout;
ALTER TABLE orders VALIDATE CONSTRAINT orders_customer_id_nn;
SET lock_timeout = '2s';
ALTER TABLE orders ALTER COLUMN customer_id SET NOT NULL;
ALTER TABLE orders DROP CONSTRAINT orders_customer_id_nn;
```

- Adding foreign keys and `CHECK` constraints: use two steps so validation runs under `SHARE UPDATE EXCLUSIVE` (plus `ROW SHARE` on the referenced table for FKs) instead of locking out writers during the scan.

```sql
SET lock_timeout = '2s';
ALTER TABLE orders
  ADD CONSTRAINT orders_customer_fk FOREIGN KEY (customer_id)
  REFERENCES customers (id) NOT VALID;
RESET lock_timeout;
ALTER TABLE orders VALIDATE CONSTRAINT orders_customer_fk;
```

- Adding `UNIQUE` or `PRIMARY KEY` without blocking writes: build `CREATE UNIQUE INDEX CONCURRENTLY` outside a transaction, then run `ALTER TABLE ... ADD CONSTRAINT ... UNIQUE USING INDEX idx` (or `PRIMARY KEY USING INDEX idx` after columns are already `NOT NULL`; not supported on partitioned tables).
- Partitioned table indexes: `CREATE INDEX CONCURRENTLY` and `DROP INDEX CONCURRENTLY` are unsupported on partitioned tables. Create the parent definition with `CREATE INDEX idx ON ONLY parent (col)`, build matching indexes with `CREATE INDEX CONCURRENTLY` on each partition, and attach each with `ALTER INDEX idx ATTACH PARTITION child_idx` (or build on every partition concurrently first, then run non-concurrent `CREATE INDEX` on the parent, which attaches matching partition indexes as metadata-only).

### Invalid indexes after a failed concurrent build

If `CREATE INDEX CONCURRENTLY` or `REINDEX CONCURRENTLY` fails (deadlock, timeout, uniqueness violation), PostgreSQL leaves an `INVALID` index (`pg_index.indisvalid = false`). Queries ignore it, writes still pay update overhead, `REPACK` refuses the table, and a unique index that failed during its second scan still enforces uniqueness on subsequent writes.

Find invalid or not-ready indexes before retrying or running `REPACK`:

```sql
SELECT n.nspname AS schema_name,
       c.relname AS index_name,
       t.relname AS table_name,
       i.indisvalid,
       i.indisready
FROM pg_index i
JOIN pg_class c ON c.oid = i.indexrelid
JOIN pg_class t ON t.oid = i.indrelid
JOIN pg_namespace n ON n.oid = c.relnamespace
WHERE NOT i.indisvalid OR NOT i.indisready;
```

Recover by running `DROP INDEX CONCURRENTLY schema_name.index_name;` outside a transaction and repeating `CREATE INDEX CONCURRENTLY`, or rebuild a single invalid index with `REINDEX INDEX CONCURRENTLY schema_name.index_name;` (only `REINDEX INDEX` supports concurrent rebuild of an invalid index). After a failed `REINDEX CONCURRENTLY`, an invalid index ending in `_ccnew` is the failed replacement (drop it and retry `REINDEX CONCURRENTLY`); an invalid index ending in `_ccold` is the old index after a successful swap (drop it directly).

### Safe-update guards and row previews

PostgreSQL has no `sql_safe_updates` switch. An `UPDATE` or `DELETE` without a `WHERE` clause modifies or deletes every row immediately. Before running destructive or bulk DML:

1. Check the exact predicate with `SELECT count(*)` and sample key columns first.
2. Wrap interactive bulk writes and write-path `EXPLAIN ANALYZE` in `BEGIN; ... RETURNING ...; ROLLBACK;` to verify the exact affected row count and query plan before committing.

```sql
BEGIN;
WITH deleted AS (
  DELETE FROM sessions
  WHERE expires_at < now() - interval '30 days'
  RETURNING id
)
SELECT count(*) FROM deleted;
ROLLBACK;
```

### Backup and snapshot verification before destructive changes

Before dropping tables, dropping columns, rewriting types, or running bulk deletes, take and verify a backup:

- Single database logical backup: use `pg_dump` custom format (`-Fc`, compressed, supports selective restore) with `--lock-wait-timeout` so the dump fails fast instead of queuing behind DDL. Verify the archive table of contents with `pg_restore --list`, then test-restore into a scratch database with `--exit-on-error` (default `pg_restore` continues on errors and only prints an error count at the end). Use `--single-transaction` for small restores or `--transaction-size=1000` for large restores to avoid exhausting the lock table. `pg_dump` omits cluster-wide roles and tablespaces; dump those separately with `pg_dumpall`.

```sh
timeout 600 pg_dump -Fc --lock-wait-timeout=10s -f pre_migration.dump "$DATABASE_URL"
pg_restore --list pre_migration.dump > /dev/null
timeout 600 pg_restore --exit-on-error --single-transaction -d "$SCRATCH_URL" pre_migration.dump
```

- Physical cluster backup: take with `pg_basebackup` and verify manifest, file set, checksums, and WAL parseability with `pg_verifybackup --exit-on-error /path/to/backup` (supports plain and tar formats in PostgreSQL 18+). `pg_verifybackup` does not replace periodic startup test restores.

### Read-only sessions and least-privilege roles

- Session guard: run read-only investigations inside `BEGIN READ ONLY;` or set `default_transaction_read_only = on` on the role (`ALTER ROLE analyst SET default_transaction_read_only = on;`). A read-only transaction rejects `INSERT`, `UPDATE`, `DELETE`, `MERGE`, `COPY FROM` on non-temporary tables, all `CREATE`/`ALTER`/`DROP`, `TRUNCATE`, `GRANT`/`REVOKE`, and write-path `EXPLAIN ANALYZE`; in PostgreSQL 19 it also blocks writes through `postgres_fdw`.
- Privilege boundary: `default_transaction_read_only` is a guard against mistakes, not a security boundary, because a session can run `SET default_transaction_read_only = off` or `BEGIN READ WRITE`. Enforce read-only access with privileges: grant `pg_read_all_data` (grants `SELECT` on all tables, views, sequences, and in PG 19 large objects, while respecting RLS unless `BYPASSRLS` is set) or grant only `USAGE` on specific schemas and `SELECT` on specific tables.
- Least privilege for operations: never run apps, migrations, or fuzzers as `SUPERUSER`. Grant `pg_maintain` (or per-table `MAINTAIN`, PG 17+) for `VACUUM`, `ANALYZE`, `REINDEX`, `CLUSTER`, `REPACK`, `REFRESH MATERIALIZED VIEW`, and `LOCK TABLE`, and grant `pg_monitor` for observability. On databases upgraded from PostgreSQL 14 or earlier, run `REVOKE CREATE ON SCHEMA public FROM PUBLIC;`.

## Traps

- Lock queue starvation behind a waiting `ACCESS EXCLUSIVE` DDL: even a metadata-only `ALTER TABLE` blocks every new `SELECT` while waiting for one long-running query to finish; without `lock_timeout`, the table stalls completely.
- `ALTER TABLE ... SET NOT NULL` and `DROP CONSTRAINT` in one statement: dropping the proving `CHECK` constraint in the same `ALTER TABLE` disables the scan-skip optimization and triggers a full table scan under `ACCESS EXCLUSIVE`.
- `ALTER TABLE ... DROP COLUMN` does not shrink the table: it marks the column invisible and leaves old row bytes on disk until rows are updated or the table is rewritten.
- `EXPLAIN ANALYZE` on `INSERT`, `UPDATE`, `DELETE`, or `MERGE`: `ANALYZE` executes the write and persists it unless wrapped in `BEGIN ... ROLLBACK`.
- `REPACK (CONCURRENTLY)` and rewriting `ALTER TABLE` forms are not MVCC-safe: concurrent transactions holding a snapshot taken before the rewrite see an empty table after commit.
- `DROP INDEX CONCURRENTLY` restrictions: fails inside a transaction block (`psql -1`), on partitioned tables, with multiple index names, with `CASCADE`, or on indexes backing `UNIQUE`/`PRIMARY KEY` constraints (use `ALTER TABLE ... DROP CONSTRAINT`).
- Failed `CREATE UNIQUE INDEX CONCURRENTLY` during scan 2: the resulting `INVALID` index is ignored by queries yet still enforces uniqueness on new writes and slows updates until dropped or reindexed.
- `VACUUM` trailing-page truncation: default `VACUUM` (without `FULL`) takes an `ACCESS EXCLUSIVE` lock at the end to truncate empty trailing pages; pass `VACUUM (TRUNCATE off)` or set `vacuum_truncate = off` on contended tables to prevent lock spikes.
- `ON CONFLICT ... DO UPDATE` cardinality error: a conflict target is required for `DO UPDATE` and `DO SELECT` (optional for `DO NOTHING`), and `DO UPDATE` raises an error if one statement tries to update the same target row twice.
- `COPY ... FORMAT json` null ambiguity: writes SQL `NULL` and the JSON literal `null` identically, losing the distinction when exporting `jsonb` columns.
- `ALTER TYPE ... ADD VALUE` inside a transaction: succeeds, but using the new label before `COMMIT` raises an error (unless the enum type was created in the same transaction, PG 17+).
- Session advisory lock with `LIMIT`: `SELECT pg_advisory_lock(id) FROM t WHERE ... LIMIT 100` can evaluate `pg_advisory_lock` before `LIMIT`, leaving extra locks held until session end; apply `LIMIT` inside a subquery first.
- `session_replication_role = 'replica'` disables foreign keys: PostgreSQL implements foreign keys as triggers, so `replica` mode skips all referential checks and can silently leave broken references.
- Parallel `pg_dump -j` colliding with DDL: worker connections take `ACCESS SHARE NOWAIT` and abort the entire dump if another session queues an exclusive lock behind the leader's shared lock.
- Unqualified functions in expression indexes or materialized views (PG 17+): maintenance commands force `search_path = 'pg_catalog, pg_temp'`, causing functions that rely on `public` or custom schemas to fail during `CREATE INDEX`, `REINDEX`, `VACUUM`, `ANALYZE`, `REPACK`, or `REFRESH MATERIALIZED VIEW` unless they qualify names or set `SET search_path`.
- `pg_restore -t` differs from `pg_dump -t`: `pg_restore -t` accepts no wildcards or schema prefix and restores only the table, omitting subsidiary objects such as indexes.

## Tools and checks

Run each check under `timeout`, preferring the repository's `Makefile` or `Justfile` targets when present.

| Role | Tool and version | Command | Exit status |
|---|---|---|---|
| SQL formatter and linter | `sqlfluff` 4.6.1 (`--dialect postgres`) | `timeout 120 sqlfluff lint --dialect postgres .` | `0` clean; `1` lint violations or parse errors; `2` config or tool error |
| Migration linter | `squawk` 2.75.0 (2026-12-07, Apache-2.0 OR MIT) | `timeout 60 squawk --pg-version 19.0 migrations/*.sql` | No numeric exit map is published. Unmatched path patterns exit with an error unless `--no-error-on-unmatched-pattern` is set. Output style follows `--reporter` (`tty`, `gcc`, `json`, `gitlab`). |
| Schema diff and migration linter | Atlas CLI 1.4.0 (`atlas schema diff`, `atlas migrate lint`) | `timeout 120 atlas migrate lint --dir file://migrations --dev-url "docker://postgres/19/dev"` | non-zero exit when a check configured as an error fails (set `error = true` in project config; `--dev-url` must point at an empty scratch database) |
| Database invariant tests | `pgTAP` 1.3.4 (2025-10-04) with `pg_prove` | `timeout 300 pg_prove -d "$DATABASE_URL" --ext .sql t/*.sql` | `0` all TAP assertions passed; non-zero on failed assertions, plan/`finish()` mismatch, or `psql` error (never pass `--ignore-exit`) |
| Script execution | `psql` 19.0 | `timeout 60 psql -X -v ON_ERROR_STOP=1 -1 -f migration.sql "$DATABASE_URL"` | `0` clean; `1` fatal client error; `2` broken connection; `3` SQL error with `ON_ERROR_STOP`. Drop `-1` for a file that holds `CREATE INDEX CONCURRENTLY` or another command barred from a transaction block |
| Crash fuzzer | `sqlsmith` 1.5 (2026-05-15, GPL-3.0) | run under `timeout` as an underprivileged role after schema or extension changes, because generated queries can call side-effecting functions such as `pg_terminate_backend` (`--target` names the database; `--verbose` prints progress and error reports) | crashes or backend disconnects in its progress log are findings |

Enable these `squawk` rules via `--include` or `.squawk.toml` (`included_rules`): `prefer-identity`, `prefer-text-field`, `ban-char-field`, `prefer-timestamptz`, `prefer-bigint-over-int`, `constraint-missing-not-valid`, `require-concurrent-index-creation`, `require-concurrent-index-deletion`, `require-concurrent-reindex`, `require-lock-timeout`, `require-statement-timeout`, `adding-not-nullable-field`, `changing-column-type`, `renaming-column`, `ban-drop-column`, `ban-drop-table`, and `transaction-nesting`. Pass `--assume-in-transaction` when the migration runner wraps each file in a transaction, and `--pg-version` set to the project's target server.

`pgTAP` installs via `CREATE EXTENSION IF NOT EXISTS pgtap;` and `pg_prove` ships in the `TAP::Parser::SourceHandler::pgTAP` CPAN distribution; prefer `throws_ok` and `col_type_is` invariant assertions over `pg_regress` expected-output files. For PL/pgSQL and SQL script error channels, raise errors with `RAISE EXCEPTION '...' USING ERRCODE = '...'` and execute scripts with `psql -X -v ON_ERROR_STOP=1`.

## Sources

- https://www.postgresql.org/support/versioning/
- https://endoflife.date/api/postgresql.json
- https://www.postgresql.org/docs/release/17.0/
- https://www.postgresql.org/docs/release/18.0/
- https://www.postgresql.org/docs/release/19.0/
- https://www.postgresql.org/docs/19/explicit-locking.html
- https://www.postgresql.org/docs/19/runtime-config-client.html
- https://www.postgresql.org/docs/19/sql-altertable.html
- https://www.postgresql.org/docs/19/sql-createindex.html
- https://www.postgresql.org/docs/19/sql-dropindex.html
- https://www.postgresql.org/docs/19/sql-reindex.html
- https://www.postgresql.org/docs/19/sql-repack.html
- https://www.postgresql.org/docs/19/sql-vacuum.html
- https://www.postgresql.org/docs/19/sql-altertype.html
- https://www.postgresql.org/docs/19/sql-createdatabase.html
- https://www.postgresql.org/docs/19/sql-altersystem.html
- https://www.postgresql.org/docs/19/sql-set-transaction.html
- https://www.postgresql.org/docs/19/catalog-pg-index.html
- https://www.postgresql.org/docs/19/predefined-roles.html
- https://www.postgresql.org/docs/19/functions-info.html
- https://www.postgresql.org/docs/19/ddl-schemas.html
- https://www.postgresql.org/docs/19/app-psql.html
- https://www.postgresql.org/docs/19/app-pgdump.html
- https://www.postgresql.org/docs/19/app-pgrestore.html
- https://www.postgresql.org/docs/19/app-pgverifybackup.html
- https://docs.sqlfluff.com/en/stable/reference/cli/
- https://docs.sqlfluff.com/en/stable/usage/cli
- https://squawkhq.com/docs/cli
- https://atlasgo.io/versioned/lint
- https://pgtap.org/pg_prove.html
- https://github.com/sbdchd/squawk
- https://squawkhq.com/docs/cli
- https://pypi.org/pypi/squawk-cli/json
- https://github.com/anse1/sqlsmith
- https://github.com/anse1/sqlsmith/releases
