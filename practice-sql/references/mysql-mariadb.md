# MySQL and MariaDB

Grounded on 2026-12-12.

## Versions and support

| Line | Latest patch | Released | Supported until | Source |
|---|---|---|---|---|
| MySQL 9.7 (LTS) | 9.7.4.1 (2026-11-24) | 2026-04-21 | active support 2031-04-30; EOL 2034-04-30 | https://dev.mysql.com/doc/relnotes/mysql/9.7/en/ and endoflife.date `api/mysql.json` |
| MySQL 8.4 (LTS) | 8.4.13.1 (2026-11-24) | 2024-04-30 | active support 2029-04-30; EOL 2032-04-30 | https://dev.mysql.com/doc/relnotes/mysql/8.4/en/ and endoflife.date `api/mysql.json` |
| MySQL 26.10 (Innovation) | 26.10.0.1 (2026-11-24) | 2026-10-20 | next Innovation release (no fixed end date listed) | https://dev.mysql.com/doc/relnotes/mysql/26.10/en/ and endoflife.date `api/mysql.json` |
| MySQL 8.0 and 9.6 | 8.0.46 / 9.6.1 | 2018-04-19 / 2026-01-20 | unsupported (8.0 EOL 2026-04-30; 9.6 EOL 2026-04-21) | endoflife.date `api/mysql.json` |
| MariaDB 12.3 (LTS) | 12.3.4 (2026-11-16) | 2026-05-28 | community 2029-06-12; enterprise 2031-11-03; extended 2034-11-03 | https://mariadb.org/mariadb/all-releases/ and https://mariadb.org/about/ |
| MariaDB 11.8 (LTS) | 11.8.10 (2026-11-16) | 2025-06-04 | community 2028-06-04; enterprise 2030-10-22; extended 2033-10-22 | https://mariadb.org/mariadb/all-releases/ and https://mariadb.org/about/ |
| MariaDB 11.4 (LTS) | 11.4.14 (2026-11-16) | 2024-05-29 | community 2029-05-29; enterprise 2030-01-16; extended 2033-01-16 | https://mariadb.org/mariadb/all-releases/ and https://mariadb.org/about/ |
| MariaDB 10.11 (LTS) | 10.11.20 (2026-11-16) | 2023-02-16 | community 2028-02-16 | https://mariadb.org/mariadb/all-releases/ and https://mariadb.org/about/ |
| MariaDB 13.1 (rolling) | 13.1.2 (2026-11-23) | 2026-09 | community Q1 2027 (endoflife.date: 2027-03-31) | https://mariadb.org/about/ and endoflife.date `api/mariadb.json` |
| MariaDB 10.6 (LTS) | 10.6.28 (2026-08-13) | 2021-07-06 | community ended 2026-07-06; extended 2029-08-23 | https://mariadb.org/about/ and endoflife.date `api/mariadb.json` |

MySQL `VERSION()` returns the three-part compatibility number. On MySQL 8.4.13+, 9.7.4+, and 26.10+, read the four-part exact release (such as `9.7.4.1`) with `SELECT VERSION_WITH_UPDATE();` or `mysqld --version-with-update`.

## What changed

