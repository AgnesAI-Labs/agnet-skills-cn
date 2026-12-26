# SQL Server

Grounded on 2026-12-12; the SQLFluff version was rechecked on 2026-12-22.

Scope: SQL Server 2019 (15.x), 2022 (16.x), and 2025 (17.x) on Windows and Linux, with Azure SQL Database differences in the last part of `## Safeguards on this engine`. Statements target SQL Server 2025 unless a row says otherwise. Edition gates are shown per edition.

## Versions and support

| Line | Latest patch | Released | Supported until | Source |
|---|---|---|---|---|
| SQL Server 2025 (17.x) | 17.0.5075.4, CU11 + GDR, KB5133577, 2026-12-08 | 2025-11-18 | Mainstream until 2031-01-06; extended until 2036-01-06 | endoflife.date record; Microsoft latest updates page |
| SQL Server 2022 (16.x) | 16.0.4335.5, CU28 + GDR, 2026-12-08 | 2022-11-16 | Mainstream until 2028-01-11; extended until 2033-01-11 | same |
| SQL Server 2019 (15.x) | 15.0.4520.7, CU32 + GDR, 2026-12-08 | 2019-11-04 | Mainstream ended 2025-02-28; extended until 2030-01-08 | same |

Azure SQL Database has no numbered line in this table. Its features follow its own Applies to lines in the Microsoft docs, not a SQL Server build number.

Build check: `SELECT SERVERPROPERTY('ProductVersion'), SERVERPROPERTY('Edition');` returns the build and edition of the connected instance. Compare the build with the table before you assume a feature exists.

## What changed

Engine facts for the last three major lines. Each row names the stale form, the current form, and the version.

| Version | Change | Stale form | Current form |
|---|---|---|---|
| 2025 (17.x) | OLE DB 19 secure default: `TrustServerCertificate=False` for linked servers and remote distributors | Linked server or distributor works with an untrusted self-signed certificate | Linked servers to 2025 must pass `Encrypt` in the connection string. A remote distributor needs a trusted certificate, or `sp_adddistributor @trust_distributor_certificate = 'yes'` (less secure). Without either, the call fails with `SSL Provider: The certificate chain was issued by an authority that is not trusted.` (Msg -2146893019) |
| 2025 (17.x) | Full-text word breakers and filters rebuilt | Full-text index works after an in-place upgrade | Indexes keep `index_version = 1` in `sys.fulltext_indexes`. Queries fail with Msg 30010 and population warns that no filter was found. Rebuild the index to use version 2 components |
| 2025 (17.x) | PBKDF2 is the default for password hashes | Older hash assumption | PBKDF2 by default, per the 2025 What's New page |
| 2025 (17.x) | Optimized locking is OFF by default and needs accelerated database recovery (ADR) | Assumes optimized locking is on | Enable ADR first, then `ALTER DATABASE ... SET OPTIMIZED_LOCKING = ON` with no active connections except the one running the statement |
| 2025 (17.x) | Web edition discontinued; Standard gains Resource governor | Web edition for internet-facing workloads | Standard or Express. Do not plan new installs on Web |
| 2025 (17.x) | Deprecated: Hot add CPU, lightweight pooling and fiber mode; database mirroring is deprecated | Mirroring for new HA designs | Availability groups or failover cluster instances, per the deprecation page |
| 2022 (16.x) | Deprecated: Distributed Replay, Machine Learning Server, Stretch Database | Stretch Database for cold data | Plan a replacement. No 2022 breaking-changes article was found on 2026-12-12 (the URL returned 404) |
| 2019 (15.x) | Breaking-changes article: none | No change | No change |
| 2017 (14.x) and later | `SET ANSI_NULLS OFF` and the `ANSI_NULLS OFF` database option are deprecated; ANSI_NULLS is always ON | `WHERE col = NULL` matches NULL rows | `WHERE col = NULL` returns zero rows. Use `IS NULL` |

