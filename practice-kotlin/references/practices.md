# Kotlin practices

Grounded on 2026-12-12.

Load this file when reviewing existing code or designing a public API. Everyday writing defaults stay in `SKILL.md`.

## Public API and binary compatibility

| Bad practice | Best practice | Failure the bad form causes |
|---|---|---|
| Omitting explicit visibility and return types on published declarations | Enable explicit API mode (`explicitApi()`) and write return types on all public functions and properties | Changing an implementation changes the inferred public return type and breaks downstream callers <https://kotlinlang.org/docs/api-guidelines-simplicity.html> |
| Shipping a library without checking ABI diffs across releases | Enable `abiValidation()` in `build.gradle.kts` and gate CI with `./gradlew checkKotlinAbi` (update with `./gradlew updateKotlinAbi`) | Unintended bytecode changes ship and fail at link time in downstream binaries <https://kotlinlang.org/docs/gradle-binary-compatibility-validation.html> |
| Exposing a `data class` in a public library API | Expose a regular `class` or `sealed interface` hierarchy with manual constructors and equality | Adding a property changes the primary constructor and generated `copy` signatures, and reordering breaks `componentN` <https://kotlinlang.org/docs/api-guidelines-backward-compatibility.html> |
| Widening or narrowing a published return type (such as `Collection` to `List`) | Keep the declared return type fixed and add a new function if the return type must change | Binaries compiled against the old JVM method descriptor crash with `NoSuchMethodError` even when source compiles <https://kotlinlang.org/docs/api-guidelines-backward-compatibility.html> |
| Adding `AnnotationTarget.PROPERTY` to a published annotation that only had `AnnotationTarget.FIELD` | Keep published annotation targets fixed, or document `@field:` use-site targets up front | Kotlin prefers `property` over `field`, hiding unqualified annotations from Java reflection and processors <https://kotlinlang.org/docs/api-guidelines-backward-compatibility.html> |
| Changing an `@PublishedApi internal` declaration as if it were private | Treat `@PublishedApi` declarations as public ABI with full deprecation cycles | Public `inline` functions copy direct bytecode references into caller modules, so renaming breaks binaries <https://kotlinlang.org/docs/api-guidelines-backward-compatibility.html> |
| Removing a published API directly or using `@RequiresOptIn` for deprecation | Run a `@Deprecated` cycle with `replaceWith` across releases (`WARNING`, `ERROR`, `HIDDEN`); reserve `@RequiresOptIn` for preview, experimental, or delicate APIs | Users get unresolved references on minor upgrades or confuse opt-in markers with removal notices <https://kotlinlang.org/docs/api-guidelines-backward-compatibility.html> |
| Setting a library's `-language-version` and `-api-version` higher than consumers can run | Pin `-language-version` and `-api-version` to the oldest version needed within the compiler's supported floor; JVM consumers can lag by one language version, while other targets require the same or newer | Consumers on older compilers or runtimes cannot upgrade to the library <https://kotlinlang.org/docs/api-guidelines-backward-compatibility.html> |

## Domain modeling, state, and resources

