# Kotlin performance

Grounded on 2026-12-12.

Load this file when optimizing a measured hot path.

## Profiling and benchmarking

- Sample CPU, allocations, and contended locks on HotSpot JVM without safepoint bias using `async-profiler` (`4.6`):

```sh
asprof -d 30 -f flamegraph.html <PID>
```

  Source: <https://github.com/async-profiler/async-profiler/blob/master/README.md>.

- Capture low-overhead JVM execution and allocation data in production with Java Flight Recorder via `jcmd` and inspect with `jfr`:

```sh
jcmd <PID> JFR.start name=hot duration=30s settings=profile filename=hot.jfr
jfr print --events jdk.ExecutionSample hot.jfr
```

  Source: <https://docs.oracle.com/en/java/javase/21/docs/specs/man/jcmd.html>, <https://docs.oracle.com/en/java/javase/21/jfapi/creating-and-recording-your-first-event.html>.

- Run microbenchmarks with `kotlinx-benchmark` (backed by JMH on JVM). Apply `kotlin("plugin.allopen")` for `org.openjdk.jmh.annotations.State` because Kotlin classes are `final` by default:

```sh
./gradlew jvmBenchmark
./gradlew jvmBenchmarkJar
```

  Source: <https://github.com/Kotlin/kotlinx-benchmark/blob/master/README.md>, <https://github.com/Kotlin/kotlinx-benchmark/blob/master/docs/tasks-overview.md>.

## Changes that reliably matter

| Bottleneck | Fix | How to measure |
|---|---|---|
| Primitive boxing in `Array<Int>` or `List<Int>` on numeric loops | Switch hot buffers to primitive arrays (`IntArray`, `LongArray`, `DoubleArray`, `ByteArray`) (detekt `ArrayPrimitive`) <https://kotlinlang.org/docs/arrays.html> <https://detekt.dev/docs/1.23.8/rules/performance> | Compare allocation rate in `asprof -e alloc` and throughput in `jvmBenchmark` |
| Accidental boxing of `@JvmInline value class` | Keep hot-path parameters non-nullable and monomorphic; passing a value class as `Foo?`, generic `T`, or an interface `I` forces wrapper boxing <https://kotlinlang.org/docs/inline-classes.html> | Inspect allocation flamegraph or `javap -c` for wrapper `box-impl` calls |
| Closure object allocation and virtual calls in tight higher-order loops | Mark small higher-order helpers `inline fun` so lambdas compile directly into the call site (do not inline large functions or functions with no lambda/reified parameters) <https://kotlinlang.org/docs/inline-functions.html> | Measure allocations and ns/op in `jvmBenchmark` before and after `inline` |
| Intermediate collection allocations in multi-step `Iterable` pipelines | Convert large collections with `.asSequence()` when chaining several steps or short-circuiting (`take`, `first`); keep eager `Iterable` for small collections where sequence object overhead dominates (detekt `CouldBeSequence` (default threshold `3`)) <https://kotlinlang.org/docs/sequences.html> <https://detekt.dev/docs/1.23.8/rules/performance> | Benchmark both forms on representative collection sizes with `jvmBenchmark` |
| Full array copies on every `vararg` spread (`*arr`) | Avoid spreading a pre-existing array inside hot loops (only inline constructors like `*arrayOf(...)` skip the copy; detekt `SpreadOperator`) <https://detekt.dev/docs/1.23.8/rules/performance> | Check `asprof -e alloc` for `Arrays.copyOf` frames |
| Rebuilding `Json { ... }` instances per call, or scanning alternative names unnecessarily | Store configured `Json` instances in a top-level `val` to reuse cached class metadata, and set `useAlternativeNames = false` when `@JsonNames` is unused alongside `ignoreUnknownKeys` <https://kotlinlang.org/docs/serialization-json-configuration.html> | Benchmark decode throughput on real payloads in `jvmBenchmark` |
| Fine-grained `withContext(dispatcher)` inside tight loops | Confine the enclosing batch with one outer `withContext` instead of switching dispatchers per element <https://kotlinlang.org/docs/shared-mutable-state-and-concurrency.html> <https://kotlinlang.org/docs/coroutine-context-and-dispatchers.html> | Compare wall time and `asprof` thread-dispatch samples |
| Calling `.forEach { ... }` on integer ranges such as `(1..n).forEach` in tight loops | Write a plain `for (i in 1..n)` loop so the compiler emits an index loop instead of iterator overhead (detekt `ForEachOnRange`) <https://detekt.dev/docs/1.23.8/rules/performance> | Compare throughput and allocations in `jvmBenchmark` before and after replacing `.forEach` |

```kotlin
// Avoid boxing and intermediate lists on a large hot numeric pipeline
fun sumPositiveEvens(values: IntArray): Long {
    var total = 0L
    for (v in values) {
        if (v > 0 && (v and 1) == 0) total += v
    }
    return total
}
```

## Sources

- https://github.com/async-profiler/async-profiler/blob/master/README.md (`asprof`, release 4.6, CPU/alloc/lock profiling without safepoint bias)
- https://docs.oracle.com/en/java/javase/21/docs/specs/man/jcmd.html (`jcmd JFR.start`, `profile` settings)
- https://docs.oracle.com/en/java/javase/21/jfapi/creating-and-recording-your-first-event.html (`-XX:StartFlightRecording`, `jfr print`)
- https://github.com/Kotlin/kotlinx-benchmark/blob/master/README.md (`kotlinx-benchmark`, `allopen` on `org.openjdk.jmh.annotations.State`)
- https://github.com/Kotlin/kotlinx-benchmark/blob/master/docs/tasks-overview.md (`jvmBenchmark`, `jvmBenchmarkJar`)
- https://kotlinlang.org/docs/arrays.html (primitive arrays avoid boxing)
- https://kotlinlang.org/docs/inline-classes.html (when `@JvmInline value class` boxes: nullable, generic, interface)
- https://kotlinlang.org/docs/inline-functions.html (`inline fun` eliminates closure allocations and virtual calls)
- https://kotlinlang.org/docs/sequences.html (lazy `Sequence` vs eager `Iterable` tradeoff)
- https://kotlinlang.org/docs/serialization-json-configuration.html (reusing `Json` instances, `useAlternativeNames = false`)
- https://kotlinlang.org/docs/shared-mutable-state-and-concurrency.html (fine-grained vs coarse-grained `withContext` confinement)
- https://kotlinlang.org/docs/coroutine-context-and-dispatchers.html (`withContext` extra dispatches)
- https://detekt.dev/docs/1.23.8/rules/performance (`ArrayPrimitive`, `CouldBeSequence`, `ForEachOnRange`, `SpreadOperator`)
