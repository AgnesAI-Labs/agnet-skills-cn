# Deterministic simulation testing

Bugs in concurrent and distributed code hide in rare interleavings that a normal test run never reaches and cannot repeat. Deterministic simulation removes both problems. The real system code runs inside a simulator that owns every source of nondeterminism (the clock, the network, storage, the scheduler, randomness) and draws all of it from one seed. The same seed replays the same run, step for step, so a failure found once is a failure you can replay as often as you need.

You write the simulator, its fault model, the invariant checks, and the failing seeds kept as regression inputs. Product code changes only where the user approves a seam, described below; a fault planted to prove a check lives in a scratch copy and never reaches the working tree. Everything is local and reversible.

## What you need before starting

| Input | Requirement |
|---|---|
| The system under test | Code whose correctness depends on ordering, timing, or failure: a replication protocol, a queue, a cache with invalidation, a state machine with retries. |
| Invariants | What must always hold (safety), and what must eventually happen once faults stop (liveness), from the design or the user. With none stated, derive candidates, show them, and get them confirmed before the simulator exists. |
| Seams | Interfaces through which the code reaches time, network, storage, randomness, and task scheduling. |

## The budget

A budget the user states replaces the matching default. Write the budget down before the first run, count every unit as it is spent, and never raise a line yourself.

| Line | Default | One unit is |
|---|---|---|
| Invariants | 5 | One safety or liveness property checked in the simulator |
| Seeds | 200 | One simulated execution from one seed, replays included |
| Steps | 10000 per seed | One simulated event, the bound that ends a run that never settles |
| Failures triaged | 3 | One failing seed minimized and explained |
| Shrink attempts | 10 per failure | One smaller configuration tried on a failing seed |

When a line is spent with work outstanding, stop and report `budget-spent`: the seeds run, the failures explained, and the failing seeds not yet triaged, listed by seed.

## Find the seams

List every place the code touches the outside world or its own concurrency: reading the clock, sleeping, sending and receiving, reading and writing storage, drawing random numbers, spawning tasks or threads. Each one must go through an interface the simulator can replace. Where a seam is missing, the code calls the real thing directly, and no simulator can make that call deterministic.

A missing seam is a product change. Report the list, propose the smallest interface for each, and add one only after the user approves it. Until then, simulate the part of the system whose seams exist, and report every invariant that depends on a missing seam as `blocked-on-seams`, never as held. This step is done when every nondeterminism source is listed as seamed, missing and approved, or missing and out of scope.

## Build the simulator

1. One seeded generator supplies every random choice. Nothing else in the run may consult the real clock, real randomness, or real threads.
2. Run every simulated node in one thread under a scheduler that picks the next event from the seed.
3. Simulated time advances only when the scheduler advances it, so an hour of timeouts costs microseconds.
4. Check determinism before anything else: run one seed twice and compare a hash of the full event trace. Different hashes mean a nondeterminism source leaked in; find it before running another seed, because no later result can be trusted.

## Inject faults from the seed

The fault model draws from the same seed, so every fault replays with the run.

| Layer | Faults |
|---|---|
| Network | Drop, delay, duplicate, and reorder messages; cut the network into parts and heal it |
| Process | Crash a node at any step and restart it with only its durable state |
| Storage | Fail a write, tear a write partway, return corrupt or stale data on a read |
| Time | Run node clocks at different rates, jump a clock |

Keep fault rates high enough to hit the rare paths and inside what the design claims to survive. A fault the design does not claim to survive, such as losing every replica, proves nothing when it breaks an invariant.

## Check the invariants

Check safety invariants after every event, so the run stops at the first step where one breaks. Check liveness by ending each run with a quiet period: at four fifths of the step bound, stop injecting faults, heal the network, schedule every node fairly, and let time advance. For each piece of outstanding work, take the deadline the design promises, in the design's own units, and check at that deadline. A missed deadline under the promised recovery conditions is a violation. Work with no promised deadline, or a step bound that arrives before the deadline, leaves the seed `inconclusive`.

Each check uses an oracle that does not repeat the system's own logic: a simple model of the expected state, a history checked against the consistency rule the design promises, or a conservation law such as "no acknowledged write is ever lost". See each invariant fail once: feed its check a history that violates it, or break the system on purpose in a scratch copy, for example by acknowledging a write before it is durable.

## Triage a failing seed

A failing seed reproduces the failure only together with the system revision, the simulator revision, the configuration, and the bounds, so record all of them. Replay that combination, confirm the same invariant breaks, then shrink it inside the shrink budget: fewer nodes, fewer operations, fewer faults, while it still fails. Keep the smallest configuration that still fails. Read the minimized trace and name the interleaving in one sentence. Keep the seed and its configuration as a regression input; the oracle stays the invariant, never a saved trace.

## What you hand back

The budget, allowed against spent. The seam list with its three classes. The invariants, each with its oracle and its fail-once evidence. The determinism check result. Seeds run, seeds failed, seeds left `inconclusive` with the reason, and for each triaged failure: the seed, the minimized scenario, the interleaving, and the invariant it broke. The untriaged failing seeds, and one overall result: `no-violation-found`, `violations-found`, `inconclusive`, `budget-spent`, or `blocked-on-seams`. No violation in the seeds run is never a proof of correctness.