No new hard errors were found in the 2019 and 2022 lines. The 2025 hard errors are the linked server and distributor errors and the Msg 30010 full-text failure above.

## Safeguards on this engine

### Statement and lock timeouts

- `SET LOCK_TIMEOUT 5000;` sets the milliseconds a statement waits for a lock. The default is -1, which waits forever. A value of 0 fails at once. Set it before DDL and before writes that can meet a lock. It does not apply to `CREATE DATABASE`, `ALTER DATABASE`, or `DROP DATABASE`.
- For online index DDL, use `WAIT_AT_LOW_PRIORITY` (see `### Online index operations`). `LOCK_TIMEOUT` does not replace it.
- Statement time limits are client-side. The SET options opened on 2026-12-12 do not include a server statement timeout. Set `sqlcmd -t 600` (seconds) or the driver command timeout.
- Use the `READPAST` hint, not `LOCK_TIMEOUT`, when a queue table should skip locked rows.

### Explicit transactions: XACT_ABORT, @@ROWCOUNT, @@TRANCOUNT

Pattern for migrations and bulk changes:

```sql
SET XACT_ABORT ON;
DECLARE @affected bigint;

BEGIN TRANSACTION;

UPDATE dbo.Orders
SET Status = 'closed'
WHERE Status = 'open' AND CreatedAt < @cutoff;

SET @affected = ROWCOUNT_BIG();

IF @affected <> @expected
BEGIN
    ROLLBACK TRANSACTION;
    THROW 50000, 'Unexpected row count; rolled back.', 1;
END;

COMMIT TRANSACTION;
```

Rules:

- `SET XACT_ABORT ON` rolls back the whole transaction on a run-time error. The default is OFF: a failing statement rolls back alone and the rest of the transaction can commit. Compile errors are not affected.
- XACT_ABORT must be ON for data modification in explicit transactions with most OLE DB providers, including SQL Server.
- `THROW` honors XACT_ABORT. `RAISERROR` does not.
- Read `ROWCOUNT_BIG()` or `@@ROWCOUNT` into a variable right after the DML. Use `ROWCOUNT_BIG()` when the count can pass 2 billion, since `@@ROWCOUNT` is an int. The next statement resets the value. `@@ROWCOUNT` is still updated when `SET NOCOUNT ON` is set.
- `BEGIN TRANSACTION` raises `@@TRANCOUNT` by 1. `COMMIT` lowers it by 1. `ROLLBACK TRANSACTION` sets it to 0, including when the caller started the outer transaction. In a procedure that may run inside a caller's transaction, check `@@TRANCOUNT` before you begin or roll back.
- `CREATE DATABASE`, `ALTER DATABASE`, `DROP DATABASE`, `BACKUP`, `RESTORE`, and `RECONFIGURE` cannot run inside an explicit transaction.

### Edition gates for online index operations

Rows from the 2025 and 2022 editions tables. Enterprise Developer and Evaluation include Enterprise features. Standard Developer includes Standard features.

| Feature | Enterprise | Standard | Express |
|---|---|---|---|
| Online index create and rebuild (`ONLINE = ON`) | Yes | No | No |
| Resumable online index create and rebuild (`RESUMABLE = ON`) | Yes | No | No |
| Resumable online `ADD CONSTRAINT` (2022 and later) | Yes | No | No |
| Online schema change | Yes | No | No |
| Accelerated database recovery | Yes | Yes | No |
| Database snapshot | Yes | Yes | Yes |

Online index operations are not available in every edition of SQL Server. Microsoft's example sets `ONLINE = OFF` on editions other than Enterprise Edition. On an edition without online support, plan rebuilds as offline operations in a maintenance window, and test the statement on a copy.

### Online index operations

Syntax with pause, resume, and abort:

