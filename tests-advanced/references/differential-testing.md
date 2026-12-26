# Differential testing

When a second implementation of the same behavior exists, it is an oracle: feed both the same input, and any difference in what they produce is a question someone must answer. You pin both sides, decide exactly what counts as the same, run a corpus through both, and sort every difference by cause. The result is a count you can defend, never a claim of parity wider than the corpus.

You write the comparison harness, the corpus list, and result files. Neither implementation changes: a difference is a finding, never a patch. Everything is local and reversible.

## What you need before starting

| Input | Requirement |
|---|---|
| The subject | The implementation under test, at a named commit and build. |
| The reference | The implementation trusted as the oracle, at a named version, and why it is trusted. |
| A corpus | Real inputs both sides should handle. With none, build one from the project's own test inputs and examples, and say so. |
| Known divergences | Differences the project has already decided to keep, when a record of them exists. |

## The budget

A budget the user states replaces the matching default. Write the budget down before the first comparison, count every unit as it is spent, and never raise a line yourself.

| Line | Default | One unit is |
|---|---|---|
| Corpus inputs | 500 | One input run through both sides |
| Clusters triaged | 5 | One group of differences with a shared cause, explained |
| Minimization attempts | 3 per cluster | One try to shrink a differing input while the difference stays |

When a line is spent with work outstanding, stop and report `budget-spent`: the inputs compared, the clusters explained, and the clusters left, each with one sample input.

## Pin both sides

Record for each side the version or commit, the build command, and the flags used for every run. Then prove each binary is the build you think it is: rebuild it from its pinned source with the recorded flags, or check a build identity that carries the commit, and record the path of the executable each run invokes. A stale binary gives a confident, wrong result, and it is the most common false finding in this work. This step is done when both sides are pinned and proven fresh.

Record source, fixture and executable digests, including the backend the runner actually starts. Rule out self-comparison. Use separate private caches and output directories and reject evidence from a moving tree. Keep originals read-only. Run third-party programs only in an approved, resource-bounded sandbox without network access or credentials.

## Define what counts as the same

Write the comparison contract before the first run.

1. The surface: which outputs are compared, such as standard output, the exit status, written files, and the class of an error.
2. The normalization: the differences that carry no meaning and are removed before comparing, such as absolute paths, timestamps, and the order of an unordered set. Each rule names the meaningless difference it removes. A rule that could hide a real difference is not normalization.
3. The treatment of failure. When one side crashes, hangs, or rejects an input the other accepts, that is a difference. When both reject the input, compare the rejections on the same surface, error class included; rejections that agree are reported in their own column. No input is ever skipped in silence.

Then prove the comparator: hand it one stored output pair with a single compared field altered and confirm it reports a mismatch, and hand it an identical pair and confirm a match. A comparator that has never reported a difference has proven nothing.

## Freeze the cases

List the expected inputs independently of discovery. Key each comparison by corpus, relative path, configuration, observable, mode and platform. Check counts and hashes against that list, reject empty or duplicate selections and report missing, extra or unreadable entries. Freeze the denominator before seeing results. Record exclusions, seeds and the difference between selected and runnable cases. A sample describes only its own coverage.

Distinguish agreement with the recorded fixture from agreement with the intended reference version. Report both if the fixture is stale. Never change expected files or drop a case to make the comparison pass.

## Run the corpus

Run every input through both sides under the same conditions, each with a timeout, and store both raw outputs before normalizing. First run each side twice on a sample of up to 20 inputs; the repeats count against the corpus budget: a side that disagrees with itself is nondeterministic, and its noise must be explained or normalized before any cross-side difference means anything.

Match the working directory semantics, options, locale, input bytes and limits. Store stdout, stderr, produced files and final producer status separately for each key and side. Compare bytes first for byte contracts. Compare all promised fields for semantic contracts. Sort by key, not completion order. A skipped case, failed setup, incomplete pair or missing report is a coverage gap, never agreement. Record crashes, hangs and differing rejections even if one side produced no output.

For a regression claim, replay the same keys on the verified before and after builds. If both engines changed, compare each with its own baseline first. Count new failures, recoveries, moved failures, unchanged results and unresolved cases by original key. Reconcile every key and count with the frozen inventory. Never infer a cause from equal totals.

### When comparing reproducible builds across guests

First check that the contract accepts independently booted guests. Two guests on one machine cannot prove distinct physical hosts, independent toolchain origins or a hosted CI run. If the required environment is unavailable, report that gap.

Use a sealed, hashed input image with the committed sources, exact tools, settings and fixtures. Start two independent offline guests with fresh filesystems, no shared caches, host mounts or credentials, and bounded resources and time. Check the input hashes in each guest. Record actual hostnames and distinct boot IDs. Build each required target and copy with a new empty cache, check each child status, compare bytes within each pair and record every output digest. Run the required native and size checks before emitting a completion marker.

Keep separate guest logs, stderr and exit statuses. A successful launcher exit is insufficient. Verify both completion markers, all child results, the exact expected digest keys and equality across guests. Derive host fingerprints from observed identities using the project's algorithm. Require both the real comparator's affirmative verdict and its successful exit. Keep the raw evidence and report the limits of the claim.

## Cluster and classify the differences

Group the differing inputs by what differs (the field and the error class), as a first sorting. A cluster gets one cause only for the inputs the same evidence explains; split the rest into their own clusters, and keep unexplained inputs as untriaged with a sample. Take clusters largest first, up to the triage budget. For each, shrink one input while the same difference stays, keep the smallest input found and send it for classification.

Start a new read-only reviewer to classify the minimized differences. Send the artifact, rubric and sources only: the minimized inputs, paired observations, comparison contract, specification and documented exceptions. Strip author rationale, preferred causes and debate. Omit prior verdicts unless auditing that verdict. Never fork or resume a conversation. Never self-review. External sends need separate authorization.

Check the launch settings and inherited instructions. Report `parent-turn: verified` or `parent-turn: unverified` separately from `host-instructions: excluded` or `host-instructions: leaked (<carrier>)`. Accept only verified separation and at most neutral conventions. If dispatch fails, times out, returns nothing or shows unverified separation, bias or unknown influence, retry once with a new reviewer and the same neutral input. If the retry fails or no reviewer is available, record `not run`, preserve the paired observations and block classification and any dependent verdict. Never retry a disagreement or count unclassified differences as agreement.

| Class | Meaning |
|---|---|
| Subject defect | The reference is right and the subject is wrong |
| Reference defect | The subject is right by the specification and the reference is wrong |
| Known divergence | The project already decided to differ here, and the record says so |
| Unspecified behavior | The specification allows both outputs |
| Harness artifact | The difference comes from the comparison itself: a missing normalization, an environment leak |

Require the reviewer to cite the specification or documented behavior that distinguishes a subject defect from a reference defect. With no specification to cite, the class is `undecided` and goes to the user.

## What you hand back

The budget, allowed against spent. Both pins with the freshness proof. The comparison contract and the comparator's mismatch proof. The counts: inputs compared, identical accepted outputs, agreeing rejections, and differences, which include unequal rejections. The three add up to the inputs compared. List unpaired or unexecuted keys separately. With any required key missing, report incomplete coverage and withhold a clean verdict. One row per triaged cluster: its size, the minimized input, both outputs, its class, and the evidence for the class. The clusters not triaged, each with a sample. One overall result: `no-difference-found`, `differences-found`, or `budget-spent`. State the agreement as "identical on N of M corpus inputs" and never as parity.
