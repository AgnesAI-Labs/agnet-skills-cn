# Concurrency across engines

Grounded on 2026-12-12.

Read this file when the task adds threads, async tasks, shared state, locks, channels, transactions, or cancellation. It extends `SKILL.md` safeguard 11 with what each level really prevents. Name the level and the reason in the change, per that safeguard.

The model in three sentences: every engine below lets many readers proceed while serializing writers, but each draws the line in a different place. PostgreSQL and InnoDB show readers a snapshot of committed data, while SQL Server by default holds shared locks and SQLite serializes writers outright. Lost updates are therefore prevented by locks in some defaults and only by explicit locks, version checks, or retries in others.

## Isolation levels and the anomalies each engine really prevents

`READ UNCOMMITTED` on PostgreSQL behaves as `READ COMMITTED`. MariaDB 11.8 and later runs with `innodb_snapshot_isolation` ON, which changes what `REPEATABLE READ` returns; see `references/mysql-mariadb.md`.

| Engine and level | Prevents | Still possible |
|---|---|---|
| PostgreSQL `READ COMMITTED` (default) | dirty reads | nonrepeatable reads, phantoms, lost updates on read-modify-write |
| PostgreSQL `REPEATABLE READ` | dirty reads, nonrepeatable reads, phantoms (snapshot taken at first read) | write skew: two transactions can both commit overlapping reads; concurrent row updates fail with `could not serialize access due to concurrent update` |
| PostgreSQL `SERIALIZABLE` | all four classic anomalies | serialization failures returned as SQLSTATE `40001`; retry the whole transaction |
| InnoDB `REPEATABLE READ` (MySQL and MariaDB default) | dirty reads, nonrepeatable reads for consistent reads | mixing non-locking `SELECT` (reads snapshot) with locking reads or `UPDATE`/`DELETE` (reads latest committed row) sees inconsistent table states; range gap locks can cause deadlocks |
| InnoDB `READ COMMITTED` | dirty reads | phantoms, since gap locking is disabled apart from foreign-key and duplicate-key checks; each consistent read takes a fresh snapshot |
| InnoDB `SERIALIZABLE` | phantoms and more, by converting plain `SELECT` to `SELECT ... FOR SHARE` when autocommit is off | blocking and deadlocks; retry on `ER_LOCK_DEADLOCK` (SQLSTATE `40001`, `Deadlock found when trying to get lock; try restarting transaction`) |
| SQL Server `READ COMMITTED` (default, `READ_COMMITTED_SNAPSHOT` OFF) | dirty reads | nonrepeatable reads and read-modify-write lost updates; readers take shared locks |
| SQL Server `READ COMMITTED` with `READ_COMMITTED_SNAPSHOT` ON | dirty reads, with statement-level consistency from row versions | nonrepeatable reads across statements; if the version store fills in `tempdb`, writes stop generating versions and continue while reads needing missing versions fail (errors 3958/3966); with accelerated database recovery (ADR) enabled, reads continue while `UPDATE` and `DELETE` fail |
| SQL Server `SNAPSHOT` (needs `ALLOW_SNAPSHOT_ISOLATION` ON) | dirty reads, nonrepeatable reads, phantoms | update conflicts fail with Msg 3960, Level 16, State 2, `Snapshot isolation transaction aborted due to update conflict` |
| SQL Server `SERIALIZABLE` | phantoms, through key-range locks on the read key range | blocking; short transactions and the `UPDLOCK` read-then-update pattern below |
| SQLite, either journal mode | everything the serial order forbids: transactions are serializable | `SQLITE_BUSY` (5) when a second writer arrives; in WAL mode a read transaction that tries to upgrade after another connection wrote fails with `SQLITE_BUSY_SNAPSHOT` (517) |

## Lost update and write skew use one safe form each

| Hazard | Unsafe form | Safe form |
|---|---|---|
| Read-modify-write on PostgreSQL or InnoDB | `SELECT bal FROM acct WHERE id = ?` then `UPDATE acct SET bal = ?` | `SELECT bal FROM acct WHERE id = ? FOR UPDATE`, then update in the same transaction |
| Read-then-update on SQL Server | plain `SELECT`, then `UPDATE` under `REPEATABLE READ` or `SERIALIZABLE`, which deadlocks on the shared-to-exclusive conversion | `SELECT ... WITH (UPDLOCK)` then `UPDATE`; the lock guide names this pattern |
| Counter or balance on any engine | read, add in the app, write back | one atomic statement (`UPDATE acct SET bal = bal + ? WHERE id = ?`) or a version column (`UPDATE ... WHERE id = ? AND version = ?`, expecting one affected row) |
| Write skew on PostgreSQL | two `REPEATABLE READ` transactions each reading a constraint the other then breaks | `SERIALIZABLE` with retry on SQLSTATE `40001`, or lock both rows with `SELECT ... FOR UPDATE` |
| Retry target codes | catching the wrong error and retrying forever | retry PostgreSQL `40001`, InnoDB `ER_LOCK_DEADLOCK`, SQL Server 1205 and 3960, SQLite `SQLITE_BUSY_SNAPSHOT` (517); roll back first, bound the attempts |

