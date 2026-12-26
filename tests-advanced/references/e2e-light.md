# Light end-to-end check

A light check answers one question fast: does the critical path still work end to end after this change? It is not full e2e and never claims to be. You skip stages a full run insists on and take shortcuts through setup, and you pay for the speed with honesty: every skip and every shortcut is listed, and the result carries the label `light`.

One rule governs every shortcut: shorten the setup, never the check. Anything before or around the behavior under test may be skipped or faked. The behavior under test runs through the real code, and its outcome is checked for real.

By default you write nothing that lasts: throwaway scripts and evidence go in a scratch directory and are deleted at the end, and seeded data stays in a local disposable store. No product source changes, and no test joins the suite unless the user asks. Nothing runs against production or a shared environment.

## The budget

A budget the user states replaces the matching default. Write it down before the first action, count every unit, and never raise a line yourself.

| Line | Default | One unit is |
|---|---|---|
| Journeys | 2 | The critical path, and at most one more |
| Straight tries per blocked step | 1 | One attempt to pass a blocked step the proper way before shortcutting or skipping it |
| Runs per journey | 2 | One traversal of the path from its starting state to the outcome check |

A spent straight try means shortcut or skip, as the run steps say. When the journey line or the run line is spent with work outstanding, stop and report `budget-spent` with what was and was not checked.

## Pick the critical path

The critical path is the one journey this change most likely broke. Take it from the diff or from the user's words, and start it as close to the changed behavior as the system allows. This step is done when you can state the path as a starting state, the steps under test, and the outcome the requirement expects.

## Skip what can be skipped

| A full run would | Skip or shortcut it when | The shortcut |
|---|---|---|
| Build and start a fresh environment | A dev server or built artifact is already up and contains the change | Reuse it, after confirming the change is in it |
| Sign up and sign in through the UI | Authentication is not what changed | Inject a session, token, or cookie, or use a seeded account |
| Create prerequisite data through the product | That data is not under test | Insert it through the database, an API, or a factory |
| Call third parties | The call sits outside the change | Stub it locally; use a provider sandbox only when the user names it |
| Wait for a scheduled or background job | The schedule is not under test | Trigger the job directly |
| Cover every journey, browser, and device | The diff touches one path | Take the one path on one target |
| Write a durable test file | Nobody asked for one | Drive the path by hand or with a throwaway script |
| Tear down with care | The data lives in a disposable local store | Leave it, and say so |

Every row you use goes into the report with its reason.

A shortcut keeps everything the behavior under test depends on. Inject the role the journey needs, never a stronger one. Seed data in the shape the product itself writes. Before you trigger a job directly, see that the real step queued it.

## Never skip

The checks that are never skipped: the changed behavior runs through its real code path unmocked; the outcome is read from the system through an oracle that does not share the code path under test and is compared with what the requirement says, because the absence of an error is not an outcome; the outcome is tied to this run by a value unique to it that you read back or by a comparison of the state before and after the action, and otherwise the result is `blocked`; and no shortcut touches production data, a real credential, or a real payment, none edits product source, and an auth bypass is an injected test session, never a disabled check in code.

## Run it

1. Write down the path and the budget.
2. Reach the starting state by the shortest honest route, using the table above.
3. Perform the steps under test for real and capture the evidence: output, response, screenshot, or the stored record.
4. Compare the observed outcome with the expected one.
5. When a step blocks, spend the straight tries the budget allows and stop at the first success. If it still blocks and sits outside the changed behavior, shortcut around it. Report `light-fail` only when you observed the behavior doing the wrong thing; a changed step you could not reach or observe is `blocked`.
6. Put the decisive observation and the expected value into the report, then delete the throwaway scripts and scratch evidence, on every exit.

## What the result means

| Result | Meaning |
|---|---|
| `light-pass` | The critical path worked with the listed skips and shortcuts. It proves nothing about untouched journeys, skipped stages, or release readiness |
| `light-fail` | The behavior under test did the wrong thing; the report carries the reproduction and the evidence |
| `blocked` | The path could not be reached even with shortcuts; the report names the blocking step |
| `budget-spent` | The budget ran out first |

## What you hand back

A `LIGHT` block: the budget allowed against spent, and one row per path with its result, every skip with its reason, every shortcut taken, the evidence, and what stays unproven, which is exactly what a full `e2e` run would add. A path the budget did not reach is marked `budget-spent`.