| Area | Stale form | Current form | Version |
|---|---|---|---|
| MySQL replication source SQL | `CHANGE MASTER TO`, `SHOW MASTER STATUS`, `RESET MASTER`, `PURGE MASTER LOGS` | `CHANGE REPLICATION SOURCE TO`, `SHOW BINARY LOG STATUS`, `RESET BINARY LOGS AND GTIDS`, `PURGE BINARY LOGS` (old forms are syntax errors) | MySQL 8.4 |
| MySQL replica SQL | `START SLAVE`, `STOP SLAVE`, `SHOW SLAVE STATUS`, `RESET SLAVE` | `START REPLICA`, `STOP REPLICA`, `SHOW REPLICA STATUS`, `RESET REPLICA` (old forms are syntax errors) | MySQL 8.4 |
| MySQL binary log expiry | `expire_logs_days` | `binlog_expire_logs_seconds` (`expire_logs_days` raises an error) | MySQL 8.4 |
| MySQL native password plugin | `mysql_native_password` enabled by default | disabled by default; requires `--mysql-native-password=ON` if legacy clients still depend on it | MySQL 8.4.0 |
| MySQL default auth setting | `default_authentication_plugin` | `authentication_policy` (`default_authentication_plugin` removed) | MySQL 8.4.0 |
| MySQL host cache reset | `FLUSH HOSTS` | `TRUNCATE TABLE performance_schema.host_cache` or `mysqladmin flush-hosts` | MySQL 8.4 |
| MySQL `AUTO_INCREMENT` on floats | `FLOAT` or `DOUBLE` with `AUTO_INCREMENT` | hard error `ER_WRONG_FIELD_SPEC`; upgrades from 8.0 fail until converted | MySQL 8.4.0 |
| MySQL nonstandard foreign keys | foreign keys referencing non-unique or partial keys | rejected with `ER_WARN_DEPRECATED_NON_STANDARD_KEY` unless `restrict_fk_on_non_standard_key = OFF` | MySQL 8.4.0 |
| MySQL partition key index prefixes | prefix columns in key partitioning (warning only) | hard error in `CREATE TABLE` and `ALTER TABLE` | MySQL 8.4.0 |
| MySQL InnoDB defaults | `innodb_adaptive_hash_index = ON`, `innodb_io_capacity = 200`, `innodb_log_buffer_size = 16 MiB`, `innodb_change_buffering = all` | `OFF`, `10000`, `64 MiB`, `none` | MySQL 8.4.0 |
| MySQL removed utilities and privileges | `mysqlpump`, `mysql_upgrade`, `SET_USER_ID` | `mysqldump` or MySQL Shell dump utilities; `SET_ANY_DEFINER` and `ALLOW_NONEXISTENT_DEFINER` | MySQL 8.4.0 |
| MySQL LDAP SASL method | `SCRAM-SHA-1` | `SCRAM-SHA-256` (now default; `SCRAM-SHA-1` deprecated) | MySQL 9.5.0 |
| MySQL removed replication variables | `group_replication_allow_local_lower_version_join`, `replica_parallel_type` | removed | MySQL 9.7 and 26.10 |
| MySQL `utf8` alias | assuming `utf8` is 4-byte UTF-8 | `utf8` resolves to deprecated `utf8mb3` unless `INTERPRET_UTF8_AS_UTF8MB4` is in `sql_mode`; write `utf8mb4` explicitly | MySQL 8.4 and 9.7 |
| MariaDB default `ALTER TABLE` copy | blocking copy by default | online `ALGORITHM=COPY, LOCK=NONE` via temporary online change buffer | MariaDB 11.2 |
| MariaDB `alter_algorithm` variable | `SET SESSION alter_algorithm = 'INPLACE'` | ignored with warning 4200; specify `ALGORITHM=` on the `ALTER TABLE` statement | MariaDB 11.5 |
| MariaDB default Unicode collation | legacy collation defaults | `uca1400_ai_ci` via `character_set_collations` | MariaDB 11.5 |
| MariaDB default character set | `latin1` | `utf8mb4` | MariaDB 11.6 |
| MariaDB `TIMESTAMP` upper bound | `2038-01-19 03:14:07 UTC` | `2106-02-07 06:28:15 UTC` on 64-bit platforms (rebuilds system-versioned tables on upgrade) | MariaDB 11.5 and 11.8 |
| MariaDB `innodb_snapshot_isolation` | `OFF` | `ON` (changes `REPEATABLE READ` visibility) | MariaDB 11.8 |
| MariaDB `read_only` variable | boolean `OFF`/`ON` | enum `OFF`, `ON`, `NO_LOCK`, `NO_LOCK_NO_ADMIN` | MariaDB 12.0 |
| MariaDB removed variables | `big_tables`, `large_page_size`, `storage_engine` | removed | MariaDB 12.0 |
| MariaDB new reserved words | unquoted `CONVERSION` or `TO_DATE` | reserved; quote identifiers with backticks | MariaDB 12.3 |
| MariaDB `utf8` alias | alias for `utf8mb3` (10.6 through 13.0) | alias for `utf8mb4` unless deprecated `old_mode` flag `UTF8_IS_UTF8MB3` is set | MariaDB 13.1 |

## Safeguards on this engine

### DDL is not transactional and commits implicitly

- Hard rule: never put DDL inside `START TRANSACTION` / `COMMIT` expecting `ROLLBACK` to undo it. Both MySQL and MariaDB issue an implicit `COMMIT` before executing DDL statements (`ALTER TABLE`, `CREATE TABLE`, `DROP TABLE`, `CREATE INDEX`, `DROP INDEX`, `RENAME TABLE`, `TRUNCATE TABLE`, `GRANT`, `REVOKE`, `CREATE USER`, `ALTER USER`, `DROP USER`, `SET PASSWORD`, `ANALYZE TABLE`, `CHECK TABLE`, `OPTIMIZE TABLE`, `REPAIR TABLE`), and most also commit after execution.
- MariaDB commits before the DDL even when the DDL itself then fails with an error. Its implicit-commit list also includes `CREATE SEQUENCE`, `ALTER SEQUENCE`, `DROP SEQUENCE`, and `START SLAVE` / `STOP SLAVE`.
- `CREATE TEMPORARY TABLE` and `DROP TEMPORARY TABLE` do not trigger an implicit commit, but `ROLLBACK` does not remove a temporary table created inside the transaction. On MariaDB, `TRUNCATE TABLE`, `CREATE INDEX`, and `DROP INDEX` still trigger an implicit commit even on temporary tables.
- Hard rule: put one DDL statement per migration step, and rehearse it on a restored scratch copy before touching production. Check open transaction state on MariaDB with `SELECT @@SESSION.in_transaction;`.

