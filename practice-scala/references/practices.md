# Scala practices

Grounded on 2026-12-12.

## API design and domain modeling

| Bad practice | Best practice | Failure caused |
|---|---|---|
| Wrapping a primitive in a `case class` or `class` for type safety | Use `opaque type` with extension methods inside a companion object <https://docs.scala-lang.org/scala3/book/types-opaque-types.html> | Every arithmetic or domain operation allocates a wrapper object on the heap |
| Comparing unrelated types with `==` (universal equality) | Enable `import scala.language.strictEquality` and derive `CanEqual` for domain types <https://docs.scala-lang.org/scala3/reference/contextual/multiversal-equality.html> | `userId == orderId` or `Some(1) == 1` compiles and silently returns `false` |
| Exposing a mutable `scala.collection.mutable.Seq` or `scala.collection.Seq` in a public API | Return `scala.collection.immutable.Seq`, `List`, or `Vector` explicitly | Callers can pass or mutate a shared backing array without the type showing mutability <https://docs.scala-lang.org/overviews/collections-2.13/overview.html> |
| Returning `null` or throwing exceptions for expected failures in domain code | Return `Option[A]` or `Either[DomainError, A]` for expected failures <https://docs.scala-lang.org/scala3/book/fp-functional-error-handling.html> | Callers miss failure paths at compile time and hit `NullPointerException` or unhandled exceptions at runtime |
| Using `Enumeration` for closed sets of values | Use Scala 3 `enum` with parameters or ADT cases <https://docs.scala-lang.org/scala3/reference/enums/enums.html> | The compiler cannot check `Enumeration` matches for exhaustiveness, so a new member compiles silently at every match site |
| A hand-rolled `try { ... } finally close()` around an `AutoCloseable`, or catching `Exception` | Use `scala.util.Using.resource` for `AutoCloseable` values <https://www.scala-lang.org/api/3.x/scala/util/Using$.html> | A `close()` failure in `finally` replaces the primary exception; `Using` orders failures by severity and suppresses the lesser one instead |

## Initialization, mutability, and equality

| Bad practice | Best practice | Failure caused |
|---|---|---|
| Accessing an overridden `val` from a superclass or trait constructor | Pass values as trait parameters or enable `-Wsafe-init` in `scalacOptions` <https://docs.scala-lang.org/scala3/guides/migration/compiler-options.html> | The superclass reads the uninitialized default (`null`, `0`, or `false`), causing `NullPointerException` at startup |
| Defining `case class` with mutable `var` fields or `Array` fields | Keep `case class` fields immutable and use `Vector` instead of `Array` | Arrays are mutable Java arrays, so a shared backing array breaks the value semantics that `case class` equality and `Set` and `Map` lookups rely on <https://docs.scala-lang.org/overviews/collections-2.13/arrays.html> |
| Returning a `Future` from a `val` in a shared object or trait | Use `def` for operations that should run per call, or an effect type (`IO`) | A `val` `Future` starts eagerly once on class initialization and memoizes its first result or failure forever <https://typelevel.org/cats-effect/docs/concepts> |
| Using `return` inside a closure or `foreach` | Express control flow with `find`, `collectFirst`, `foldLeft`, or `scala.util.boundary` | Non-local `return` is implemented by throwing and catching `scala.runtime.NonLocalReturnException`, and is deprecated since Scala 3.2.0 <https://docs.scala-lang.org/scala3/reference/dropped-features/nonlocal-returns.html> |

## Compiler flags and project hygiene

| Bad practice | Best practice | Failure caused |
|---|---|---|
| Compiling without warning flags and ignoring unused values | Enable `-Wvalue-discard`, `-Wnonunit-statement`, `-Wunused:all`, and `-Wsafe-init` in `scalacOptions` <https://docs.scala-lang.org/scala3/guides/migration/compiler-options.html> | Discarded `Future`, `Either`, or `IO` values compile silently and never execute or report errors |
| Leaving `-Werror` off in CI while keeping it only in local builds | Enable `-Werror` in CI or use `-Wconf` to promote specific warning families to errors <https://docs.scala-lang.org/scala3/guides/migration/compiler-options.html> | Deprecation, non-exhaustive match, and unused-value warnings accumulate until a compiler upgrade breaks the build |
| Using `import pkg._` wildcard imports for `given` instances | Use `import pkg.given` to bring `given` instances into scope explicitly | In Scala 3, wildcard `import pkg.*` does not import `given` instances, causing confusing missing-implicit errors <https://docs.scala-lang.org/scala3/reference/contextual/given-imports.html> |

## Example: opaque type with zero boxing

```scala
object Ids:
  opaque type UserId = Long
  object UserId:
    def apply(raw: Long): UserId = raw
  extension (id: UserId)
    def value: Long = id
```

## Sources

- https://docs.scala-lang.org/scala3/book/types-opaque-types.html (opaque types avoid wrapper allocation and boxing)
- https://docs.scala-lang.org/scala3/reference/contextual/multiversal-equality.html (`strictEquality` and `CanEqual`)
- https://docs.scala-lang.org/overviews/collections-2.13/overview.html (immutable collections guarantee no mutation; a root `Seq` can hide a mutable runtime type)
- https://docs.scala-lang.org/scala3/book/fp-functional-error-handling.html (`Option`, `Try`, and `Either` as return values instead of `null` or exceptions)
- https://docs.scala-lang.org/scala3/reference/enums/enums.html (Scala 3 parameterized enums)
- https://www.scala-lang.org/api/3.x/scala/util/Using$.html (`Using.resource` and severity-ordered suppression)
- https://docs.scala-lang.org/overviews/collections-2.13/arrays.html (Scala arrays correspond to Java arrays)
- https://docs.scala-lang.org/scala3/reference/contextual/given-imports.html (wildcard imports exclude givens; `import A.given`)
- https://docs.scala-lang.org/scala3/guides/migration/compiler-options.html (`-Wsafe-init`, `-Wvalue-discard`, `-Wnonunit-statement`, `-Wunused`, `-Werror`, `-Wconf`)
- https://docs.scala-lang.org/scala3/reference/dropped-features/nonlocal-returns.html (non-local `return` deprecation)
- https://typelevel.org/cats-effect/docs/concepts (eager `Future` vs lazy `IO` effects)