```sql
ALTER INDEX IX_Orders_CustomerId ON dbo.Orders
REBUILD WITH (
    ONLINE = ON (WAIT_AT_LOW_PRIORITY (MAX_DURATION = 5 MINUTES, ABORT_AFTER_WAIT = SELF)),
    RESUMABLE = ON,
    MAX_DURATION = 240 MINUTES,
    MAXDOP = 4
);

ALTER INDEX IX_Orders_CustomerId ON dbo.Orders PAUSE;
ALTER INDEX IX_Orders_CustomerId ON dbo.Orders RESUME;
ALTER INDEX IX_Orders_CustomerId ON dbo.Orders ABORT;
```

Facts:

- `WAIT_AT_LOW_PRIORITY ( MAX_DURATION = n MINUTES, ABORT_AFTER_WAIT = { NONE | SELF | BLOCKERS } )`. `NONE` keeps waiting at normal priority. `SELF` exits the DDL without action. `BLOCKERS` ends the blocking user transactions and requires `ALTER ANY CONNECTION`.
- Omitting the low-priority clause means `WAIT_AT_LOW_PRIORITY (MAX_DURATION = 0 minutes, ABORT_AFTER_WAIT = NONE)`. A plain `ONLINE = ON` waits at normal priority and can block writers at the final Sch-M step.
- `RESUMABLE = ON` needs `ONLINE = ON`. A resumable operation restarts after failure or failover from where it stopped. `ALTER INDEX ... ALL` does not accept `RESUMABLE = ON`.
- Resumable create or rebuild does not support `SORT_IN_TEMPDB = ON`, disabled indexes, or filtered indexes.
- While paused, both the old and new index take space and both are updated by DML.
- While paused, a transaction that needs a table-level exclusive lock fails with error 10637 (for example `INSERT ... WITH (TABLOCK)`). Remove the hint or resume the operation first.
- The table cannot be modified, truncated, or dropped while an online index operation runs.
- Online create or rebuild of a clustered index is offline when the table holds `image`, `ntext`, or `text` columns. A nonunique nonclustered index can be online if no LOB column is a key or included column.
- Indexes on local temp tables cannot be built, rebuilt, or dropped online.
- A unique index built online can fail when a concurrent insert takes the same key.
- An online index operation in an explicit transaction holds S and Sch-M locks until the transaction ends. Run it in autocommit mode.
- `ALTER INDEX ... REORGANIZE` in an explicit transaction uses more restrictive locks, and a rollback does not undo the reorganize.
- Set a database default so unplanned offline DDL cannot start by accident:

```sql
ALTER DATABASE SCOPED CONFIGURATION SET ELEVATE_ONLINE = FAIL_UNSUPPORTED;
ALTER DATABASE SCOPED CONFIGURATION SET ELEVATE_RESUMABLE = WHEN_SUPPORTED;
```

  The default is OFF. A statement with an explicit `ONLINE = OFF` overrides the setting. `ELEVATE_ONLINE = FAIL_UNSUPPORTED` makes an operation that cannot run online fail.
- Monitor resumable operations with `sys.index_resumable_operations`.

### Schema modification locks

- `ALTER TABLE` takes a schema modification (Sch-M) lock. Sch-M blocks every other access to the table, including reads.
- Every query takes a schema stability (Sch-S) lock while it compiles and runs. Sch-M waits for Sch-S locks to clear. A long read delays the DDL, and every later query on the table waits behind the queued Sch-M.
- A queue forms when DDL waits behind an open read or transaction on the table. Run DDL in its own batch, after checking for open transactions on the table.
- Online index operations take a short S lock at the start and a Sch-M lock at the end. The Sch-M waits for blocking transactions to finish.
- Adding a `NOT NULL` column with a constant default is documented as online only in Enterprise edition from 2012 on. On Standard the operation is not documented as online; treat it as a Sch-M operation on large tables.
- `ALTER TABLE ... ALTER COLUMN ... WITH (ONLINE = ON)` covers data type, length or precision, nullability, sparseness, and collation. `WAIT_AT_LOW_PRIORITY` cannot be used with it. Changing `NOT NULL` to `NULL` is not online when a nonclustered index references the column.

