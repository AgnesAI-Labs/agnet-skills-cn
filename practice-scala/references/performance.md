# Scala performance

Grounded on 2026-12-12.

## Profiling and benchmarking

- Microbenchmarks: add `addSbtPlugin("com.github.sbt" % "sbt-jmh" % <pin>)` in `project/plugins.sbt`, with the pin from `references/versions-and-sources.md`. Enable `JmhPlugin` in a separate benchmark module, and run `sbt "Jmh/run -i 10 -wi 10 -f 1 -t 1 .*MyBench.*"` <https://github.com/sbt/sbt-jmh>.
- CPU and allocation profiles: pass `-prof async` or `-prof gc` to `Jmh/run`, JMH's built-in profilers; `-prof <profiler-name>:help` lists each profiler's options <https://github.com/openjdk/jmh/blob/master/jmh-samples/src/main/java/org/openjdk/jmh/samples/JMHSample_35_Profilers.java>. The `async` profiler is in `jmh-core` <https://github.com/openjdk/jmh/blob/master/jmh-core/src/main/java/org/openjdk/jmh/profile/AsyncProfiler.java>.
- Live service profiling: attach async-profiler or Java Flight Recorder to identify hot allocations and lock contention before changing code.

## Changes that reliably matter

| Bottleneck | Change | How to measure |
|---|---|---|
| Linear append or indexing on `List` (`:+` and `apply(i)` are O(n)) <https://docs.scala-lang.org/overviews/collections-2.13/performance-characteristics.html> | Prepend with `::` and `.reverse` once, or use `Vector` (effectively constant-time append, prepend, and index) or `ArraySeq` / `ArrayBuffer` | JMH throughput across sizes 100, 10k, and 100k |
| Intermediate collection allocations in chained `map` / `filter` / `flatMap` | Use `.view` or `.iterator` on large collections to fuse traversals into one pass, then materialize once with `.toVector` or `.toList` | Compare allocation per operation before and after |
| Primitive boxing in generic wrappers | Use `Array[Int]` for primitive buffers in tight numeric loops; arrays map to unboxed Java arrays <https://docs.scala-lang.org/overviews/collections-2.13/arrays.html> | Compare allocation per operation before and after |
| Virtual call overhead on small hot helpers | Enable Scala 3 optimizer flags (`-opt`, `-opt-inline:<patterns>`) on Scala 3.9+ (not available on 3.3), or mark small compile-time helpers `inline` <https://docs.scala-lang.org/scala3/guides/migration/compiler-options.html> | JMH throughput before and after |
| `String` concatenation in a loop | Accumulate with `java.lang.StringBuilder` or `scala.collection.mutable.StringBuilder` (amortized constant-time append) <https://docs.scala-lang.org/overviews/collections-2.13/performance-characteristics.html> | JMH throughput and allocation comparison |
| Unnecessary synchronization on single-threaded `lazy val` | Annotate thread-confined `lazy val` with `@scala.annotation.threadUnsafe` only when profiling shows `VarHandle` contention <https://docs.scala-lang.org/scala3/reference/other-new-features/threadUnsafe-annotation.html> | JMH average-time comparison |

## Example: JMH benchmark skeleton

```scala
package bench

import org.openjdk.jmh.annotations.*
import java.util.concurrent.TimeUnit

@BenchmarkMode(Array(Mode.AverageTime))
@OutputTimeUnit(TimeUnit.NANOSECONDS)
@State(Scope.Thread)
class SumBench:
  private val data: Array[Int] = Array.tabulate(10_000)(identity)

  @Benchmark
  def sumArray(): Long =
    var acc = 0L; var i = 0
    while i < data.length do { acc += data(i); i += 1 }
    acc
```

## Sources

- https://github.com/sbt/sbt-jmh (`sbt-jmh` on the `com.github.sbt` organization, `Jmh/run`, `-prof async`; the pin is in the versions file)
- https://github.com/openjdk/jmh/blob/master/jmh-core/src/main/java/org/openjdk/jmh/profile/AsyncProfiler.java (the `async` profiler class in JMH; checked 2026-12-12)
- https://github.com/openjdk/jmh/blob/master/jmh-samples/src/main/java/org/openjdk/jmh/samples/JMHSample_35_Profilers.java (the `-prof <profiler-name>:help` form; checked 2026-12-12)
- https://docs.scala-lang.org/overviews/collections-2.13/performance-characteristics.html (`List`, `Vector`, `ArraySeq`, `ArrayBuffer`, `StringBuilder` complexity)
- https://docs.scala-lang.org/scala3/guides/migration/compiler-options.html (`-opt`, `-opt-inline` on Scala 3.9+, absent on 3.3)
- https://docs.scala-lang.org/overviews/collections-2.13/arrays.html (`Array[Int]` maps to unboxed Java `int[]`)
- https://docs.scala-lang.org/scala3/reference/other-new-features/threadUnsafe-annotation.html (`@threadUnsafe` on a `lazy val` uses a faster non-thread-safe mechanism)
