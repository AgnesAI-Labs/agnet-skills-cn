# Metamorphic testing

Some programs have no known correct output. Nobody can say what the right top ten results are for a query, or the exact output of a simulation. Metamorphic testing checks such a program without one: you cannot say what one output should be, but you can say how two outputs must relate. Narrow a search filter and the full set of matches can only shrink. Convert the input units and the answer converts with them. A broken relation is a candidate bug, found with no expected value at all; check the relation and its tolerance against the requirement before you blame the program.

You write test files that hold the relations and their input generators. Product source stays untouched: a violated relation is a finding, never a patch. Everything is local and reversible.

## What you need before starting

| Input | Requirement |
|---|---|
| The function or feature | Reachable through a public seam, and runnable many times cheaply. |
| Its requirement | What the program is meant to compute. Relations come from this, never from watching the implementation. |
| A way to generate inputs | The project's property-testing library when it has one, otherwise a loop over a seeded generator. Never install a library unasked. |

## The budget

A budget the user states replaces the matching default. Write the budget down before the first run, count every unit as it is spent, and never raise a line yourself.

| Line | Default | One unit is |
|---|---|---|
| Relations | 5 | One metamorphic relation with its transformation and its check |
| Source inputs | 100 per relation | One generated input and its follow-up |
| Violations triaged | 3 | One violation classified, after at most ten tries to shrink its input |

When a line is spent with work outstanding, stop and report `budget-spent`: the relations checked, the violations triaged, and the violations left.

## Derive the relations

Before generating inputs, start a new read-only reviewer to derive the relations. Send the artifact, rubric and sources only: the requirements, input domain and public contract. Withhold the implementation, observed outputs and proposed relations. Strip author rationale, preferred answers and prior debate. Omit prior verdicts unless auditing that verdict. Never fork or resume a conversation. Never self-review. External sends need separate authorization.

Check launch settings and inherited instructions. Report `parent-turn: verified` or `parent-turn: unverified` separately from `host-instructions: excluded` or `host-instructions: leaked (<carrier>)`. Accept only verified separation and at most neutral conventions. If dispatch fails, times out, returns nothing or shows unverified separation, bias or unknown influence, retry once with a new reviewer and the same neutral input. If the retry fails or no reviewer is available, record `not run`, keep partial evidence and block the affected relations and their tests. Never retry a disagreement or count missing coverage as a pass.

Give the reviewer the relation families below as the rubric. The parent selects and tests the returned candidates within the budget.

A relation has three parts: a source input, a transformation that makes the follow-up input, and the rule the two outputs must obey. Search these families for relations the requirement makes necessary:

| Family | The rule | Example |
|---|---|---|
| Invariance | The output does not change | Reordering the documents does not change which ones match |
| Monotonicity | The output moves one way only | Adding a filter never adds a match to the full result set |
| Scaling | The output scales with the input | Prices in cents give totals in cents |
| Composition | The whole agrees with its parts | The sum over a list equals the sum of the sums of its halves |
| Inversion | Undoing the input undoes the output | Decoding an encoded value returns it |
| Subset | A part of the input gives a part of the output | Every match for a narrower date range is a match for the wider one |

Keep a relation only when you can justify it from the requirement in one sentence. A relation over a truncated output, such as the first ten results, needs its own justification: removing one result can promote another into view. A relation read off the current behavior turns today's bug into tomorrow's check. Rank the candidates by the fault each would expose and take the top of the ranking up to the relation budget. This step is done when every kept relation has its three parts, its justification, and one named fault it would catch.

## Reject relations that catch no fault

Every relation has blind spots: reordering invariance holds for a search that returns nothing at all. For each relation, name one plausible wrong implementation it would catch and one it would miss, and cover an important miss with a second relation. Cut a relation only when no plausible fault breaks it. Where a known-bad version or an older buggy commit exists, run the relation against it and confirm the violation.

## Generate and check

1. Generate source inputs across the input space the requirement covers: typical values, boundaries, empty and single-element cases, and large cases.
2. Apply the transformation to get each follow-up input.
3. Run the program on both and check the rule. For floating-point and learned outputs, state the tolerance before the run, and justify it from the requirement.
4. Record the generator seed and the input pair with every run. For a nondeterministic output, keep the settings and every trial's output as well, because the seed replays the inputs only. A rerun and a shrink attempt each count as a source input.

For a nondeterministic feature, fix every setting you can and state the relation over a sample: the rule holds in at least a stated share of repeated trials, with the share and the trial count, five by default, written before the run.

## Triage each violation

Shrink the violating input while it still breaks the rule, keep the smallest input found, then classify it.

| Class | Sign | What you do |
|---|---|---|
| Program bug | The relation is justified and the program breaks it | Record the minimized pair, both outputs, and the rule |
| Wrong relation | The requirement allows the observed outputs | Fix or drop the relation, and say which |
| Tolerance too tight | The difference is numeric noise the requirement accepts | Restate the tolerance with its justification and rerun |

Never loosen a relation or a tolerance only to make a run pass.

## What you hand back

The budget, allowed against spent. One row per relation: the transformation, the rule, the requirement sentence behind it, the fault it would catch, inputs run, and violations. Each triaged violation with its minimized input pair, both outputs, and its class. The violations not triaged, with their input seeds. For a sampled relation, the passes out of the trials, the threshold, the settings, and the kept output pairs. One overall result: `relations-hold`, `violations-found`, or `budget-spent`. Relations that hold on the inputs run never prove the program correct.