### Read committed snapshot (READ_COMMITTED_SNAPSHOT)

- Default: OFF in SQL Server; ON in Azure SQL Database. Read the setting with `SELECT name, is_read_committed_snapshot_on FROM sys.databases;`
- Turning it on needs no other active connection to the database. The database need not be in single-user mode.
- Without a termination clause, `ALTER DATABASE` waits indefinitely for any lock on the database, and `SET LOCK_TIMEOUT` does not apply. Always add a termination clause:

```sql
ALTER DATABASE [AppDb] SET READ_COMMITTED_SNAPSHOT ON WITH NO_WAIT;
```

- `NO_WAIT` fails the request when the change cannot complete at once. `WITH ROLLBACK AFTER 30 SECONDS` and `WITH ROLLBACK IMMEDIATE` roll back incomplete transactions, so list the open transactions before you use either.
- Without ADR, row versions live in tempdb. When tempdb is full, updates keep working but reads can fail because a needed row version is missing. Size tempdb before you enable the option.
- With ADR enabled, the version store lives in the database. A full version store makes `UPDATE` and `DELETE` fail while reads continue.
- `ALLOW_SNAPSHOT_ISOLATION` is a separate option. It is OFF by default in SQL Server and ON in Azure SQL Database.

### Transactional DDL

- Most DDL works inside an explicit transaction and rolls back with it.
- The exceptions include `CREATE DATABASE`, `ALTER DATABASE`, `DROP DATABASE`, full-text DDL, `BACKUP`, `RESTORE`, `RECONFIGURE`, and `sp_dboption` or system procedures that modify `master`.
- `UPDATE STATISTICS` commits on its own and does not roll back.
- Locks taken inside a transaction are held until it ends. Keep migration transactions short, and keep the DDL statements that need Sch-M at the end of the migration.
- Test each migration with `SET XACT_ABORT ON` and a forced failure at the last statement. The whole migration must roll back.

### TRUNCATE TABLE

- Permission: `ALTER` on the table. Owner, `sysadmin`, `db_owner`, and `db_ddladmin` hold it by default and it is not transferable.
- Logs only page deallocations, not row deletions. Rolls back inside a transaction.
- Takes a Sch-M lock on the table and page locks, not row locks.
- Resets the identity counter to the seed. `DELETE` keeps the counter.
- Does not fire triggers.
- Fails on a table referenced by a `FOREIGN KEY` (a self-reference is allowed), on a table in an indexed view, on a table published by transactional or merge replication, on a system-versioned temporal table, and on a table referenced by an `EDGE` constraint. `DELETE` is the only option for those tables.
- With `WITH (PARTITIONS (...))`, the table and its indexes must be aligned.
- For tables with 128 or more extents, page deallocation is deferred until commit. Space may not be free right after the statement. With ADR enabled, deallocation always runs in two phases.
- Preview the target before truncating:

```sql
SELECT COUNT(*) AS rows_now FROM dbo.Staging;

SELECT fk.name
FROM sys.foreign_keys AS fk
WHERE fk.referenced_object_id = OBJECT_ID(N'dbo.Staging');
```

### OUTPUT to preview and capture changed rows

Capture the rows a change touches, review them, and then decide:

```sql
DECLARE @changed TABLE (OrderId int NOT NULL, Status varchar(20) NOT NULL);

BEGIN TRANSACTION;

DELETE FROM dbo.Orders
OUTPUT deleted.OrderId, deleted.Status INTO @changed (OrderId, Status)
WHERE Status = 'void' AND CreatedAt < @cutoff;

SELECT COUNT(*) AS affected FROM @changed;

ROLLBACK TRANSACTION;  -- or COMMIT TRANSACTION after review
```

