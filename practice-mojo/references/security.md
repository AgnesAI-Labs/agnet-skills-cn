# Mojo security hazards

Grounded on 2026-12-12.

Use this file when the task handles untrusted input, authentication, secrets, cryptography, deserialization, file paths, or subprocesses. Memory bugs that only threaten stability live in `common-failures.md`; a hazard stated here is not stated there.

| Unsafe form | Safe form | Detector |
|---|---|---|
| A variadic C call without argument counts, such as `snprintf` with only fixed arguments | Pass `num_fixed_args=3` so ABIs that route variadic and fixed arguments differently place each value correctly <https://mojolang.org/docs/manual/interop/libraries.md> | Run the call on every target triple in CI; compare with `mojo build --print-effective-target` |
| Loading an unversioned `.so` name that belongs to a dev package (often a linker script, not a library) | Select the ABI-versioned runtime name with `platform_map` (`linux="libcurl.so.4"`), and resolve the name with `ldconfig -p` <https://mojolang.org/docs/manual/interop/libraries.md> | `OwnedDLHandle(...)` fails fast at load; confirm the name with `ldconfig -p \| grep libcurl` |
| Assuming an optional library or symbol exists | Wrap `OwnedDLHandle(LIB)` in `try`/`except` for fallback, and probe versioned symbols with `check_symbol` before `get_function` <https://mojolang.org/docs/manual/interop/safety.md> | A test with the library hidden takes the `except` path |
| A comparison callback for `qsort` that captures Mojo state or returns `a - b` | Mark the callback `abi("C")` with no captures; compare with `<` and return `-1` or `a > b`, since large differences overflow a subtraction <https://mojolang.org/docs/manual/interop/data-types.md> <https://mojolang.org/docs/manual/interop/passing-data-to-c.md> | Sort a fixture with extreme values and assert the order |
| Raw memory handled with unchecked reads or writes past the handle lifetime | Initialize with `unsafe_write`, end values with `unsafe_take_pointee` or `unsafe_deinit_pointee`, and never read past `dealloc` <https://mojolang.org/docs/manual/pointers/using-pointers.md> <https://mojolang.org/docs/std/memory/alloc.md> | `mojo build --sanitize address -g` <https://mojolang.org/docs/cli/build.md> |
| An out-pointer passed to C through an `imm` argument | Copy the value into a local `var` (or take a `mut` argument) and pass `Pointer(to=value)`, since an `imm` slot fails quietly and can leave the value unchanged, because a C write through it is undefined behavior <https://mojolang.org/docs/manual/interop/passing-data-to-c.md> | Assert the value C writes through the pointer (for example the `frexp` exponent) in a test |
| A `String` passed to a callable from `get_function()` | Pass `as_c_string_span()` instead; the callable reads the struct bytes as a pointer, so C gets a wrong value with no error <https://mojolang.org/docs/manual/interop/safety.md> | Call the function on a long input and assert the exact result |
| A C pointer into its own library declared with a static origin | Borrow the return from the handle (`comptime lib_origin = ImmOrigin(origin_of(lib))`, as in `Pointer[c_char, lib_origin]`); a static origin compiles and reads freed memory once the handle closes the library <https://mojolang.org/docs/manual/interop/safety.md> | Inspect the declared return type: it must borrow from the handle, so an `ImmStaticOrigin` annotation is the defect |
| A `.mojoc` package or binary shipped without its Python environment | Pin the interpreter and packages in `pixi` and deploy the environment with the binary <https://mojolang.org/docs/manual/python/python-from-mojo.md> | Launch the binary outside `pixi shell`; it must find its modules or fail with a planned message |

## Sources

- https://mojolang.org/docs/manual/interop/libraries.md, https://mojolang.org/docs/manual/interop/safety.md, https://mojolang.org/docs/manual/interop/data-types.md, and https://mojolang.org/docs/manual/interop/passing-data-to-c.md support `num_fixed_args`, `platform_map`, ABI-versioned names, `try`/`except` loading, `check_symbol`, the `abi("C")` thin-callback rule, the subtraction-overflow warning, the `imm` out-pointer trap, the `as_c_string_span()` rule for `String` arguments to `get_function()` callables, and the handle-borrowed return-pointer rule.
- https://mojolang.org/docs/manual/pointers/using-pointers.md supports the `unsafe_write`, `unsafe_take_pointee`, and `unsafe_deinit_pointee` lifecycle.
- https://mojolang.org/docs/std/memory/alloc.md supports the borrowed-pointer rule behind never reading past `dealloc`.
- https://mojolang.org/docs/cli/build.md supports `--sanitize address` and `--print-effective-target`.
- https://mojolang.org/docs/manual/python/python-from-mojo.md supports the `pixi` environment practice for Python interop.
