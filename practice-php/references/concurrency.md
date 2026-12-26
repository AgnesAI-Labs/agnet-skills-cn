# Concurrency

Grounded on 2026-12-12.

PHP runs shared-nothing: each request gets its own memory, so concurrent work means child processes plus pipes. There are no threads, locks, or channels in the core pick set. Each row names the unsafe shape, the safe replacement, and the check.

## Hazard rows

| Unsafe form | Safe form | Detector | Source |
|---|---|---|---|
| `fwrite($pipes[0], $big)` followed by `stream_get_contents($pipes[1])` and then `proc_close()`, with the write pipe still open | Close each write pipe with `fclose()` before reading to end of file and before `proc_close()`; the manual calls out that open pipes at `proc_close()` time cause a deadlock. For input larger than the pipe buffer, do not write and then read in sequence: a child that writes output while it reads input fills both pipes and both sides block. Give the child its input as a file descriptor, `[0 => ['file', $path, 'r']]`, or multiplex both pipes with `stream_select()` | Reproduce with a payload larger than the pipe buffer and a `timeout` around the script | <https://www.php.net/manual/en/function.proc-open.php> |
| A long child stopped with the parent on CTRL events on Windows | Pass `['create_process_group' => true]` in `$options` on Windows so the child handles CTRL events on its own | `rg -N "proc_open\(" --glob '*.php' src` and check `$options` on Windows paths | <https://www.php.net/manual/en/function.proc-open.php> |
| Descriptors numbered past `2` used for co-process secrets on Windows | Keep child I/O on descriptors `0`, `1`, and `2` when the code must run on Windows; descriptors past `2` are not reachable by the child there | `php -r 'echo PHP_OS_FAMILY;'` on the target runner | <https://www.php.net/manual/en/function.proc-open.php> |
| `proc_open($cmd, $spec, $pipes, null, null)` inheriting the parent environment with secrets in it | Pass an explicit `$env_vars` allowlist and an absolute `$cwd` so the child sees only what it needs | Dump `$_ENV` in a fixture child and diff against the allowlist | <https://www.php.net/manual/en/function.proc-open.php> |
| A request that holds the session open while waiting on a slow child process or remote call, blocking the user's other requests | Open read-only sessions with `session_start(['read_and_close' => true])` and call `session_commit()` as soon as writes are done | Reproduce with two concurrent requests on one session ID and compare wall time with and without the fix | <https://www.php.net/manual/en/features.session.security.management.php> |

## Example

Feed input from a file, read output to end of file, then close the process. Writing a large input to a pipe before reading can block both sides:

```php
<?php
$proc = proc_open([$bin, $arg], [0 => ['file', $inputPath, 'r'], 1 => ['pipe', 'w']], $pipes, '/tmp', ['PATH' => '/usr/bin']);
$out = stream_get_contents($pipes[1]);
fclose($pipes[1]);
$code = proc_close($proc);
```

## Sources

- `create_process_group` option (Windows only) for CTRL handling, added in 7.4.0: <https://www.php.net/manual/en/function.proc-open.php>
- Close pipes before `proc_close()` to avoid deadlock, Windows descriptors past `2` unreachable: <https://www.php.net/manual/en/function.proc-open.php>
- `file` descriptor type in the descriptor spec: <https://www.php.net/manual/en/function.proc-open.php>
- `$cwd` must be absolute or `null`, `null` `$env_vars` reuses the parent environment: <https://www.php.net/manual/en/function.proc-open.php>
- Minimize session locking with read-only sessions and `session_commit()`: <https://www.php.net/manual/en/features.session.security.management.php>