- `deleted.` columns hold values before a `DELETE` or `UPDATE`. `inserted.` columns hold values after an `INSERT` or `UPDATE`. `DELETED` cannot be used with an `INSERT` and `INSERTED` cannot be used with a `DELETE`.
- An `OUTPUT INTO` target cannot have enabled triggers, a `FOREIGN KEY` on either side, `CHECK` constraints, or enabled rules.
- The order of changes and the order of output rows are not guaranteed to match.

### Backups and verification

- Back up with checksums: `BACKUP DATABASE [AppDb] TO DISK = N'<path>' WITH CHECKSUM, STATS = 10;`
- `CHECKSUM` verifies each page checksum and torn page where enabled, and writes a checksum over the whole backup. The default is `NO_CHECKSUM`. The default error behavior is `STOP_ON_ERROR`, which fails the backup on a page checksum error.
- Verify the media: `RESTORE VERIFYONLY FROM DISK = N'<path>' WITH CHECKSUM;`
- `RESTORE VERIFYONLY` does not check the structure of the data. A successful result is not proof the database is intact. Prove usability by restoring the backup under a new name on a scratch server and running `DBCC CHECKDB (N'<restored name>') WITH NO_INFOMSGS;`. The `ALL_ERRORMSGS` option has no effect on the output, according to the DBCC page.
- `RESTORE VERIFYONLY` does not work on a database snapshot.

### Database snapshots (SQL Server only)

- Available on Enterprise, Standard, and Express (2025 and 2022 editions tables). Not available on Azure SQL Database.
- Create one before a bulk update or schema change. The `NAME` values are the logical names of every data file in the source. List them with `SELECT name, physical_name FROM sys.database_files;` in the source database.

```sql
CREATE DATABASE AppDb_before_change
ON (NAME = AppDb_data, FILENAME = '<path>.ss')
AS SNAPSHOT OF AppDb;
```

- The statement must run in autocommit mode.
- A snapshot is not a backup. It cannot be backed up or restored, it depends on the source database on the same instance, and it becomes unavailable when the source does. Its size grows as pages change.
- Revert returns the source to the snapshot state. Reverting is unsupported when the source has read-only or compressed filegroups, when a file that was online at snapshot creation is offline, or when more than one snapshot exists. The statement is `RESTORE DATABASE { database_name | @database_name_var } FROM DATABASE_SNAPSHOT = database_snapshot_name;`.
- Drop the snapshot when the change is verified: `DROP DATABASE AppDb_before_change;`

### Least-privilege roles

- `db_datareader` reads every user table and view in every schema except `sys` and `INFORMATION_SCHEMA`. It is not a least-privilege reader.
- `db_datawriter` changes data in every user table. `db_ddladmin` can run `TRUNCATE TABLE`. `db_owner` can do everything in the database.
- Grant reads by schema:

```sql
CREATE ROLE report_reader;
GRANT SELECT ON SCHEMA::rpt TO report_reader;
```

- Give migration accounts a role that holds only the DDL and DML the migration needs. Do not use `db_owner` or `sysadmin` for a migration that runs in a schedule.

### SET options that change behavior

- `SET NOCOUNT ON` suppresses the rows-affected message to the client. `@@ROWCOUNT` is still updated. A driver that reads rows affected from the message receives none. Set it on purpose per procedure or batch.
- `SET QUOTED_IDENTIFIER ON` is the default for ADO, ODBC, and OLE DB. With ON, double quotes delimit identifiers and single quotes delimit literals. With OFF, double quotes delimit literals. The DB-Library default is OFF. Creating or changing indexes on computed columns, indexed views, or filtered indexes needs ON. With OFF, `CREATE`, `UPDATE`, `INSERT`, and `DELETE` fail on tables with those indexes. The setting is captured when a stored procedure is created and it changes parsing only.
- `SET ANSI_NULLS OFF` and the `ANSI_NULLS OFF` database option are deprecated, not removed. From SQL Server 2017 (14.x) the engine always runs ANSI_NULLS as ON, so `WHERE col = NULL` and `WHERE col <> NULL` return zero rows. The OFF rows in the docs' truth table describe what the setting did before the engine forced it ON, not current behavior. The docs still list OFF as the default for DB-Library clients; ANSI_DEFAULTS sets it ON. Use `IS NULL` and `IS NOT NULL`. Indexes on computed columns and indexed views also need ANSI_NULLS ON.

