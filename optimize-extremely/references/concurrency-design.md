# Concurrency design

Load when the `concur` lens is active, when a candidate introduces or changes threads, shards, locks, queues, lock-free structures, or shared state, or when false sharing or structured concurrency is suspected. This reference supplies shared principles for `optimize-extremely`, `optimize`, and `fastopt`; the invoking skill's benchmark protocol, behavior contract, and win rule still decide whether a change lands.

Concurrency is admitted only when the hot path is the bottleneck and the new structure preserves output, ordering, error semantics, and cancellation. Keep the workload, input, and benchmark command identical between baseline and candidate. Every concurrent change needs the language's race detector where one exists (Go `-race`, ThreadSanitizer) plus stress or deterministic tests for the changed sharing; a type system or ownership model alone is not evidence. Record every check and its result. Language-specific primitives live in the `practice-rust`, `practice-cpp`, `practice-c`, and `practice-zig` references (`concurrency.md`); this file covers the structure that is shared.

## Sharding

Shard when one lock or one shared counter is on the measured hot path and the work partitions naturally by a key, hash, range, or worker.

- Give each shard ownership of its own state and its own lock, counter, or queue. A worker touching one shard takes only that shard's lock, so contention scales with the number of active shards instead of the total thread count.
- Pick the shard count from the measured contention and the core count, not from a constant guess. More shards than active workers adds indirection and cache footprint; too few recreates the contention. Measure the hot shard distribution, because a skewed key sends most traffic to one lock.
- Cross-shard operations need an order or a combine step. Sum per-shard results at the end, or define one global lock order when an operation must touch several shards; never take two shard locks in opposite orders on different paths. A shared atomic counter updated on every item can be sharded into per-shard totals and reduced once at the end.
- Sharding changes aggregation and sometimes iteration order. Preserve observable ordering or state the reordering contract; deterministic output means a stable merge, not whatever order the workers finish in.
- Shard-local state can still share a cache line with the next shard. Pad or isolate per-shard records as described under false sharing, and keep read-mostly data immutable or behind a read-write lock only if the read path is measured to need it.

## Bounded queues versus lock-free designs

Prefer the simplest queue whose behavior matches the backpressure and ordering the path needs; reach for a lock-free algorithm only after measuring contention on a simpler design.

- A bounded queue caps memory and applies backpressure: a producer blocks, returns `Full`, or drops under an explicit drop policy when the consumer falls behind. Size the bound from the measured burst and latency target, and decide what happens when it fills (block, reject, or overwrite) before coding.
- An unbounded queue never applies backpressure and buffers until memory runs out. It is acceptable only when the producer is proven bounded relative to the consumer, or when the workload is a finite batch. For long-running producer-consumer paths, a bounded channel with a clear backpressure policy is the default.
- A mutex-protected queue with a condition variable or an async channel is usually fast enough when the critical section is short and contention is moderate. Measure lock wait or contention first; a lock-free queue still performs atomic read-modify-write traffic on the shared head or tail.
- Lock-free designs carry a proof burden: ABA prevention (tagged pointers, hazard pointers, epochs), memory reclamation safe for concurrent readers, progress guarantees, and a memory-ordering argument for every atomic. Do not add a lock-free structure because it sounds faster; add it when measurement shows the lock is the bottleneck and the design's invariants can be stated and tested.
- Never hold a lock across blocking I/O, a long computation, or an `.await` that may resume on another thread when the language forbids it. Shorten the critical section to the state update, then release before the slow step.
- On shutdown, stop producers, close the channel, and drain or cancel consumers deterministically. A queue that drops items on close without an observable status hides data loss.

## False sharing

False sharing happens when two threads write different variables that sit on the same cache line; the cache coherency protocol bounces the line between cores even though the variables are logically independent.

