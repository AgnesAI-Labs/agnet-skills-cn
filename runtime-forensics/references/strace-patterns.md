# strace and ltrace recipes

Use this when a filtered trace points at a syscall class and you need the exact command for that case. Every flag here was checked against strace 6.19 and ltrace 0.7.91 or read from their man pages.

## Filter classes

`-e` takes qualifiers. `trace=` selects syscalls, `signal=` selects delivered signals, and `read=`/`write=` select descriptors whose buffers are dumped. A `%` name is a syscall class rather than one syscall:

| Class | Covers | Example |
|---|---|---|
| `%file` | Path and file operations: `openat`, `stat`, `access`, `rename`, `unlink` | `-e trace=%file` |
| `%process` | Process creation, execution, and exit: `clone`, `execve`, `exit_group`, `wait4` | `-e trace=%process` |
| `%signal` | Signal setup and handling syscalls | `-e trace=%signal` |
| `%desc` | Descriptor operations: `close`, `dup`, `pipe2`, `fcntl` | `-e trace=%desc` |
| `%network` | Socket operations: `socket`, `bind`, `connect`, `accept`, `sendto` | `-e trace=%network` |
| `%memory` | Mapping and allocation: `mmap`, `mprotect`, `munmap`, `brk` | `-e trace=%memory` |
| `%creds` | Credentials and privileges: `setuid`, `setgid`, `capget`, `prctl` | `-e trace=%creds` |

Mix classes and single syscalls in one `trace=` list, and use the full `%` form in saved commands so the class stays readable. `-e %file` is shorthand for `-e trace=%file`. For decoding rather than selection, `-e abbrev=`, `raw=`, and `escape=` control how much of each argument is printed; see Detail and profile flags below.

## Failure-only flags

`-Z` (verified as `--failed-only` in `strace --help`) prints only syscalls that returned an error, keeping the `= -1 ERRNO (message)` tail on each line. Combine it with `-f` and a class to follow children and keep only their failures, for example `strace -f -Z -e trace=%file ./myapp`. A successful retry after a failed probe stays hidden under `-Z`, so drop it when the sequence of attempts matters. `-Z` does not change which syscalls run or the exit status reported for the traced program. `-z` is the inverse, printing only syscalls that returned successfully, so select successes only with `-z` combined with the same class filter.

## Errno table

| Errno | Meaning in a trace | First trace check |
|---|---|---|
| `ENOENT` | A path component, file, or library does not exist | The exact path argument and the last attempt in the search order |
| `ENOTDIR` | A path component used as a directory is not a directory | `openat`/`stat` arguments on that path |
| `EISDIR` | A directory was opened or written as if it were a file | `openat` flags and the following `write` |
| `EACCES` | Permission denied by mode bits or an access check | The descriptor/path in `-y` output and the operation |
| `EPERM` | Operation not permitted by policy, capability, or a `RO` mount | The syscall and any preceding `%creds` call |
| `ELOOP` | Too many symbolic-link traversals | `readlink`/`stat` on each link in the path |
| `ENOEXEC` | Not an executable format, wrong architecture, or bad interpreter line | The failing `execve` and its interpreter path |
| `ENOMEM` | Allocation or mapping refused | `mmap`/`brk` arguments and any nearby `setrlimit` |
| `EAGAIN` / `EWOULDBLOCK` | Non-blocking operation would block; often normal | Descriptor flags and a later `poll`/`epoll_wait` |
| `EINTR` | A signal interrupted the call; the kernel may restart it | The signal delivery and any repeated call |
| `EINPROGRESS` | Non-blocking `connect` is still in flight; normal | The later `poll` result or `getsockopt(SO_ERROR)` |
| `ECONNREFUSED` | Nothing listens at the connect address | The `connect` sockaddr argument |
| `ETIMEDOUT` | A connect or I/O operation timed out | The address or descriptor and the elapsed `-T` time |
| `EADDRINUSE` | The bind address or port is already held | The `bind` argument and any earlier `bind` |
| `EPIPE` | Write side of a broken pipe or closed socket | The following `SIGPIPE` handling |
| `ENOSPC` | No space left on the filesystem or quota exhausted | The `write`/`fallocate` descriptor and path in `-y` output |
| `EXDEV` | Rename or link across filesystems | Both path arguments to `rename`/`renameat2`/`linkat` |
| `EROFS` | Write attempted on a read-only filesystem or mount | The `openat` mode flags on that path |
| `ESRCH` | No such process for a signal or wait target | The pid argument to `kill`/`wait4` |