### Azure SQL Database differences

- `READ_COMMITTED_SNAPSHOT` is ON by default, and `ALLOW_SNAPSHOT_ISOLATION` is ON by default. Test code under both settings, because the on-premises default is OFF.
- Changing `READ_COMMITTED_SNAPSHOT` on Azure SQL Database runs in the `master` database.
- The `USE` statement is not available. Connect to the target database.
- Three-part names work only for the current database, and for `tempdb` with `#` or `##` objects. Cross-database queries fail.
- Database snapshots are not available (the page applies to SQL Server only).
- The `BACKUP` statement page lists SQL Server and Azure SQL Managed Instance, not Azure SQL Database. Use automated backups and point-in-time restore. Test a restore into a new database.
- Online index operations, `RESUMABLE`, and `WAIT_AT_LOW_PRIORITY` are documented for Azure SQL Database. The edition table does not apply.
- `SET LOCK_TIMEOUT`, `SET XACT_ABORT`, `SET NOCOUNT`, `SET QUOTED_IDENTIFIER`, and `SET ANSI_NULLS` behave as described above.

## Traps

- Looks safe: a batch of DML in `BEGIN TRANSACTION` with no `SET XACT_ABORT`. A failed statement rolls back alone, and `COMMIT` commits the rest. Fix: `SET XACT_ABORT ON`.
- Looks safe: `RAISERROR` inside a transaction. It does not honor XACT_ABORT, so the transaction keeps running. Fix: `THROW`.
- Looks safe: `ROLLBACK` in a nested procedure. It rolls back the caller's transaction too, because it sets `@@TRANCOUNT` to 0.
- Looks safe: `SET ANSI_NULLS OFF` at the top of an old procedure. Since 2017 it no longer changes behavior, and `= NULL` returns no rows.
- Looks like `DELETE` without `WHERE`: `TRUNCATE TABLE`. It resets identity values, fires no triggers, and fails on `FOREIGN KEY` targets and replicated or temporal tables. The failure comes mid-migration.
- Looks like a safety setting: none found. No safe-update option appears in the pages opened on 2026-12-12, so `DELETE` or `UPDATE` without `WHERE` runs. Guard with a preview count, the `OUTPUT` capture, and a `@@ROWCOUNT` check.
- Looks like a bounded wait: `ALTER DATABASE ... SET READ_COMMITTED_SNAPSHOT ON` with no termination clause. It waits indefinitely, and `LOCK_TIMEOUT` does not apply. Fix: `WITH NO_WAIT`.
- Looks like a low-priority wait: omitting `WAIT_AT_LOW_PRIORITY`. It means normal priority, and the final Sch-M blocks writers.
- Looks online: `ONLINE = ON` on Standard. Standard does not support it.
- Looks online: `ONLINE = ON` inside `BEGIN TRANSACTION`. The S and Sch-M locks are held until the transaction ends.
- Looks resumable: a paused index. A `TABLOCK` insert fails with error 10637 while it is paused.
- Looks like verification: `RESTORE VERIFYONLY ... WITH CHECKSUM` succeeds on a backup whose data is corrupt. Restore it and run `DBCC CHECKDB`.
- Looks like a backup: a database snapshot. It cannot be backed up, it depends on the source, and revert fails on an offline or corrupt database.
- Looks harmless: `READ_COMMITTED_SNAPSHOT` with tempdb sized for the old load. A full tempdb makes reads fail while writes keep working.
- Looks read-only: `db_datareader`. It reads every table and view in every schema.
- Looks harmless: `SET NOCOUNT ON` in a procedure that the application reads row counts from. The count never arrives.
- Looks harmless: `QUOTED_IDENTIFIER OFF` in a migration. Double-quoted text becomes a literal, and indexed view, computed column, and filtered index DDL fails.
- Looks harmless: `OUTPUT INTO` a table with an enabled trigger, a `FOREIGN KEY`, or a `CHECK` constraint. The statement fails.
- Looks harmless: `UPDATE STATISTICS` inside a transaction. It commits on its own and does not roll back.
- Looks like a rollback: `ALTER INDEX ... REORGANIZE` inside a transaction. The reorganize is not undone by the rollback.
- Looks like a single script: `CREATE DATABASE`, `ALTER DATABASE`, `BACKUP`, or `RESTORE` inside `BEGIN TRANSACTION`. These fail.
- Looks portable: `USE dbname` or a cross-database query in a script moved to Azure SQL Database. Both fail.