| Bad practice | Best practice | Failure the bad form causes |
|---|---|---|
| Using `open class` or `interface` for a closed domain union, or adding an `else` branch over `sealed` or `enum` values | Declare `sealed interface` or `sealed class` and write exhaustive `when` branches without `else` | External callers add invalid subtypes, and `else` silently absorbs new variants (detekt `ElseCaseInsteadOfExhaustiveWhen`) <https://kotlinlang.org/docs/api-guidelines-predictability.html> <https://detekt.dev/docs/1.23.8/rules/potential-bugs> |
| Accessing `open` properties or methods from a base constructor, property initializer, or `init` block | Keep base initialization free of `open` members, or prefer composition and interfaces over `open` inheritance | Base initialization runs before derived property initializers, reading default zeros or `null` and causing `NullPointerException` <https://kotlinlang.org/docs/inheritance.html> |
| Storing mutable collections inside a `data class` and duplicating via `copy()` | Store read-only snapshots or `kotlinx-collections-immutable` types, or copy mutable fields explicitly | Generated `copy()` is shallow, so mutating a list in the copy silently mutates the original <https://kotlinlang.org/docs/data-classes.html> |
| Exposing `MutableList`, `MutableMap`, or `Array` in public signatures, or exposing `Array.asList()` | Accept and return read-only `List`, `Set`, and `Map`; defensively copy arrays with `.toList()` or `copyOf()` before sharing | Callers mutate internal state or observe aliasing changes through `asList()` <https://kotlinlang.org/docs/api-guidelines-predictability.html> <https://kotlinlang.org/docs/arrays.html> |
| Comparing arrays with `==` or `!=` | Compare arrays with `.contentEquals()` or `.contentDeepEquals()` | `==` on `Array` checks reference identity, returning `false` for distinct arrays with identical elements <https://kotlinlang.org/docs/arrays.html> |
| Using `as String?` when a safe cast was meant, or `===` on `String` | Use `as? String` for safe casts and `==` for structural equality | `as String?` throws `ClassCastException` on non-matching non-null types; `===` compares identity (`CastToNullableType` and `AvoidReferentialEquality` are detekt `1.23.8` rules) <https://detekt.dev/docs/1.23.8/rules/potential-bugs> |
| Mixing parameter order or synonyms (`startIndex` vs `beginIndex`) across related functions | Keep parameter order general to specific and reuse one domain name and paired naming (`first`/`firstOrNull`, `run`/`runCatching`) | Callers swap same-typed arguments such as `offset` and `length` without a compile error <https://kotlinlang.org/docs/api-guidelines-consistency.html> |
| Validating arguments and invariants with scattered `if`/`throw` blocks | Validate arguments with `require(...)` (`IllegalArgumentException`) and object state with `check(...)` (`IllegalStateException`) | Invalid inputs propagate into internal state and fail far from the boundary <https://kotlinlang.org/docs/api-guidelines-predictability.html> |
| Closing streams or handles manually on each return path | Wrap every `AutoCloseable` in `.use { ... }` | Exceptions or early returns skip `close()`, leaking descriptors; `.use` closes and records close errors as suppressed <https://kotlinlang.org/api/core/kotlin-stdlib/kotlin/use.html> |
| Naming top-level files identically in `commonMain` and `jvmMain` (two `Platform.kt` files in one package) | Suffix platform files with the source set (`Platform.jvm.kt`, `Platform.android.kt`, `Platform.ios.kt`) | Both files compile to the same JVM facade class (`PlatformKt`), failing the build with `Duplicate JVM classes` <https://kotlinlang.org/docs/coding-conventions.html> |

```kotlin
sealed interface JsonValue {
    data class Text(val value: String) : JsonValue
    data object Null : JsonValue
}
class Cart {
    private val _items = mutableListOf<String>()
    val items: List<String> get() = _items.toList()
    fun checkout(): Int = _items.also { check(it.isNotEmpty()) }.size
}
```

## Sources

- https://kotlinlang.org/docs/api-guidelines-simplicity.html (explicit API mode, explicit return types)
- https://kotlinlang.org/docs/gradle-binary-compatibility-validation.html (`abiValidation()`, `checkKotlinAbi`, `updateKotlinAbi`)
- https://kotlinlang.org/docs/api-guidelines-backward-compatibility.html (`data class` ABI breaks, return type changes, annotation target changes, `@PublishedApi`, `@Deprecated` vs `@RequiresOptIn`, language and API versions)
- https://kotlinlang.org/docs/api-guidelines-predictability.html (`sealed` hierarchies, read-only collections, `require`, `check`)
- https://kotlinlang.org/docs/api-guidelines-consistency.html (parameter ordering, naming conventions, error pairs)
- https://kotlinlang.org/docs/coding-conventions.html (multiplatform file naming and `Duplicate JVM classes`)
- https://kotlinlang.org/docs/inheritance.html (derived class initialization order and `open` members in `init`)
- https://kotlinlang.org/docs/data-classes.html (shallow `copy()` with mutable references)
- https://kotlinlang.org/docs/arrays.html (`contentEquals()`, `asList()` aliasing, read-only collections)
- https://kotlinlang.org/api/core/kotlin-stdlib/kotlin/use.html (`AutoCloseable.use` and suppressed exceptions)
- https://detekt.dev/docs/1.23.8/rules/potential-bugs (`ElseCaseInsteadOfExhaustiveWhen`, `CastToNullableType`, `AvoidReferentialEquality`)