### Online and blocking schema changes (`ALGORITHM` and `LOCK`)

- Hard rule: state both `ALGORITHM=` and `LOCK=` on every production `ALTER TABLE` so the server fails fast instead of falling back to a table copy or blocking lock. On MySQL, `ALGORITHM=INSTANT` permits only `LOCK=DEFAULT`; any other `LOCK` value makes the statement fail.

```sql
ALTER TABLE orders
  ADD COLUMN note VARCHAR(200),
  ALGORITHM=INSTANT,
  LOCK=DEFAULT;
```

- `ALGORITHM` options:
  - `INSTANT`: modifies metadata only (brief exclusive metadata lock at commit). On MySQL 9.7, `INSTANT` is default for `ADD COLUMN` (at any position) and `DROP COLUMN`, renaming a column without changing type or nullability, changing a column default, and appending to an `ENUM` or `SET`. It fails on `ROW_FORMAT=COMPRESSED` tables, tables with `FULLTEXT` indexes, data-dictionary tables, and temporary tables (temporary tables allow `ALGORITHM=COPY` only).
  - `NOCOPY` (MariaDB only): refuses any operation that rebuilds the clustered index.
  - `INPLACE`: runs inside InnoDB without the server-layer table copy, though some operations (reordering columns, making a column `NOT NULL`, adding a primary key) still rebuild the table in place and need up to the table's size in free disk space plus `innodb_online_alter_log_max_size` for concurrent DML logs.
  - `COPY`: builds a temporary table, copies every row, and swaps tables. Required on MySQL for changing a column's data type, shrinking a `VARCHAR`, or growing a `VARCHAR` from under 256 bytes to 256 bytes or more (length-byte count changes from 1 to 2).
- `LOCK` options (least to most restrictive):
  - `LOCK=NONE`: allows concurrent queries and DML (`INSERT`, `UPDATE`, `DELETE`). On MariaDB, `ALTER ONLINE TABLE` is equivalent to `LOCK=NONE`.
  - `LOCK=SHARED`: allows concurrent reads, blocks DML. Required on MySQL when adding an `AUTO_INCREMENT` column (`ALGORITHM=INPLACE, LOCK=SHARED`).
  - `LOCK=EXCLUSIVE`: blocks reads and writes.
  - `LOCK=DEFAULT`: picks the least restrictive lock the operation permits.
- Failure check when a requested `ALGORITHM` or `LOCK` cannot be met: the server aborts without modifying the table and returns an error (`ERROR 1846 (0A000)` / `ERROR 0A000`):

```text
ERROR 1846 (0A000): ALGORITHM=INPLACE is not supported. Reason: Cannot change column type. Try ALGORITHM=COPY
```

- MySQL row-version ceiling for `INSTANT`: each instant `ADD COLUMN` or `DROP COLUMN` increments `TOTAL_ROW_VERSIONS` up to 255, after which further instant alters fail with `ERROR 4092 (HY000): Maximum row versions reached`. Check before altering:

```sql
SELECT NAME, TOTAL_ROW_VERSIONS
FROM INFORMATION_SCHEMA.INNODB_TABLES
WHERE NAME LIKE 'app/orders';
```

- MariaDB 11.2+ native online copy: MariaDB can run `ALGORITHM=COPY, LOCK=NONE` natively by recording concurrent DML in a temporary online change buffer file under `TMPDIR`. That file has no size cap and no status variable or Performance Schema view to monitor it. Check free space on the `TMPDIR` filesystem before running a large MariaDB copy alter, or a full disk will stall the operation. MariaDB online copy does not support adding an `AUTO_INCREMENT` column, `ALTER IGNORE TABLE`, `ALTER TABLE ... ORDER BY`, `DROP SYSTEM VERSIONING`, or tables with foreign keys using `CASCADE`, `SET NULL`, or `SET DEFAULT`. Specify `LOCK=SHARED` (or `SET old_mode = LOCK_ALTER_TABLE_COPY;`) when you must force a blocking copy instead.
- Changes the server cannot run online: MySQL official documentation does not prescribe third-party shadow-table tools; when `ALGORITHM=INSTANT` and `ALGORITHM=INPLACE` are refused on MySQL, schedule a maintenance window after a verified backup, set session lock wait limits, and run `ALTER TABLE` with explicit `ALGORITHM=COPY` and `LOCK=SHARED` (blocks writes) or `LOCK=EXCLUSIVE` (blocks reads and writes). On MariaDB 11.2 and later, use the native online copy path unless the change hits one of the limitations above, in which case schedule a blocking window with `LOCK=SHARED` or `LOCK=EXCLUSIVE`.