## Tools and checks

- Lint: SQLFluff 4.6.1 (the cross-engine pick). Command: `timeout 300 sqlfluff lint --dialect tsql migrations/`. Exit status: 0 means no issues, 1 means issues found, 2 means SQLFluff could not complete. A gate fails on 1 and on 2.
- Migration lint: Atlas CLI 1.4.0 (the cross-engine pick from `SKILL.md`). Command: `timeout 120 atlas migrate lint --dir file://migrations --dev-url "docker://sqlserver/2022-latest/dev"`. Exits non-zero when a check configured as an error fails.
- Run a migration: `timeout 900 sqlcmd -S <server> -d AppDb -b -V 16 -l 15 -t 600 -i migrations/0042.sql`. `-b` exits when an error occurs, and `-V 16` sets ERRORLEVEL for errors of severity 16 and above. `-l` is the login timeout in seconds. `-t` is the query timeout in seconds, 1 to 65534. `-b` ends the run at the first error. Keep `SET XACT_ABORT ON` in the script so the open transaction rolls back at that error.
- Tests: tSQLt, the open-source database unit test framework for SQL Server (tsqlt.org). Command: `timeout 900 sqlcmd -S <server> -d AppDb_test -b -V 16 -t 600 -Q "EXEC tSQLt.RunAll;"`. `tSQLt.RunAll` raises `Msg 50000, Level 16` when any test fails or errors, and `sqlcmd -b` exits `1` on severity > 10.
- Integrity: `timeout 3600 sqlcmd -S <server> -d master -b -V 16 -t 3600 -Q "DBCC CHECKDB (N'AppDb_restore') WITH NO_INFOMSGS;"` against a restored copy, never against the production database during a change window. `-b` sets ERRORLEVEL to 1 for an error with severity above 10, so check the severity of the corruption messages on a seeded copy.
- Backup media: `timeout 600 sqlcmd -S <server> -d master -b -V 16 -Q "RESTORE VERIFYONLY FROM DISK = N'<path>' WITH CHECKSUM;"`. A clean result is not proof of data integrity; follow it with the integrity check above.
- Version gate: `sqlcmd -S <server> -Q "SELECT SERVERPROPERTY('ProductVersion'), SERVERPROPERTY('Edition');"` then compare the build with the table in `## Versions and support`.

## Sources

