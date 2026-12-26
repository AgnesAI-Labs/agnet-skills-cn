# C review practices

Grounded on 2026-12-12.

Read this file when reviewing existing C code or designing a public C API. Each row pairs a bad practice with the best practice and names the failure the bad one causes.

| Bad practice | Best practice | Failure the bad one causes |
|---|---|---|
| Positional struct initializer that breaks when a field is added | designated initializers such as `.len = n, .buf = p` | a reordered or extended struct silently misinitializes |
| Ignoring the return of `scanf`, `fread`, or `malloc` | test the count or pointer before touching the data | uninitialized data used as if it were input |
| `qsort` comparator written as `return a - b` | compare with explicit branches returning `-1`, `0`, or `1` | wrong order when the subtraction wraps, plus a signed overflow report under UBSan |
| `p = realloc(p, n)` assigned over the source pointer | assign to a temporary, test for null, then replace the source | the original block leaks when the call fails |
| `free(p)` in a long lived struct without clearing it | set the member to null right after `free` | use after free on the next access |
| `kmalloc(n * size)` with open coded arithmetic in kernel code | `kmalloc_array(n, size)` or `struct_size(h, item, count)` | undersized kernel allocation from a wrapped product |
| `strcpy` or `strncpy` in kernel code | `strscpy`, which always terminates the destination | unterminated string, since `strncpy` was removed from the kernel for this reason |
| Hand rolled overflow tests around size math | `ckd_add`, `ckd_mul`, and friends from `stdckdint.h` | a missed edge case in the manual test |
| Exposing struct fields that callers must not touch | opaque `struct foo *` in the public header, fields visible only in the `.c` file | callers depend on layout, so every field change breaks the ABI (unconfirmed on 2026-12-12) |

```c
#include <errno.h>
#include <stddef.h>
#include <stdckdint.h>

int alloc_items(size_t n, size_t item_size, size_t *total)
{
    if (ckd_mul(total, n, item_size)) {
        return -ENOMEM;
    }
    return 0;
}
```

## Sources

- Designated initializers: <https://www.open-std.org/jtc1/sc22/wg14/>
- `realloc` leaves the original block untouched when it fails: <https://man7.org/linux/man-pages/man3/calloc.3.html>
- UBSan signed integer overflow report text: <https://clang.llvm.org/docs/UndefinedBehaviorSanitizer.html>
- `struct_size`, `kmalloc_array`, `strscpy`, `strncpy` removal in the kernel: <https://www.kernel.org/doc/html/latest/process/deprecated.html>
- `stdckdint.h` checked arithmetic in GCC 14: <https://gcc.gnu.org/gcc-14/changes.html>