## Detail and profile flags

| Flag | Effect | Use it when |
|---|---|---|
| `-f` | Follow forks/clones and prefix lines with the pid | Any multi-process or multi-threaded program |
| `-ff` with `-o FILE` | Write one trace file per pid, named `FILE.pid` | Long traces from many children |
| `-p PID` | Attach to a running process instead of starting one | Reproducing a startup-only run is not possible |
| `-s LEN` | Raise the string truncation limit from the default | Paths, addresses, or payloads are cut off |
| `-v` | Verbose decoding of structures | Time, socket, or request structs print abbreviated |
| `-x` / `-xx` | Hex-escape non-printing characters, or all characters, in strings | Binary payloads in `read`/`write` buffers |
| `-y` | Show the path behind a descriptor, as in `read(3</etc/passwd>, ...)` | Descriptor numbers alone do not identify the file |
| `-k` | Print a stack trace for each syscall | The caller, not just the syscall, is needed |
| `-i` | Print the instruction pointer at syscall entry | Correlating a trace line with a code address |
| `-r` | Relative timestamp between successive lines | Ordering stalls across processes |
| `-t` / `-tt` | Timestamp per line, with microseconds at `-tt` | Absolute ordering against logs |
| `-T` | Print the duration of each syscall | One call class dominates wall time |
| `-a COLUMN` | Align return values at a column | Scanning long traces by eye |
| `-o FILE` | Write the trace to a file instead of stderr | The trace must survive a long run |
| `-q` | Suppress attach, detach, and exit messages | Piping the trace into another command |
| `-u USER` | Trace only syscalls made by that user | A root helper pollutes the trace |
| `-e read=FD` / `-e write=FD` | Dump buffers for matching descriptors (`all` for every one) | The syscall is known but its payload is not |

For a profile, `-c` prints the summary table below at exit and `-f` folds children into it. `-w` switches that table from system time to wall-clock time per call. Read the `errors` column before the `usecs/call` column: a high-error call is usually a retry loop, while a high `usecs/call` with few errors is a genuinely slow or blocking call.

## ltrace grammar and PLT limit

The ltrace filter grammar is `{[+-][symbol_pattern][@library_pattern]}`. Join include patterns with `+`, and a `-@library` term excludes that library:

```bash
ltrace -e 'malloc+calloc+free' ./myapp
ltrace -e 'malloc+free-@libc.so*' ./myapp
ltrace -l 'libssl.so*' ./myapp
```

Symbol and library patterns are globs (`*`, `?`). `@library` restricts a symbol pattern to calls into that library, and `-l 'libpattern'` traces every call into one library instead of naming symbols.

PLT limit: ltrace sees calls only where they cross a PLT stub of a dynamically linked binary. It misses statically linked calls, inlined code, direct syscall instructions, calls through function pointers inside the same binary, internal library calls that never cross a PLT, and vDSO functions. Absence from an ltrace run is not proof that the function was never called; confirm dynamic linking first (see `dynamic-linking` and `elf-inspection`), then cross-check at the syscall boundary with strace.

## Tracing permission

Permission to trace is separate from permission the traced program needs. Starting your own child under the same uid normally works. Attaching with `-p` to another process needs the same uid and a dumpable target, or root/`CAP_SYS_PTRACE`; under Yama `ptrace_scope` 1 a tracer must also be an ancestor of the target, scope 2 is admin-only, and scope 3 allows no ptrace. Check the live value at `/proc/sys/kernel/yama/ptrace_scope` before blaming the program. Inside a container, `ptrace` also needs `CAP_SYS_PTRACE` and a seccomp profile that allows it; see Containers below. A tracer-side refusal reads `strace: attach: ptrace(PTRACE_ATTACH, pid): Operation not permitted` or `No such process` on stderr before any traced syscall prints, which is different from an `EACCES` errno returned to the program inside the trace.