### Metadata locks and statement timeouts

- Hard rule: set session lock and execution timeouts before running any migration statement. Both engines default to huge metadata lock waits: `lock_wait_timeout` defaults to `31536000` seconds (1 year) on MySQL and `86400` seconds (1 day, range `0` to `31536000`) on MariaDB. `innodb_lock_wait_timeout` defaults to `50` seconds on both engines.

```sql
-- MySQL migration session header
SET SESSION lock_wait_timeout = 5;
SET SESSION innodb_lock_wait_timeout = 5;
SET SESSION max_execution_time = 30000;
```

```sql
-- MariaDB migration session header
SET SESSION lock_wait_timeout = 5;
SET SESSION innodb_lock_wait_timeout = 5;
SET SESSION max_statement_time = 30;
```

- Check active session limits before running DDL:
  - MySQL: `SELECT @@SESSION.lock_wait_timeout, @@SESSION.innodb_lock_wait_timeout, @@SESSION.max_execution_time;`
  - MariaDB: `SELECT @@SESSION.lock_wait_timeout, @@SESSION.innodb_lock_wait_timeout, @@SESSION.max_statement_time;`
- Lock scope differences:
  - `lock_wait_timeout` governs metadata locks (`ALTER TABLE`, `DROP TABLE`, `LOCK TABLES`, `FLUSH TABLES WITH READ LOCK`, and DML/DDL waiting behind metadata locks). On MariaDB you can also scope a single DDL statement with `ALTER TABLE tbl WAIT 5 ...` or `NOWAIT`.
  - `innodb_lock_wait_timeout` governs InnoDB row locks (and InnoDB table locks on MariaDB), not server-layer metadata locks. When it expires with `ERROR 1205 (HY000)`, only the timed-out statement rolls back, not the enclosing transaction, unless the server was started with `--innodb-rollback-on-timeout`.
  - `max_execution_time` on MySQL is in milliseconds, defaults to `0` (disabled), and cancels `SELECT` statements only (never `UPDATE`, `DELETE`, or DDL).
  - MySQL has no server-side statement timeout for DDL, so `max_execution_time` does not bound it. Wrap the DDL invocation with `timeout` around the client call instead.
  - `max_statement_time` on MariaDB is in seconds (accepts decimals such as `0.01`), defaults to `0` (disabled), and cancels any query except stored procedures. Per-statement form: `SET STATEMENT max_statement_time=5 FOR SELECT ...;` (from MariaDB 12.0, `SELECT /*+ MAX_EXECUTION_TIME(5000) */ ...` also works in milliseconds). Because MariaDB checks the timer only at checkpoints, do not rely on it alone to cap disk or temp-space growth.
- Metadata lock queue hazard: any open transaction (even one that ran a plain `SELECT`, or any session with `autocommit=0` that touched a table) holds a metadata lock until `COMMIT` or `ROLLBACK`. Every online DDL still needs a brief exclusive metadata lock at start and commit. While the DDL waits for that lock, all subsequent queries and DML on the table queue behind the DDL. Check holders and waiters on either engine with:

```sql
SELECT * FROM performance_schema.metadata_locks;
```

### Safe updates and row-count previews

- Hard rule: enable `sql_safe_updates` in interactive and ad-hoc write sessions; both MySQL and MariaDB default to `OFF`.

```sql
SET SESSION sql_safe_updates = 1;
```

- Check: `SELECT @@SESSION.sql_safe_updates;` returns `1`.
- With `sql_safe_updates = 1`, `UPDATE` and `DELETE` fail with `ERROR 1175 (HY000)` unless they constrain rows with an index in `WHERE` or include a `LIMIT` clause. On MariaDB, merely naming an indexed column is not enough: the optimizer must actually use the index, or the statement must name an indexed column and include `LIMIT`. The `mysql` CLI also accepts `--safe-updates`.
- Hard rule for data changes: preview the exact target set before running `UPDATE` or `DELETE`, then compare the preview count against the affected-row count returned by the write:

