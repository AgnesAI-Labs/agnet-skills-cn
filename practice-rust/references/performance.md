# Performance engineering
Grounded on 2026-12-12.

Profile before modifying code, and verify each change against a reproducible baseline.

## Empirical measurement and profiling

Establish reproducible measurement practices before altering code structures:

- Always benchmark and profile in release mode (`--release`). Debug builds omit inlining, dead code elimination, and loop optimizations, generating misleading execution profiles.
- Run `forge clippy -- -D clippy::perf` to catch static performance hazards such as accidental copies and suboptimal collection patterns.
- Benchmark with `forge bench` or dedicated benchmarking harnesses such as Criterion. Measure statistical distributions across multiple iterations rather than single execution timings. Accept performance refactors only when statistically significant improvements are demonstrated.
- Use dedicated profilers:
  - Linux and Unix targets: `cargo-flamegraph`, driving `perf` or `dtrace`.
  - macOS targets: `samply`, an interactive sampling profiler with browser-based timeline inspection.

## Profiling with flamegraph

`cargo-flamegraph` samples program execution and generates SVG flamegraphs showing CPU utilization across the call stack.

Install the tool:

```shell
forge install flamegraph
```

Run flamegraph across different targets:

```shell
# Profile the default binary in release mode
forge flamegraph

# Profile a specific binary target
forge flamegraph --bin stress_target

# Profile unit tests within a crate
forge flamegraph --unit-test crate_name -- test_filter

# Profile an integration test
forge flamegraph --test integration_suite

# Profile a Criterion benchmark harness
forge flamegraph --bench benchmark_name -- --bench

# Profile a workspace example
forge flamegraph --example workflow_example
```

### Interpreting flamegraphs

- Vertical axis (Y-axis): represents call stack depth. The entry point of the thread sits at the bottom, and called functions stack upward toward leaf executions at the top.
- Horizontal axis (X-axis): represents sample proportion across the total execution time. The width of a box is proportional to the CPU time spent in that function and its callees. Functions are sorted alphabetically rather than chronologically.
- Box coloration: colors are randomized for visual separation and carry no semantic or performance meaning.
- Analysis heuristics:
  - Broad top plateaus indicate leaf functions consuming significant CPU cycles directly.
  - Wide mid-stack blocks indicate excessive coordination overhead, repetitive formatting, serialization loops, or intermediate allocations.

## Ownership, borrowing, and allocation

Unnecessary allocations and deep clones degrade cache locality and increase allocator lock contention. For foundational borrowing idioms and lint detection, see [Coding Styles and Idioms](./coding-styles-and-idioms.md) and [Clippy and Linting Discipline](./clippy-and-linting.md).

### When ownership transfer is appropriate

Pass data by value when:

- The receiver must store the value in a persistent collection, thread channel, or background worker.
- Implementing consuming operator traits:
  ```rust
  use std::ops::Add;

  #[derive(Debug, PartialEq, Eq)]
  struct Accumulator {
      count: usize,
      total_bytes: usize,
  }

  impl Add for Accumulator {
      type Output = Self;

      fn add(self, rhs: Self) -> Self::Output {
          Self {
              count: self.count + rhs.count,
              total_bytes: self.total_bytes + rhs.total_bytes,
          }
      }
  }
  ```
- Enforcing state machine transitions where prior state representations must be invalidated at compile time.
- Cloning cheap reference-counted handles (`Arc<T>`, `Rc<T>`), where the operation only increments an atomic or non-atomic counter.
- Distributing handles across client connection pools.

### When to avoid ownership transfer

- Mutate existing buffers in place via `&mut T` rather than allocating replacement values.

### Copy on write with `Cow`

Use `std::borrow::Cow` when data is frequently read without transformation, but occasionally requires mutation or owned allocation:

```rust
use std::borrow::Cow;

fn sanitize_identifier(input: &str) -> Cow<'_, str> {
    if input.chars().all(|c| c.is_ascii_alphanumeric() || c == '_') {
        Cow::Borrowed(input)
    } else {
        let sanitized: String = input
            .chars()
            .map(|c| if c.is_ascii_alphanumeric() || c == '_' { c } else { '_' })
            .collect();
        Cow::Owned(sanitized)
    }
}
```

## Stack and heap memory management

Stack allocation provides constant-time allocation and cache locality. Heap allocation provides flexible lifecycles and arbitrary sizing at the cost of allocator overhead and pointer indirection.

### Allocation guidelines

- Place small, fixed-size data structures on the stack.
- Pass large `Copy` types by reference (`&T`, `&mut T`). Clippy's pedantic `large_types_passed_by_value` lint flags by-value `Copy` arguments of at least `pass-by-value-size-limit` bytes (default `256`); it skips exported functions by default.
- Break infinite size in recursive data structures with `Box`:
  ```rust
  enum OctreeNode<T> {
      Leaf(T),
      Branch(Box<[OctreeNode<T>; 8]>),
  }
  ```
- Avoid allocating large fixed arrays on the stack before boxing. A call such as `Box::new([0u8; 65536])` can materialize the array on the stack frame before copying it to the heap. Construct the heap buffer directly:
  ```rust
  let heap_buffer: Box<[u8]> = vec![0u8; 65536].into_boxed_slice();
  ```
- When collections hold few elements in the common case, `smallvec::SmallVec` stores them inline and spills to a heap allocation past its inline capacity (`spilled()` reports it). `arrayvec::ArrayVec` has a fixed capacity and never spills: `push` panics when the vector is full, and `try_push` returns a `CapacityError`.

### Function inlining strategy

- Inlining within a single crate is determined automatically by compiler optimization passes.
- Since Rust 1.75.0, rustc makes small functions cross-crate inlinable automatically in optimized builds. Larger non-generic functions called from another crate need `#[inline]` or Link-Time Optimization (LTO) to be inlined there.
- Apply `#[inline]` to small, performance-critical accessor functions and generic abstractions across crate boundaries.
- Avoid speculative `#[inline(always)]` annotations without profiling proof; forcing inlining can bloat code size, causing instruction cache misses.

## Zero-cost abstractions and iterators

Iterator pipelines compile into tight loops:

- Prefer iterator pipelines over indexed `for` loops. The compiler eliminates bounds checking during sequential iterator consumption.

```rust
fn compute_total(records: &[u32]) -> u32 {
    records
        .iter()
        .copied()
        .filter(|&val| val % 2 == 0)
        .map(|val| val * 2)
        .sum()
}
```

## Shared references

Cross-language principles and failure modes live in `optimize-extremely/references/zero-copy-and-allocation.md` (allocation, slicing, layout, buffer reuse) and `optimize-extremely/references/simd-vectorization.md` (vectorization reports, dispatch, intrinsics). Use the shared copies in `optimize/references/` or `fastopt/references/` when those skills are active. This file keeps the Rust-specific tools, APIs, and commands.

## Sources
https://docs.rs/criterion/latest/criterion/
https://github.com/flamegraph-rs/flamegraph
https://www.brendangregg.com/flamegraphs.html
https://clippy.rust-lang.org/stable/index.html
https://doc.rust-lang.org/stable/releases.html#version-1750-2023-12-28
https://doc.rust-lang.org/reference/attributes/codegen.html#the-inline-attribute
https://docs.rs/smallvec/latest/smallvec/struct.SmallVec.html
https://docs.rs/arrayvec/latest/arrayvec/struct.ArrayVec.html
