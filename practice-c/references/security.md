# C security hazards

Grounded on 2026-12-12.

Read this file when the task handles untrusted input, authentication, secrets, cryptography, deserialization, file paths, or subprocesses. Each row shows the unsafe form, the safe form, and the detector.

| Unsafe form | Safe form | Detector |
|---|---|---|
| `gets(buf)` | `fgets(buf, sizeof buf, stdin)`, then strip the newline | `bugprone-unsafe-functions`, which lists `gets` and suggests `fgets` |
| `strcpy` or `sprintf` into a fixed buffer | `snprintf(dest, sizeof dest, ...)` with a checked return | `bugprone-unsafe-functions`, which lists both |
| `scanf("%s", buf)` with no width | `scanf("%63s", buf)` sized to the buffer, or `fgets` plus `sscanf` | review; `-Wformat-security` does not flag a literal format |
| `printf(user_input)` where the input becomes the format string | `printf("%s", user_input)` | `-Wformat-security`, which warns on `printf` and `scanf` calls whose format is not a literal and has no arguments |
| `malloc(n * size)` on untrusted counts | `calloc(n, size)`, which returns an error when the product overflows | manual review; `calloc` fails closed where `malloc` would wrap |
| `realloc(p, n * size)` on untrusted counts | `reallocarray(p, n, size)`, which fails safely when the product overflows | manual review; `reallocarray` fails closed where `realloc` would wrap |
| `system(cmd)` or `popen(cmd)` built from input | `posix_spawn` or `fork` plus `execve` with an argument array, no shell | review; `system` runs the command through `/bin/sh -c` |
| `rand()` for tokens, nonces, or session ids | `getrandom` or `arc4random` (glibc 2.36 and later) | review; `rand` output is predictable |
| `open(path)` following a link the attacker controls | `open` with `O_NOFOLLOW`, or `openat2` with `RESOLVE_BENEATH` (glibc has no wrapper, so call it through `syscall(SYS_openat2, ...)`) | review; `RESOLVE_BENEATH` fails lookups that escape the directory |
| `memcpy(dest, src, len)` with an untrusted length | compare the length against the destination size first, then copy | ASan flags the overrun; UBSan flags misaligned or null pointers, not lengths |

```c
#include <stdio.h>

int read_word(char buf[64])
{
    if (scanf("%63s", buf) != 1) {
        return -1;
    }
    return 0;
}
```

## Sources

- `bugprone-unsafe-functions` lists `gets`, `strcpy`, and `sprintf`, and suggests `fgets` for `gets`: <https://clang.llvm.org/extra/clang-tidy/checks/bugprone/unsafe-functions.html>
- `strcpy` performs no bounds checking: <https://www.kernel.org/doc/html/latest/process/deprecated.html>
- `-Wformat-security` warns on `printf` and `scanf` calls whose format is not a string literal and has no format arguments: <https://gcc.gnu.org/onlinedocs/gcc/Warning-Options.html>
- `calloc` and `reallocarray` fail safely on overflow; `malloc` and `realloc` do not: <https://man7.org/linux/man-pages/man3/calloc.3.html>
- `system` runs the command through `/bin/sh -c`: <https://man7.org/linux/man-pages/man3/system.3.html>
- `arc4random` in glibc since 2.36: <https://man7.org/linux/man-pages/man3/arc4random.3.html>
- `openat2` `RESOLVE_BENEATH` confines path resolution, and glibc provides no wrapper: <https://man7.org/linux/man-pages/man2/openat2.2.html>
- UBSan misaligned and null checks: <https://clang.llvm.org/docs/UndefinedBehaviorSanitizer.html>