## Atomic-publication supplied-evidence rules

Atomic publication means a reader sees either the old complete file or the new complete file, never a partial one, after a single rename. Apply these rules to the evidence actually supplied in a trace:

1. Claim only syscalls present in the supplied trace, with their arguments and return values. A step filtered out or outside the traced range is unproven, not absent.
2. The full sequence, in trace order and usually on one pid, is: create a temporary file in the same directory as the target (`openat` with `O_TMPFILE` or a temp path), write the complete contents, `fsync`/`fdatasync` the file descriptor, close it, `rename`/`renameat`/`renameat2` onto the target, then `fsync` the containing directory descriptor. Each step must return success (`= 0`) for the chain to hold.
3. Same-directory evidence matters: the temp path and target path must resolve to the same filesystem, or the rename fails with `EXDEV` and publication is not atomic.
4. `fsync` on the file before rename proves the contents reach storage before they become visible; the directory `fsync` after rename proves the rename itself is durable. A rename alone proves only in-cache visibility, not crash durability.
5. Opening the target itself with `O_TRUNC` and rewriting it in place is not atomic publication, even when the final contents are correct.
6. Name the exact form shown, such as `renameat2` with `RENAME_EXCHANGE` or `linkat` plus `unlink`. Do not generalize one form's guarantees to another.

## When the trace lies

The trace is accurate at the kernel boundary; the misleading readings below come from what the trace cannot show:

| Observation | Misleading read | Check instead |
|---|---|---|
| No matching syscall in a filtered trace | It never happened | The filter, `-f` for children, and whether tracing started before the event |
| Repeated `ENOENT` attempts before a success | The file is missing | Loader/search-path probes; read the last attempt and the successful return |
| Short `read` return | End of file or corruption | Normal for pipes and sockets; look for the loop that continues reading |
| No `write` yet for produced output | Output was lost | Buffered stdio; look for the later flush, `fflush`, or exit |
| No `clock_gettime` lines | Time was never read | The vDSO serves these calls without entering the kernel; strace cannot see them |
| No ltrace lines for a library function | The function was never called | The PLT limit above; cross-check with strace |
| Interleaved lines with no pid prefix | One thread executed in that order | Re-run with `-f` so each line carries its pid |
| Truncated string argument | The value really ends there | Re-run with a larger `-s` |
| `EINTR` followed by the same call again | The operation failed permanently | A signal interrupted it and the kernel restarted the call |
| Trace ends at `SIGSYS` or `SIGKILL` | The last syscall crashed | Seccomp or the OOM killer acts outside the program; the last call is a witness, not necessarily the cause |
| Successful `read` from an unlinked path | The path must still exist | The descriptor was opened before `unlink`; `-y` shows the deleted path |
| Relative `openat` path | The path is relative to the working directory | Resolve it against the `dirfd` argument, shown with `-y` |

## Trace-only boundary

Tracing observes the program as it is; it does not fix a missing library, change permissions or limits, edit configuration, restart a service, or kill a process. Capture the trace, report the syscall and errno that failed, and treat any repair as a separate, separately authorized step.

## Line format

Each traced call prints its arguments and its return value. Failed calls add the errno name and message.

```text
syscall(arg1, arg2, ...) = return_value [-ERRNO (message) on failed calls]
```

```text
openat(AT_FDCWD, "/etc/passwd", O_RDONLY) = 3
read(3, "root:x:0:0:root:/root:/bin/bash\n"..., 4096) = 1234
mmap(NULL, 4096, PROT_READ|PROT_WRITE, MAP_PRIVATE|MAP_ANONYMOUS, -1, 0) = 0x7f1234567000
clone(child_stack=NULL, flags=CLONE_VM|CLONE_FS|...) = 12346
openat(AT_FDCWD, "/missing", O_RDONLY) = -1 ENOENT (No such file or directory)
+++ exited with 0 +++
```

`-y` adds the path behind each descriptor, as in `read(3</etc/passwd>, ...)`. `-f` follows forks and prefixes each line with its PID, as in `[pid 12346]`.