```sql
SELECT COUNT(*) FROM orders WHERE status = 'expired' AND created_at < '2025-01-01';
```

### Strict `sql_mode` and silent truncation

- Default `sql_mode`:
  - MySQL 9.7: `ONLY_FULL_GROUP_BY,STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION`
  - MariaDB: `STRICT_TRANS_TABLES,ERROR_FOR_DIVISION_BY_ZERO,NO_AUTO_CREATE_USER,NO_ENGINE_SUBSTITUTION`
- Option files and installers can clear `sql_mode`. Hard rule: verify that the session includes `STRICT_TRANS_TABLES` or `STRICT_ALL_TABLES` before any write or migration:

```sql
SELECT @@GLOBAL.sql_mode, @@SESSION.sql_mode;
```

- When strict mode is off, invalid or out-of-range writes do not fail: MySQL and MariaDB silently truncate over-long strings, clamp out-of-range numbers, and convert `'abc'` inserted into an `INT` column to `0` with only a warning (`1265`, `1264`, or `1366`).
- On MariaDB with `STRICT_TRANS_TABLES` (but not `STRICT_ALL_TABLES`), a multi-row write to a non-transactional table still adjusts bad values after the first row instead of aborting.
- `IGNORE` (`INSERT IGNORE`, `UPDATE IGNORE`, `DELETE IGNORE`) downgrades errors such as duplicate keys, bad `NULL`s, and data conversions into warnings and skips or clips rows. Hard rule: do not use `IGNORE` in migrations unless you inspect `SHOW WARNINGS;` and reconcile row counts immediately after.

### Character set (`utf8mb4` against `utf8`)

- Hard rule: write `utf8mb4` explicitly on every new database, table, column, and client connection. Never write bare `utf8` in new DDL.
- MySQL: `utf8` is a deprecated alias for 3-byte `utf8mb3` unless `INTERPRET_UTF8_AS_UTF8MB4` is enabled in `sql_mode` (and `--default-character-set=utf8` on the CLI always selects `utf8mb3`). `utf8mb3` cannot store 4-byte characters such as emoji or supplementary CJK ideographs; strict mode rejects them, and non-strict mode corrupts or truncates them with a warning.
- MariaDB: `utf8` maps to `utf8mb3` through MariaDB 13.0 and maps to `utf8mb4` starting in MariaDB 13.1 (unless `old_mode` includes `UTF8_IS_UTF8MB3`). Default server character set changed from `latin1` to `utf8mb4` in MariaDB 11.6, and default Unicode collation changed to `uca1400_ai_ci` in MariaDB 11.5.
- Check: `SHOW CREATE TABLE orders;` shows `CHARSET=utf8mb4`, and `SHOW VARIABLES LIKE 'character_set%';` matches across client, connection, results, and database.
- Converting an existing `utf8mb3` table or column to `utf8mb4` rewrites data and can lengthen indexed columns. Test with explicit `ALGORITHM=INPLACE, LOCK=NONE` first; if refused, schedule a copy window with explicit `ALGORITHM=COPY, LOCK=SHARED` after a verified backup (or use MariaDB 11.2+ native online copy after checking `TMPDIR` space).

### Backups and restore verification

- Hard rule: take and verify a backup before any destructive migration (`DROP`, `TRUNCATE`, irreversible type narrowing, or bulk `DELETE`/`UPDATE`). A backup is not verified until it restores cleanly onto a scratch instance (never onto the source).
- MySQL logical backup (`mysqldump` for small-to-medium schemas; MySQL Shell dump utilities for parallel multi-thread dumps; MySQL Enterprise Backup `mysqlbackup` for large physical backups):

```bash
timeout 3600 mysqldump --single-transaction --routines --triggers --databases app --result-file=app.sql
timeout 3600 mysql -h scratch < app.sql
```

- `--single-transaction` snapshots InnoDB tables consistently without `LOCK TABLES` (without it, `mysqldump` requires `LOCK TABLES`). Always use `--result-file=` rather than shell redirection on Windows PowerShell, which otherwise writes UTF-16 that `mysql` cannot load.
- MariaDB logical backup uses `mariadb-dump` (supports `--dir` for parallel database dumps from 11.5 and enables `--no-autocommit` by default from 11.8).
- MariaDB physical online backup uses `mariadb-backup` (from the same major version as the server; keep credentials in an option file under `[mariadb-backup]`, not on the command line):

```bash
timeout 3600 mariadb-backup --backup --target-dir=/var/backups/app-2026-12-12
timeout 1800 mariadb-backup --prepare --target-dir=/var/backups/app-2026-12-12
```

