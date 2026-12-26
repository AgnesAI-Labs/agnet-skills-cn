# Exploratory testing

Scripted tests find the problems someone predicted. An exploratory session finds the others: you learn the product while you test it, and each result decides the next probe. What keeps this from becoming wandering is the charter, one sentence that says where to look and what to look for, and the session budget that ends the search.

You operate the running product through its real interface and write only session notes and evidence. No test code, no product change, no fix: a problem you find is a reproduced finding. Use only an isolated local target and data that belong to this session. A probe that would need production, a shared environment, or another user's data is not run; report it, and mark the session `blocked` when the charter cannot go on without it.

## What you need before starting

| Input | Requirement |
|---|---|
| A running target | The build, page, command, or API to explore, reachable locally. |
| A charter | Supplied by the user, or written by you from the request in this form: explore `<target>` with `<techniques or data>` to discover `<kind of problem>`. |
| A way in | The browser driver, terminal, or HTTP client already available. With none, stop as `blocked`. |

## The budget

A budget the user states replaces the matching default. Write the budget down before the first probe, count every unit as it is spent, and never raise a line yourself.

| Line | Default | One unit is |
|---|---|---|
| Charters | 1 | One session with one mission |
| Probes | 25 per charter | One interaction started, whatever its result; a repeated submission counts each time |
| Reproduction attempts | 2 per suspected problem | One try to make a problem happen again from a clean state |

When the probes are spent, the session ends, even mid-thread: report `budget-spent` with the threads left open. Each interaction of a reproduction counts as a probe. A problem reproduced on any allowed attempt is a finding. Report `unreproduced` only when every attempt failed, and say so when the probe budget ended before an attempt could run.

## Write the charter

A good charter is narrow enough to finish and open enough to surprise: "explore checkout with interrupted and repeated submissions to discover lost or duplicated orders". A charter that names no kind of problem ("test the app") is rewritten before the session starts. This step is done when the charter names one target, the techniques, and the kind of problem.

## Run the session

Spend up to three probes learning the target the way a user would, and keep at least one probe for the charter. Then vary one thing at a time and let each result pick the next probe. Draw the variations from these families:

| Family | Probes |
|---|---|
| Data | Empty, at and past the length limit, boundary values, other scripts and emoji, the wrong type |
| Sequence | Steps out of order, a step repeated, a step skipped, back and forward |
| Interruption | Reload mid-action, double submit, cancel, lose the connection, time out |
| State | The same record in two sessions, stale data, an action after sign-out |
| Roles | The same action as another user, with fewer rights, with none |
| Consistency | Create, read, change, and delete one thing and compare every view of it |

Write one line of notes per probe as you go: what you did, what happened, and whether it surprised you. Notes written from memory afterward are not session notes.

A surprise outside the charter is recorded as an opportunity for a later charter and is not chased. That one rule is what the charter is for.

## Confirm each suspected problem

Before a surprise becomes a finding, reproduce it from a clean state inside the reproduction budget. Then write it up: the steps, what you expected and why, what happened, and the evidence. A surprise that does not reproduce is reported as `unreproduced`, with the one observation you have. Whether an odd behavior is a defect depends on a requirement; with no requirement to cite, report it as a question for the user.

## What you hand back

A session report: the charter, the budget allowed against spent, and the notes in order. The findings, each reproduced, with steps, expectation, observation, and evidence. The unreproduced surprises and the questions. What the session covered and what it did not. The opportunities, each written as a ready charter. One overall result: `problems-found`, `nothing-found`, `budget-spent`, or `blocked`. Nothing found inside one charter never means the product is clean.