```sql
UPDATE acct SET bal = bal + 100, version = version + 1
WHERE id = 7 AND version = 3;
-- affected-row count 1 means this writer won; 0 means re-read and retry
```

## Deadlocks come from lock order

| Engine | Unsafe form | Safe form and signal |
|---|---|---|
| All four | locking rows A then B in one path and B then A in another | lock in one fixed order everywhere; keep the transaction short |
| PostgreSQL | long multi-table writes with no order | `deadlock_timeout` bounds detection time; the victim fails with `deadlock_detected` (SQLSTATE `40P01`) |
| InnoDB | the same inverted order, or a disabled detector with a long wait | leave `innodb_deadlock_detect` on so the victim rolls back at once instead of waiting for `innodb_lock_wait_timeout` |
| SQL Server | two sessions converting shared locks to exclusive in opposite order | read with `UPDLOCK` before the update; the victim gets error 1205 |
| SQLite | two connections each holding a read and wanting to write | open the write side with `BEGIN IMMEDIATE` so the second writer fails fast instead of deadlocking mid-transaction |

```sql
BEGIN IMMEDIATE;
UPDATE queue SET owner = 'w1' WHERE id = 41;
COMMIT;
-- BEGIN IMMEDIATE reserves the write lock up front on SQLite
```

## Long transactions starve cleanup on every engine

| Engine | Unsafe form | Safe form |
|---|---|---|
| PostgreSQL | an idle open transaction held across user input | set `idle_in_transaction_session_timeout` on app roles; an old snapshot blocks `VACUUM` from reclaiming dead tuples |
| InnoDB | a long `REPEATABLE READ` report over a write-heavy table | the report's read view pins undo logs until purge can run; commit promptly and re-issue the report query per chunk |
| SQL Server | versioning on with a tiny `tempdb` | size `tempdb` (or the user database when ADR is enabled) for the version store and keep versioned transactions short so background version cleanup can run |
| SQLite in WAL mode | a long read transaction during heavy writes | the checkpoint cannot pass pages the reader still needs, so the WAL file keeps growing; close the read transaction, then checkpoint |

## Advisory and application locks by engine

| Engine | Form and release rule |
|---|---|
| PostgreSQL | `pg_advisory_lock(id)` at session level until explicit unlock or session end; `pg_advisory_xact_lock(id)` releases at commit or rollback; list held locks in `pg_locks`; avoid calling `pg_advisory_lock` directly with `LIMIT` in the same `SELECT` because `LIMIT` may run after locking (wrap `LIMIT` in a subquery) |
| MySQL, MariaDB | `GET_LOCK(name, timeout)` with a timeout in seconds; `RELEASE_LOCK(name)` or session end releases it; commit and rollback do not release it; a deadlock among user locks raises `ER_USER_LOCK_DEADLOCK` without rolling back the transaction |
| SQL Server | `sp_getapplock` with `@LockOwner = 'Transaction'` (released on commit or rollback, must run inside a transaction) or `'Session'`; `@LockTimeout` in milliseconds defaults to `@@LOCK_TIMEOUT`, where -1 waits forever; a deadlock returns `-3` without rolling back the transaction, so check the return code and roll back manually |
| SQLite | no advisory-lock function appears in the pages opened on 2026-12-12; use `BEGIN IMMEDIATE` for write reservation |

## Sources

- https://www.postgresql.org/docs/19/transaction-iso.html
- https://www.postgresql.org/docs/19/explicit-locking.html
- https://www.postgresql.org/docs/19/errcodes-appendix.html
- https://www.postgresql.org/docs/19/runtime-config-locks.html
- https://dev.mysql.com/doc/refman/8.4/en/innodb-transaction-isolation-levels.html
- https://dev.mysql.com/doc/refman/8.4/en/innodb-consistent-read.html
- https://dev.mysql.com/doc/refman/8.4/en/innodb-deadlocks.html
- https://dev.mysql.com/doc/refman/8.4/en/locking-functions.html
- https://dev.mysql.com/doc/refman/8.4/en/innodb-multi-versioning.html
- https://learn.microsoft.com/en-us/sql/relational-databases/sql-server-transaction-locking-and-row-versioning-guide
- https://learn.microsoft.com/en-us/sql/relational-databases/system-stored-procedures/sp-getapplock-transact-sql
- https://learn.microsoft.com/en-us/sql/relational-databases/sql-server-deadlocks-guide
- https://www.sqlite.org/isolation.html
- https://www.sqlite.org/lang_transaction.html
- https://www.sqlite.org/rescode.html
- https://www.sqlite.org/wal.html
- `references/mysql-mariadb.md`, `references/sql-server.md` in this skill