- The `--target-dir` must not exist or must be empty. Data files are inconsistent until `--prepare` replays InnoDB redo logs (this is also when encryption-key mismatches surface). Verify by restoring into a stopped scratch server's empty datadir with `mariadb-backup --copy-back --target-dir=/var/backups/app-2026-12-12`, fixing ownership (`chown -R mysql:mysql /var/lib/mysql/`), starting the scratch server, and running table and row-count checks.
- Check restored tables with `CHECK TABLE` (and inspect the `Msg_text` column for `OK`, because the CLI exits `0` even when `CHECK TABLE` reports corruption) plus row-count comparisons against the source.

### Read-only and least-privilege accounts

- Hard rule: separate application accounts (DML only on the application schema, no DDL), migration accounts (DDL on the target schema only), reporting accounts (`SELECT` only), and backup accounts.

```sql
CREATE USER 'report'@'%' IDENTIFIED BY '<secret>';
GRANT SELECT ON app.* TO 'report'@'%';
```

- Backup account minimum privileges:
  - MySQL `mysqldump`: `SELECT` on dumped tables, `SHOW VIEW`, `TRIGGER`, `PROCESS` (unless `--no-tablespaces`), `LOCK TABLES` (unless `--single-transaction`), and `RELOAD` or `FLUSH_TABLES` with `--single-transaction` when `gtid_mode=ON` and `gtid_purged=ON|AUTO`.
  - MariaDB `mariadb-backup`: `GRANT RELOAD, PROCESS, LOCK TABLES, BINLOG MONITOR ON *.* TO 'mariadb-backup'@'localhost';` (add `REPLICA MONITOR` for `--slave-info`/`--galera-info`, and `SELECT, INSERT, CREATE, ALTER ON mysql.mariadb_backup_history` when using `--history`).
- Server-wide read-only guards (replicas and freeze windows):
  - MySQL: `read_only` (default `OFF`) blocks updates from all clients except users with `CONNECTION_ADMIN` (or deprecated `SUPER`). `super_read_only` (default `OFF`) blocks updates even from `CONNECTION_ADMIN`/`SUPER` users, including `CREATE FUNCTION`, `INSTALL PLUGIN`, and `INSTALL COMPONENT`.
  - MariaDB: before 12.0, `read_only` is boolean (default `OFF`) and is bypassed by `READ ONLY ADMIN` (and `SUPER` before 10.11.0). From MariaDB 12.0, `read_only` is an enum (`OFF`, `ON`, `NO_LOCK`, `NO_LOCK_NO_ADMIN`), where `NO_LOCK_NO_ADMIN` blocks writes even from users with `READ ONLY ADMIN`.

```sql
-- MySQL read-only check
SELECT @@GLOBAL.read_only, @@GLOBAL.super_read_only;

-- MariaDB read-only check
SELECT @@GLOBAL.read_only;
```

## Traps