- https://endoflife.date/api/mssqlserver.json
- https://learn.microsoft.com/en-us/troubleshoot/sql/releases/download-and-install-latest-updates
- https://support.microsoft.com/en-us/servicing/sql/sql-server-2025/kb5005684-build-versions
- https://support.microsoft.com/en-us/servicing/sql/sql-server-2025/general-distribution-release/kb5136058-december-2026
- https://support.microsoft.com/en-us/servicing/sql/sql-server-2022/general-distribution-release/kb5136059-december-2026
- https://learn.microsoft.com/en-us/sql/sql-server/what-s-new-in-sql-server-2025
- https://learn.microsoft.com/en-us/sql/database-engine/breaking-changes-to-database-engine-features-in-sql-server-2025
- https://learn.microsoft.com/en-us/sql/database-engine/breaking-changes-to-database-engine-features-in-sql-server-2019
- https://learn.microsoft.com/en-us/sql/database-engine/deprecated-database-engine-features-in-sql-server-2025
- https://learn.microsoft.com/en-us/sql/database-engine/deprecated-database-engine-features-in-sql-server-2022
- https://learn.microsoft.com/en-us/sql/database-engine/deprecated-database-engine-features-in-sql-server-2017
- https://learn.microsoft.com/en-us/sql/sql-server/editions-and-components-of-sql-server-2025
- https://learn.microsoft.com/en-us/sql/sql-server/editions-and-components-of-sql-server-2022
- https://learn.microsoft.com/en-us/sql/t-sql/statements/set-xact-abort-transact-sql
- https://learn.microsoft.com/en-us/sql/t-sql/statements/set-lock-timeout-transact-sql
- https://learn.microsoft.com/en-us/sql/t-sql/statements/set-nocount-transact-sql
- https://learn.microsoft.com/en-us/sql/t-sql/statements/set-ansi-nulls-transact-sql
- https://learn.microsoft.com/en-us/sql/t-sql/statements/set-quoted-identifier-transact-sql
- https://learn.microsoft.com/en-us/sql/t-sql/statements/truncate-table-transact-sql
- https://learn.microsoft.com/en-us/sql/t-sql/statements/alter-table-transact-sql
- https://learn.microsoft.com/en-us/sql/t-sql/statements/alter-index-transact-sql
- https://learn.microsoft.com/en-us/sql/t-sql/statements/alter-database-transact-sql
- https://learn.microsoft.com/en-us/sql/t-sql/statements/alter-database-transact-sql-set-options
- https://learn.microsoft.com/en-us/sql/t-sql/statements/alter-database-scoped-configuration-transact-sql
- https://learn.microsoft.com/en-us/sql/t-sql/statements/create-database-transact-sql
- https://learn.microsoft.com/en-us/sql/t-sql/language-elements/throw-transact-sql
- https://learn.microsoft.com/en-us/sql/t-sql/statements/backup-transact-sql
- https://learn.microsoft.com/en-us/sql/t-sql/statements/restore-statements-verifyonly-transact-sql
- https://learn.microsoft.com/en-us/sql/t-sql/statements/grant-schema-permissions-transact-sql
- https://learn.microsoft.com/en-us/sql/t-sql/database-console-commands/dbcc-checkdb-transact-sql
- https://learn.microsoft.com/en-us/sql/t-sql/queries/output-clause-transact-sql
- https://learn.microsoft.com/en-us/sql/t-sql/functions/rowcount-transact-sql
- https://learn.microsoft.com/en-us/sql/t-sql/functions/trancount-transact-sql
- https://learn.microsoft.com/en-us/sql/relational-databases/indexes/guidelines-for-online-index-operations
- https://learn.microsoft.com/en-us/sql/relational-databases/sql-server-transaction-locking-and-row-versioning-guide
- https://learn.microsoft.com/en-us/sql/relational-databases/performance/optimized-locking
- https://learn.microsoft.com/en-us/sql/relational-databases/databases/database-snapshots-sql-server
- https://learn.microsoft.com/en-us/sql/relational-databases/security/authentication-access/database-level-roles
- https://learn.microsoft.com/en-us/sql/tools/sqlcmd/sqlcmd-utility
- https://learn.microsoft.com/en-us/azure/azure-sql/database/automated-backups-overview
- https://docs.sqlfluff.com/en/stable/usage/cli/
- https://tsqlt.org/
- https://learn.microsoft.com/en-us/sql/relational-databases/indexes/perform-index-operations-online?view=sql-server-ver17
- https://learn.microsoft.com/en-us/sql/t-sql/statements/restore-statements-transact-sql?view=sql-server-ver17
