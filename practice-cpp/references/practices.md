# C++ review practices

Grounded on 2026-12-12.

Read this file when reviewing existing C++ code or designing a public C++ API. Each row pairs a bad practice with the best practice and names the failure the bad one causes.

| Bad practice | Best practice | Failure the bad one causes |
|---|---|---|
| Raw `new` and `delete` with manual cleanup on every path | `std::unique_ptr` from `std::make_unique`, `std::shared_ptr` only for true shared ownership | leak on an early return or an exception between acquire and release |
| C style cast `(T)x` that hides intent | `static_cast`, `dynamic_cast`, `const_cast`, or `reinterpret_cast` spelling out the conversion | a later type change silently becomes a reinterpret instead of a compile error |
| Pointer plus size parameters `void f(const T*, size_t)` | `std::span<const T>` carrying the extent with the pointer | caller passes a count that does not match the buffer |
| Throwing exceptions for routine recoverable failures | return `std::expected<T, E>` for expected failure paths, throw only for contract violations | callers cannot see the failure in the signature and skip handling it |
| Single argument constructor left implicit | mark it `explicit` unless implicit conversion is the documented purpose | silent conversions pick surprising overloads |
| Storing a `std::string_view` past the expression that made it | take `string_view` by value for read only use, store `std::string` for retained data | dangling view after the temporary dies |
| Query function without `[[nodiscard]]` | mark pure queries `[[nodiscard]]` so dropped results warn | a discarded return hides a failed check |
| Move operations that can throw | mark move constructor and move assignment `noexcept` | standard containers fall back to copying instead of moving |
| Unchecked `opt.value()` on a `std::optional` that may be empty | test `has_value()` first or use `value_or` for the default | undefined behavior on an empty optional, flagged by the unchecked access check |

```cpp
std::expected<Config, std::string> load(std::span<const char> data);
```

## Sources

- Ownership, casts, `span`, `expected`, `explicit`, `string_view`, `nodiscard`, `noexcept` moves: <https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines>
- `bugprone-unchecked-optional-access` flags accesses to the value that are not locally guarded by an existence check: <https://clang.llvm.org/extra/clang-tidy/checks/bugprone/unchecked-optional-access.html>