## Binary will not start

Run one of these commands. `ENOEXEC` means the binary targets another architecture or has a bad interpreter line. `ENOENT` on a `.so` path means a missing shared library.

```bash
strace -f -e trace=execve ./myapp
strace -Z -e trace=openat ./myapp
```

For the loader's own search, `dynamic-linking` covers `LD_DEBUG` and RPATH. `elf-inspection` reads the binary's declared dependencies.

## File not found

The first command shows every failing path operation. The second lists every path the program tried, in order. The order of attempts shows the search path the program walks. The first `ENOENT` in the expected directory usually marks the misconfiguration.

```bash
strace -f -Z -e trace=%file ./myapp
strace -e trace=openat ./myapp 2>&1 | grep -o '"[^"]*"'
```

## Network

The first command shows every connection attempt with its address. The second covers sockets, binds, sends, and receives. The third isolates the DNS path through resolver files and port 53.

```bash
strace -f -s 256 -e trace=connect ./myapp
strace -f -e trace=%network -s 256 ./myapp
strace -f -e trace=openat,connect,sendto,recvfrom ./myapp 2>&1 | grep -E 'resolv|:53'
```

`ECONNREFUSED` on `connect` means nothing listens at that address. `EADDRINUSE` on `bind` means the port is held. `EINPROGRESS` on a non-blocking `connect` is normal. The result arrives in a later `poll` or `getsockopt`.

## Permissions and policy

The first command shows `EACCES` and `EPERM` with the operation that hit them. The second isolates credential and capability calls. The third shows the last calls before a `SIGSYS` from seccomp or a `SIGKILL`.

```bash
strace -f -Z -e trace=%file,%creds ./myapp
strace -f -e trace=%creds ./myapp
strace -f ./myapp 2>&1 | tail -20
```

## Memory

The first command shows refused allocations. The second shows mapping and limit calls.

```bash
strace -e trace=%memory ./myapp 2>&1 | grep -E 'ENOMEM'
strace -e trace=mmap,getrlimit,setrlimit,prlimit64 ./myapp
```

## Summary profile

```text
% time     seconds  usecs/call     calls    errors syscall
------ ----------- ----------- --------- --------- ----------------
 62.34    0.012456         124       100        12 read
 18.91    0.003782          37       102           write
 11.23    0.002246        1123         2           futex
```

`% time` shows where kernel time goes. `usecs/call` marks blocking calls. `errors` marks retries. `strace -c -f` includes children. `-w` switches the table to wall-clock time per call instead of system time.

## ltrace filters

The filter grammar is `{[+-][symbol_pattern][@library_pattern]}`. Join symbols with `+`. Prefix with `-` to exclude.

```bash
ltrace -e malloc+calloc+realloc+free ./myapp
ltrace -e 'str*' ./myapp
ltrace -e 'fopen+fclose+fread+fwrite' ./myapp
ltrace -e 'printf+fprintf+sprintf+snprintf' -s 256 ./myapp
ltrace -e 'pthread_*' ./myapp
ltrace -e 'dlopen+dlsym+dlclose' ./myapp
ltrace -e 'malloc+free-@libc.so*' ./myapp
ltrace -l 'libssl.so*' ./myapp
```

`'str*'` globs over string functions. The `malloc+free-@libc.so*` form traces `malloc` and `free` from anywhere except libc itself. `-l 'libssl.so*'` traces every call into one library.

## From strace to the code location

`-k` prints a stack for each traced syscall. That stack is often enough to find the caller.

```bash
strace -k -Z -e trace=openat ./myapp
```

When you need a breakpoint, catch the syscall in `gdb` directly.

```text
(gdb) catch syscall openat
(gdb) run
(gdb) bt
```

## Containers

`ptrace` is not in the default container capability set. For Docker, add `SYS_PTRACE` to the run. For Kubernetes, add `SYS_PTRACE` under `securityContext.capabilities.add`. Confirm tracing works with a trivial command inside the container before tracing the real workload.

```bash
docker run --cap-add=SYS_PTRACE image strace ./myapp
strace -o /dev/null true
```
