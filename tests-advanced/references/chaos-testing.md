# Chaos testing

A chaos experiment tries to disprove one claim: the system keeps its steady state when a real fault hits it. You state the steady state as a number, inject one fault into a running system, watch the number, remove the fault, and watch the system recover. A claim that survives earns some confidence. A claim that breaks is a finding worth more than a green run.

You inject faults only into a local or disposable environment that this run started or that the user names as disposable. Never inject a fault into production or a shared environment. A target that is not isolated and disposable is `blocked`. Every fault stays inside the target: fill a disk, skew a clock, or exhaust memory only inside a container, a virtual machine, or a quota that belongs to the target, and never on the host other work shares. You write experiment scripts and evidence; product source and deployment configuration stay untouched, and a weakness is a finding, never a patch.

## What you need before starting

| Input | Requirement |
|---|---|
| A running system | Started by this run or named disposable by the user, with its dependencies. |
| A steady-state signal | A measurable output that shows the system doing its job: successful requests per second, a queue draining, a job finishing. Never an internal detail such as CPU load. |
| A fault tool | What the environment already offers: process signals, the container runtime, a network shaping tool, a proxy that can add faults. Never install one unasked; an experiment with no available tool is `blocked`. |

## The budget

A budget the user states replaces the matching default. Write the budget down before the first fault, count every unit as it is spent, and never raise a line yourself.

| Line | Default | One unit is |
|---|---|---|
| Experiments | 3 | One fault, injected once |
| Fault duration | 60 seconds | The longest one fault stays in place. Schedule the removal command to run at this deadline before you inject, so the fault ends even if you stop |
| Recovery wait | 120 seconds | The longest you watch for recovery after a fault ends |
| Confirmation reruns | 1 per finding | One repeat of an experiment that broke its tolerance and then recovered |

When a line is spent with work outstanding, stop, confirm every fault is removed, and report `budget-spent` with the experiments run and not run.

## State the hypothesis

Measure the steady-state signal with no fault, over at least ten samples, and record its normal range. Then write the hypothesis for each experiment: under this fault, the signal stays inside this tolerance, and it returns to the normal range within this time after the fault ends, a time no longer than the recovery wait. Write the tolerance and the recovery time before the experiment runs; a bar chosen after the result is not a bar. This step is done when the baseline range and each hypothesis are written down.

## Choose the faults

Pick faults the system will meet in real operation, most likely and most damaging first, up to the experiment budget.

| Family | Examples |
|---|---|
| Process | Kill or pause an instance, restart it mid-request |
| Dependency | Stop the database, cache, or queue; refuse its connections |
| Network | Add latency, drop packets, cut one side off from another |
| Resource | Fill the disk, exhaust file descriptors or memory, saturate the pool |
| Time | Skew the clock, expire a token or certificate mid-operation |

For every fault, write the command that removes it before you write the command that injects it, and prove the removal command works on a harmless target first. A fault with no proven way back, or one that cannot stay inside the target, is not run.

### When the disk must fill

For a staged write or offline rebuild, test the promise that existing data survives until publication. Count each injection against the experiment budget. Use an approved local image with no network, credentials, host data or runtime socket. Run unprivileged with a read-only root, limited CPU, memory and processes, and a deadline. Mount only needed inputs read-only. Keep the runtime home, source and old store on separate, larger private filesystems. Put the destination on a bounded private tmpfs. If the CLI recreates its scratch directory, mount its parent, not the scratch directory.

1. Verify the mount type, capacity, page size and distinct filesystem identities inside the guest. Run a nonempty fixture on a separate store with space to spare. Check the complete output against the input or a reference build. Before injecting the fault, record the existing file digest or close the seeded test store and record each family's row count and SHA-256 digest over ordered, length-delimited records, including metadata and stale keys.
2. Write, sync and close a non-sparse filler on the destination mount outside the scratch subtree. Check free pages. For a staged copy, leave room for one copy but not two. For a rebuild, test early staging and a later family separately. In the latter case size the runs in whole pages and prove an earlier table fit. Keep real writes intact.
3. Require the actual `ENOSPC` at the intended operation, a reported failure, no success signal, no incomplete publication and scratch cleanup. A permission error, busy mount or empty rebuild is not the fault. If the API hides the error, confirm exhaustion with a separate write on the same mount. Compare the old file's digest or reopen the store and compare every count and digest. A total alone can hide lost rows. Check a neighboring success and a negative control that fails specifically on preservation. If another writer can replace the file, verify that its complete replacement survives a failed write.
4. Remove only the filler and retry on the preserved store. Verify replacement bytes, family digests, generation metadata, removal of stale keys and cleanup. Keep failure and recovery evidence separately with executable hashes and revisions. Dispose of the private filesystems. A failure before reset says nothing about rollback after reset or crash safety.

## Run one experiment at a time

1. Confirm the signal is in its normal range. A system that is already unhealthy gets no fault.
2. Inject one fault, under its timeout.
3. Watch the signal while the fault holds. Abort when the damage leaves the planned scope, such as data outside the test set changing or a process outside the system failing: remove the fault at once, confirm the removal, inject nothing further, and report the trigger and the state after recovery.
4. Remove the fault and confirm the removal took effect.
5. Watch the signal until it returns to the normal range or the recovery time passes.
6. Record one verdict: `held`, `degraded-within-tolerance`, `broke-tolerance`, or `did-not-recover`.

A `broke-tolerance` verdict on a system that then recovered spends its confirmation rerun, which also counts as an experiment. A second breach confirms the finding and starts no further rerun. A rerun that holds leaves the breach reported as unconfirmed, never as `held`. When no rerun fits the budget, keep the breach and report `budget-spent`. A `did-not-recover` verdict is a finding at once and ends the run. The next experiment starts only after the system is back in its normal range.

## When the run stops early

- A fault cannot be removed: stop everything, restore by restarting the target this run started, and report the fault and the state left behind.
- The system does not recover between experiments: stop and report `did-not-recover` as the result.
- The experiment would need data that matters, production, or a shared environment: stop and name the need.

## What you hand back

The budget, allowed against spent. The baseline range of the steady-state signal. One row per experiment: the fault, the hypothesis, the signal during and after, the verdict, and proof the fault was removed. Each finding with its weakness named in one sentence, such as "requests hang without a timeout when the cache refuses connections". The experiments not run, and one overall result: `held`, `weaknesses-found`, `did-not-recover`, `budget-spent`, or `blocked`.
