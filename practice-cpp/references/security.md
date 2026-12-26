# C++ security hazards

Grounded on 2026-12-12.

Read this file when the task handles untrusted input, authentication, secrets, cryptography, deserialization, file paths, or subprocesses. Each row shows the unsafe form, the safe form, and the detector.

| Unsafe form | Safe form | Detector |
|---|---|---|
| `std::system(cmd)` built from input | `posix_spawn` or `fork` plus `execve` with an argument array, no shell in between | review; `system` runs the command through `/bin/sh -c` |
| `printf(user_input)` or any C printf with a runtime format | `std::format` with a literal format string | `-Wformat-security`, which warns on `printf` calls whose format is not a literal and has no arguments |
| `reinterpret_cast` over untrusted bytes with no length check | check the length first, then `memcpy` into an aligned local object | UBSan flags misaligned or null access; ASan flags the overrun |
| `operator[]` on an index derived from input | `at()` for checked access | review; an out of range index must not reach `operator[]` |
| Key material left in a `std::string` or buffer after use | overwrite with `explicit_bzero` or `memset_explicit`, which the compiler is guaranteed not to remove | review; plain `memset` can be optimized away |
| `strcpy`, `sprintf`, or `gets` surviving in C style code | `snprintf`, `std::string`, or `std::format` with no raw buffer | `bugprone-unsafe-functions` |

```cpp
#include <format>
#include <string>

std::string name = "ada";
auto msg = std::format("user {} logged in", name);
```

## Sources

- `system` runs the command through `/bin/sh -c`: <https://man7.org/linux/man-pages/man3/system.3.html>
- `-Wformat-security` warns on `printf` and `scanf` calls whose format is not a string literal and has no format arguments: <https://gcc.gnu.org/onlinedocs/gcc/Warning-Options.html>
- `std::format` takes a compile time checked format string: <https://en.cppreference.com/w/cpp/utility/format/format>
- UBSan misaligned and null checks: <https://clang.llvm.org/docs/UndefinedBehaviorSanitizer.html>
- `explicit_bzero` and `memset_explicit` are not removed as unnecessary: <https://sourceware.org/glibc/manual/2.43/html_node/Erasing-Sensitive-Data.html>
- `bugprone-unsafe-functions` flags `gets`, `strcpy`, `sprintf`: <https://clang.llvm.org/extra/clang-tidy/checks/bugprone/unsafe-functions.html>
