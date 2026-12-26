# Test best practices

Rules for the body of a test. The admission rules in `SKILL.md` decide whether a test exists; these decide how it is written. Each rule names the failure it prevents.

## Determinism

| Rule | Prevents |
|---|---|
| Take application time from an injected clock or the runner's fake timers; read a real monotonic clock only to measure a cost bound | A test that fails at midnight, on a slow machine, or in another time zone |
| Wait on a condition with a deadline; never sleep for a fixed time | A slow suite that still flakes |
| Seed every random source and print the seed on failure | A failure nobody can replay |
| Reach no third-party network; run owned dependencies locally | A red run caused by someone else's outage |
| Pin locale, time zone, environment variables, and working directory inside the test | A test that passes only on the author's machine |
| When the contract promises no order, sort both sides or compare as a multiset; compare as a set only when the contract says duplicates do not count | A failure on an ordering that was never promised, or a duplicate that slips through |
| Compare floating-point values with a tolerance the requirement justifies | A failure on the last bit |

## Isolation

| Rule | Prevents |
|---|---|
| Build the state a test needs inside that test | A test that passes only after another one ran |
| Share no mutable state between tests; reset every global, cache, and singleton a test touches | An order-dependent suite |
| Give each test its own temporary directory, database schema or transaction, and port; ask the system for a free port | Collisions when tests run in parallel |
| Remove what the test created, in a cleanup hook that runs on failure too | Leftovers that break the next run |
| Make every test pass alone, in any order, and beside the others | A suite that cannot be sharded or run in parallel |

## The shape of a test

| Rule | Prevents |
|---|---|
| Give a test one reason to fail | A red test that does not say what broke |
| Name the test for the behavior and the condition, such as `rejects_withdrawal_over_balance` | A name like `test_3` that hides the contract |
| Keep setup, action, and check visibly apart | A test nobody can read at the moment it fails |
| Put no branch, loop, or computation in a test that repeats the logic under test | An oracle that shares the bug |
| For a worked example or a table row, write the expected value as a literal derived from the requirement; for generated inputs, state the relation or the model | An expectation computed by the code it checks |
| Assert the error's class or code, never its message text | A failure when someone rewords a message |
| Assert the whole outcome the clause promises, the unchanged state included | A partial check that passes on a half-applied operation |
| Make the failure output show the expected value, the actual value, and the input | A rerun needed only to see what happened |

## Test doubles

| Rule | Prevents |
|---|---|
| Use the real thing when it is fast and deterministic | Tests that prove the mock |
| Double only at a boundary you do not own, and prefer a fake that obeys the real contract over a mock with scripted answers | A double that drifts from the real dependency |
| Never assert how many times, or in what order, internals were called; when a count or an order is the contract, observe it through public events or effects | A test that breaks on a behavior-preserving refactor |
| Check a fake against the real dependency with the same test set where one exists | A fake that accepts what production rejects |

## Test data

| Rule | Prevents |
|---|---|
| Build data with a builder or factory that has valid defaults, and state in the test only the fields the clause depends on | A reader who cannot tell which field matters |
| Keep input data beside the test or in a named input file; never hide the cause of a result in a far-away fixture | A reader who cannot see why the result follows |
| Use values that cannot be confused: different amounts, different names, no 0 or 1 where they could mask a swap | A swapped argument that still passes |
| Use the smallest data that proves the property | A slow test that proves no more |

## Speed

| Rule | Prevents |
|---|---|
| Keep a unit-level test in milliseconds; start nothing it does not need | An inner loop too slow to use |
| Start an expensive resource once per suite and isolate tests inside it with a transaction or a schema | A container start per test |
| Tag every slow test so the inner loop can skip it | One slow test slowing every run |
| Run tests in parallel once they are isolated | Wall time that grows with the suite |

## Flakes

| Rule | Prevents |
|---|---|
| Treat a test that fails without a code change as a defect with a cause: time, order, shared state, or a race | A suite people stop believing |
| Never add a retry or a longer sleep to make a flake pass | A hidden race that ships |
| Quarantine a flake only with an owner and a reason written beside the tag, and count it in the run report | A quarantine nobody ever clears |

## Concurrency

| Rule | Prevents |
|---|---|
| Run concurrent tests under the race detector or thread sanitizer when the language has one | A data race that happens to pass |
| Force the interleaving with a barrier or a controlled scheduler; never hope a sleep produces it | A race test that tests nothing most runs |
| Repeat a concurrency test 100 times in the slow tier, or as many times as fit its time line, and stop at the first failure | A one-in-a-thousand failure seen only in production |
| Join every thread, task, and child process before the test ends, and fail on a leaked one | Work that outlives its test and breaks another |