- `START TRANSACTION; UPDATE orders SET ...; ALTER TABLE orders ADD COLUMN ...; ROLLBACK;`: the `ALTER TABLE` implicitly commits the `UPDATE` before running, so `ROLLBACK` undoes nothing.
- `CREATE TEMPORARY TABLE tmp ...` inside a rolled-back transaction: no implicit commit occurs, but `tmp` remains after `ROLLBACK`, breaking transactional atomicity.
- `ALTER TABLE t ADD COLUMN c INT;` without `ALGORITHM=` and `LOCK=`: on MySQL 9.7 this uses `INSTANT` until 255 row versions accumulate, then fails with `ERROR 4092 (HY000)` until the table is rebuilt.
- `ALTER TABLE t MODIFY c VARCHAR(300), ALGORITHM=INPLACE;` when `c` was `VARCHAR(100)` (`utf8mb4` or `latin1`): crossing 256 bytes changes the length prefix from 1 byte to 2 bytes, so MySQL rejects `INPLACE` and requires `ALGORITHM=COPY`.
- `ALTER TABLE t ADD COLUMN id BIGINT AUTO_INCREMENT PRIMARY KEY, ALGORITHM=INPLACE, LOCK=NONE;`: MySQL rejects `LOCK=NONE` for adding an `AUTO_INCREMENT` column (requires at least `LOCK=SHARED`, blocking writes), and MariaDB online copy rejects adding an `AUTO_INCREMENT` column altogether.
- `ALTER TABLE t MODIFY c INT NOT NULL, ALGORITHM=INPLACE, LOCK=NONE;` in a non-strict session or with existing `NULL` values: MySQL requires strict mode and rejects the alter if any `NULL` exists; in `ALGORITHM=COPY` under non-strict mode, `ADD PRIMARY KEY` silently converts `NULL`s to `0`, `''`, or `'0000-00-00 00:00:00'`.
- Renaming a column referenced by a foreign key from another table on MySQL: only `ALGORITHM=INPLACE` is permitted; `ALGORITHM=INSTANT` and `ALGORITHM=COPY` both fail.
- An idle session with `autocommit=0` that ran a `SELECT` holds a metadata lock until `COMMIT` or `ROLLBACK`. A concurrent `ALTER TABLE` blocks waiting up to `lock_wait_timeout` (1 year on MySQL, 1 day on MariaDB) and queues every new query on that table behind it.
- Setting `max_execution_time` on MySQL expecting to abort a runaway `UPDATE` or `DELETE`: it applies to `SELECT` statements only.
- Relying on `max_statement_time` on MariaDB as a hard resource cap: MariaDB checks the kill flag only at checkpoints, so a query stuck in a storage-engine phase can overrun the limit and fill disk.
- Assuming `innodb_lock_wait_timeout` rolls back the whole transaction on `ERROR 1205`: by default on both engines it rolls back only the failed statement, leaving earlier writes in the transaction open unless `--innodb-rollback-on-timeout` is enabled.
- Running `UPDATE` or `DELETE` with `sql_safe_updates = OFF` (the default): omitting `WHERE` modifies or deletes every row silently.
- Running `INSERT IGNORE` or writing with strict mode disabled: bad types become `0`, over-long strings silently truncate, and duplicate rows are dropped with exit status `0`.
- Writing `CHARACTER SET utf8` in MySQL DDL: maps to 3-byte `utf8mb3` by default, causing 4-byte emoji inserts to error in strict mode or corrupt in non-strict mode.
- Running a large `ALTER TABLE` without `LOCK=` on MariaDB 11.2+: the online change buffer grows unbounded in `TMPDIR` under heavy concurrent writes and can fill the temporary filesystem.
- Setting `SET SESSION alter_algorithm = 'INPLACE';` on MariaDB 11.5+: the variable is ignored with warning 4200, so the alter proceeds with the server default instead of failing fast.
- Using `ALTER ONLINE TABLE` on MariaDB expecting an instant metadata change: it enforces `LOCK=NONE` only, not `ALGORITHM=INSTANT`.
- Using `mariadb-check` to validate partitioned tables: `mariadb-check` does not check partitioned tables.
- Using `CHANGE MASTER TO`, `START SLAVE`, `SHOW MASTER STATUS`, `FLUSH HOSTS`, or `expire_logs_days` on MySQL 8.4+: all were removed and raise errors.
- Upgrading MySQL 8.0 to 8.4 with `AUTO_INCREMENT` on a `FLOAT` or `DOUBLE` column, or creating foreign keys on non-unique columns: both fail in 8.4.
- Using unquoted `CONVERSION` or `TO_DATE` as identifiers on MariaDB 12.3+: both are reserved words and cause syntax errors.
- Assuming `REPEATABLE READ` behaves identically after upgrading to MariaDB 11.8+: `innodb_snapshot_isolation` now defaults to `ON`.

## Tools and checks

Run each command under `timeout`, using the project's own target when a `Makefile` or `Justfile` defines one.

- SQL lint and format check (exits non-zero on any lint or parse violation):

```bash
timeout 120 sqlfluff lint --dialect mysql migrations/
timeout 120 sqlfluff lint --dialect mariadb migrations/
```

- Migration safety linter (Atlas CLI; exits non-zero when an analyzer flags a destructive or unsafe change; note the MariaDB Docker dev-URL prefix is `maria`, not `mariadb`):

```bash
timeout 120 atlas migrate lint --dir file://migrations --dev-url "docker://mysql/8/dev"
timeout 120 atlas migrate lint --dir file://migrations --dev-url "docker://maria/latest/dev"
```

- Strict-mode session gate before running migrations (exits `1` when neither `STRICT_TRANS_TABLES` nor `STRICT_ALL_TABLES` is active):

```bash
timeout 10 mysql --batch --skip-column-names -e "SELECT @@SESSION.sql_mode" | grep -qE 'STRICT_(TRANS|ALL)_TABLES' || { echo "strict sql_mode is off" >&2; exit 1; }
```

- Scratch restore verification and table check (exits non-zero if `CHECK TABLE` returns zero rows or any row whose `Msg_text` is not `OK`; use `CHECK TABLE` directly for partitioned tables, since `mariadb-check` skips them):