- Separate per-thread counters, flags, or work queues onto their own cache lines (64 bytes on common x86-64 targets; check the target architecture rather than assuming). In Rust use `#[repr(align(64))]` on a wrapper or `CachePadded`-style padding; in C and C++ use `alignas(64)` or a padded struct; in Zig use an aligned wrapper type.
- Watch for adjacent fields in an array or struct written by different threads (`counters[thread_id]` where each element is 4 or 8 bytes). Pad the element, allocate one cache line per slot, or store per-thread accumulators in thread-local storage and reduce at the end.
- Read-only fields shared across threads are not false sharing once initialized and immutable; keep them out of the same lines as hot written fields only when a profile shows coherency traffic. Over-padding increases struct size, copies, and memory traffic, so pay for padding only with measured cache or coherency evidence.
- Confirm suspected false sharing with hardware counters or a coherency profiler before and after the layout change; wall time alone can be noisy. The same benchmark protocol and workload apply.

## Structured concurrency

Structure a concurrent computation so every task has an owner, a scope, and a defined exit; detached work that outlives its scope is a defect unless a shutdown protocol covers it.

- Launch tasks inside a scope or task group that joins or cancels every child before the scope returns. Parent scopes own children, fail fast or collect errors according to the stated contract, and propagate cancellation to children.
- Bound concurrency at the scope with a worker pool, semaphore, or bounded queue. Spawning one task per item creates unbounded memory and scheduler overhead; spawn per worker or per batch and let workers pull work.
- Propagate errors and cancellation explicitly: when one branch fails, stop launching new work, cancel or drain the remaining tasks, and return the first error under the stated rule. Do not swallow a child failure or let a cancelled task report success.
- Keep results deterministic when the contract requires it: collect into indexed slots or sort by key, rather than returning completion order. For throughput-only paths that accept any order, state that contract and test a stable expected result.
- Move blocking calls off an async executor's worker threads into a blocking pool (language-specific APIs in the same practice references), and keep structured ownership of those tasks too.
- On cancellation or timeout, release locks, PTYs, file handles, and worker processes in scope cleanup. Verify shutdown with a test that cancels mid-flight and asserts prompt completion and no leaked children.

## Atomic ordering proofs

Any lock-free or atomic-sharing decision needs a memory-ordering argument: name the happens-before edge each atomic operation creates or consumes and write that edge next to the operation. This reference does not restate the ordering rules. Route atomic ordering proofs to the `memory-model` skill, which maps C++ and Rust orderings one to one and requires an ordering justified by its edge. Do not rely on x86's strong ordering to make a relaxed operation correct on another architecture, and do not claim a race-free design from a stress test alone.

## Measure and gate the change

- Compare before and after wall time, CPU use, lock wait or contention, and peak memory under the invoking skill's protocol on the same machine and inputs. Revert a concurrency change inside measurement noise, unless the invoking skill's win rule keeps it.
- Run the race detector, the stress or deterministic concurrency tests for the changed invariant, and the repository-native test suite. Record each result; a failing race or nondeterministic output discards the candidate.
- Concurrency always carries readability cost; score it honestly and state the structural invariant in the change summary. A single parallel loop swap is the only case that may cost less.
- Revert on data races, lock-order cycles, deadlocks, lost wakeups, unbounded queuing, non-deterministic output, or a race detector that cannot be run for the changed sharing (record `not run`, do not call the candidate verified).

## Sources

All sources below were opened and checked on 2026-12-18.

- Rust `std::sync` and `std::thread`: <https://doc.rust-lang.org/std/sync/>
- Tokio shared state and channels: <https://tokio.rs/tokio/tutorial/shared-state>
- C++ `<thread>` and `<atomic>`: <https://en.cppreference.com/w/cpp/thread>
- C `<threads.h>` and `<stdatomic.h>`: <https://en.cppreference.com/w/c/thread>
- Zig `std.Io`: <https://codeberg.org/ziglang/zig/raw/tag/0.17.1/lib/std/Io.zig>
- ThreadSanitizer: <https://clang.llvm.org/docs/ThreadSanitizer.html>
