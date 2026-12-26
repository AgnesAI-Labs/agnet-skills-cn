# Java performance

Grounded on 2026-12-12.

## How to measure

- Record with JFR: `java -XX:StartFlightRecording=filename=app.jfr ...`; inspect with `jfr view ...` or JDK Mission Control. CPU time on Linux uses the experimental `jdk.CPUTimeSample` event; per method detail uses `jdk.MethodTiming` and `jdk.MethodTrace` with filters such as `com.example.Foo::method1`. <https://openjdk.org/jeps/509> <https://openjdk.org/jeps/520>
- Sample in production with async-profiler: `asprof -d 30 -f flamegraph.html <PID>`. <https://github.com/async-profiler/async-profiler>
- Benchmark with JMH from a separate Maven module created by the `jmh-java-benchmark-archetype`; run `java -jar target/benchmarks.jar` and peer review the benchmark. <https://github.com/openjdk/jmh>

| Change | Effect | How to measure it |
|---|---|---|
| compact object headers, the default since 27 | smaller headers cut heap use and GC work in allocation heavy services <https://openjdk.org/jeps/534> | compare heap after GC and GC counts in JFR; use `-XX:-UseCompactObjectHeaders` only to diagnose a regression |
| G1 everywhere, the default since 27 | constrained environments that used Serial now run G1 <https://openjdk.org/jeps/523> | compare throughput and pause times; pin `-XX:+UseSerialGC` only if it wins on your workload |
| single mode ZGC | `-XX:-ZGenerational` is obsolete: the JVM prints an obsolete-option warning and still runs generational ZGC <https://openjdk.org/jeps/490> | remove the flag and compare pause time distributions |
| one step AOT cache with `-XX:AOTCacheOutput=app.aot` | faster startup without a separate record step <https://openjdk.org/jeps/514> | time process start to ready; the run needs about twice the heap, so use the two step form when constrained |
| Jackson `RecyclerPool` choice in 3.x | the default deque pool can add overhead in some common cases, versus the 2.x default thread local pool <https://github.com/FasterXML/jackson/blob/main/jackson3/MIGRATING_TO_JACKSON_3.md> | for highly concurrent workloads, benchmark the default pool against `JsonRecyclerPools.threadLocalPool()` and `JsonRecyclerPools.nonRecyclingPool()` under production like load and keep the winner |

## Sources

- `https://openjdk.org/jeps/509` supports the CPU time sampling claims.
- `https://openjdk.org/jeps/520` supports the method timing and trace claims.
- `https://github.com/async-profiler/async-profiler` supports the sampling command.
- `https://github.com/openjdk/jmh` supports the benchmark module claims.
- `https://openjdk.org/jeps/534` supports the compact headers claims.
- `https://openjdk.org/jeps/523` supports the G1 default claims.
- `https://openjdk.org/jeps/490` supports the ZGC flag claim.
- `https://openjdk.org/jeps/514` supports the AOT cache claims.
- `https://github.com/FasterXML/jackson/blob/main/jackson3/MIGRATING_TO_JACKSON_3.md` supports the recycler pool claims.