```bash
timeout 600 mysql -h scratch --batch --skip-column-names -e "CHECK TABLE app.orders" | awk '{ n++; if ($4 != "OK") bad = 1 } END { exit (n == 0 || bad) }'
```

- MariaDB bulk non-partitioned table check on a scratch instance (exits non-zero on error):

```bash
timeout 600 mariadb-check --host=scratch --check --databases app
```

- Exact version probe (exits non-zero on connection failure):

```bash
timeout 10 mysql --batch --skip-column-names -e "SELECT VERSION(), VERSION_WITH_UPDATE()"
timeout 10 mariadb --batch --skip-column-names -e "SELECT VERSION()"
```

## Sources

- https://endoflife.date/api/mysql.json
- https://endoflife.date/api/mariadb.json
- https://dev.mysql.com/doc/relnotes/mysql/8.4/en/
- https://dev.mysql.com/doc/relnotes/mysql/8.4/en/news-8-4-13-1.html
- https://dev.mysql.com/doc/relnotes/mysql/9.7/en/
- https://dev.mysql.com/doc/relnotes/mysql/9.7/en/news-9-7-4-1.html
- https://dev.mysql.com/doc/relnotes/mysql/26.10/en/
- https://dev.mysql.com/doc/relnotes/mysql/26.10/en/news-26-10-0-1.html
- https://dev.mysql.com/doc/refman/8.4/en/mysql-nutshell.html
- https://dev.mysql.com/doc/refman/9.7/en/mysql-nutshell.html
- https://dev.mysql.com/doc/refman/26.10/en/mysql-nutshell.html
- https://dev.mysql.com/doc/refman/9.7/en/upgrading-from-previous-series.html
- https://dev.mysql.com/doc/refman/9.7/en/implicit-commit.html
- https://dev.mysql.com/doc/refman/9.7/en/innodb-online-ddl-operations.html
- https://dev.mysql.com/doc/refman/9.7/en/innodb-online-ddl-performance.html
- https://dev.mysql.com/doc/refman/9.7/en/alter-table.html
- https://dev.mysql.com/doc/refman/9.7/en/metadata-locking.html
- https://dev.mysql.com/doc/refman/9.7/en/sql-mode.html
- https://dev.mysql.com/doc/refman/9.7/en/server-system-variables.html
- https://dev.mysql.com/doc/refman/9.7/en/innodb-parameters.html
- https://dev.mysql.com/doc/refman/9.7/en/charset-unicode-utf8.html
- https://dev.mysql.com/doc/refman/9.7/en/charset-unicode-utf8mb3.html
- https://dev.mysql.com/doc/refman/9.7/en/mysqldump.html
- https://mariadb.org/mariadb/all-releases/
- https://mariadb.org/about/
- https://mariadb.com/docs/release-notes/community-server/11.4/what-is-mariadb-114.md
- https://mariadb.com/docs/release-notes/community-server/11.8/what-is-mariadb-118.md
- https://mariadb.com/docs/release-notes/community-server/12.3/mariadb-12.3-changes-and-improvements.md
- https://mariadb.com/docs/server/reference/sql-statements/transactions/sql-statements-that-cause-an-implicit-commit.md
- https://mariadb.com/docs/server/reference/sql-statements/transactions/metadata-locking.md
- https://mariadb.com/docs/server/server-management/variables-and-modes/sql_mode.md
- https://mariadb.com/docs/server/server-management/variables-and-modes/server-system-variables.md
- https://mariadb.com/docs/server/server-usage/storage-engines/innodb/innodb-system-variables.md
- https://mariadb.com/docs/server/server-usage/storage-engines/innodb/innodb-online-ddl/innodb-online-ddl-overview.md
- https://mariadb.com/docs/server/reference/sql-statements/data-definition/alter/alter-table.md
- https://mariadb.com/docs/server/reference/sql-statements/data-definition/alter/alter-table/online-schema-change.md
- https://mariadb.com/docs/server/ha-and-performance/optimization-and-tuning/query-optimizations/aborting-statements.md
- https://mariadb.com/docs/server/ha-and-performance/optimization-and-tuning/query-optimizations/query-limits-and-timeouts.md
- https://mariadb.com/docs/server/server-usage/backup-and-restore/mariadb-backup/mariadb-backup-overview.md
- https://mariadb.com/docs/server/server-usage/backup-and-restore/mariadb-backup/full-backup-and-restore-with-mariadb-backup.md
- https://mariadb.com/docs/server/clients-and-utilities/table-tools/mariadb-check.md
- https://docs.sqlfluff.com/en/stable/reference/dialects/
- https://atlasgo.io/concepts/url
