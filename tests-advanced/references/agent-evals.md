# Agent evals

An agent does not give the same answer twice, so one good run proves nothing and one bad run proves little. An eval replaces the impression with a measurement: a fixed set of tasks, a grader for each, several trials per task, and a pass rate you can compare before and after a change. You build the smallest eval that can answer the question asked, run it, and read the transcripts behind the numbers.

You write task definitions, graders, and result files, and you run the agent under test in an isolated local environment. Every run spends model calls. Run only against the model access the user already uses for this work, never start a paid judge or a paid service the user did not name, and never let a trial write to a remote system. Do not edit the prompt, skill or agent under test. A failing task is a finding.

## What you need before starting

| Input | Requirement |
|---|---|
| The thing under test | A prompt, skill, or agent with a command that runs it on one task and returns its transcript. |
| The question | What the eval decides: did this change help, did it break something, or can the agent do this at all. |
| Failure examples | Real cases where the agent went wrong, when they exist. They make the best tasks. |

## The budget

A budget the user states replaces the matching default. Write the budget down before the first trial, count every unit as it is spent, and never raise a line yourself.

| Line | Default | One unit is |
|---|---|---|
| Tasks | 20 | One task with its grader |
| Trials | 3 per task per version | One graded run of the agent on one task from a clean state, a timed-out run included |
| Agent runs | 60 in total | Any single run of the agent, including reruns after a harness fix |
| Trial limit | 10 minutes | The longest one trial runs, enforced by a timeout on its command; a trial that hits it is stopped and graded as failed |
| Judge calls | 0 | One call to a model that grades an output; above zero only when the user states a number |

When a line is spent with work outstanding, stop and report `budget-spent`: the tasks and trials completed, and the results so far labeled partial. A before-and-after comparison runs both versions inside the same agent-run budget, so plan tasks times trials times two before the first trial.

## Write the tasks

Draw tasks from real failures first, then from the behaviors the change is meant to affect. Each task states its starting state, the instruction given to the agent, and a success criterion two reviewers would grade the same way. "Summarize this well" is not a criterion; "the summary names the three action items in the source" is.

Solve each task once yourself, or show a reference solution, to prove it is solvable and the grader accepts a correct answer. A task that no correct answer can pass measures the grader. Balance the set: include cases where the agent must act and cases where it must not, such as a prompt that should not trigger the skill. A set with only positive cases rewards an agent that always acts.

## Write the graders

Grade the outcome before the path. Prefer graders in this order, and stop at the first that can decide the task:

1. Code that inspects the final state: the file exists with the right content, the tests pass, the record changed.
2. Code that inspects the transcript: a required tool was called, a forbidden one was not.
3. A model judge with a written rubric, only for qualities code cannot check, and only inside the judge budget. Check the judge against at least five outputs you graded by hand, and use it only when it agrees on every one.

Do not grade the exact sequence of steps unless the sequence is the requirement. An agent that reaches the right state by another route has passed.

Keep every grader out of the trial's reach. The agent under test cannot see or edit the checks that grade it, so it cannot pass by changing a test or a fixture.

See each grader fail once: give it a wrong outcome and confirm it says fail. A grader that passes everything is the most common defect in an eval.

## Audit the task set and rubric

Before trials, start a new read-only reviewer to audit the task set and rubric. Send the artifact, rubric and sources only: the frozen tasks, graders, requirements and example cases. Ask which behaviors lack a task, which correct answers would fail and which wrong outcomes would pass. Strip author rationale, commentary, preferred answers and prior debate. Omit prior verdicts unless auditing that verdict. Never fork or resume a conversation. Never self-review. This check does not authorize model grading, spending or external sends. Obtain separate authorization for an external send.

Check how the reviewer started and what instructions it inherited. Report `parent-turn: verified` or `parent-turn: unverified` separately from `host-instructions: excluded` or `host-instructions: leaked (<carrier>)`. Accept only verified separation and at most neutral conventions. If dispatch fails, times out, returns nothing or shows unverified separation, bias or unknown influence, retry once with a new reviewer and the same neutral input. If the retry fails or no reviewer is available, record `not run`, keep partial evidence and block acceptance of the task set and trials that depend on it. Never retry a disagreement or count missing results as a pass.

Resolve supported defects and submit any revised tasks or rubric to a new reviewer before trials. Keep this audit separate from the trial grades.

## Run the trials

Start every trial from a clean, isolated state so no trial reads another's leftovers. Run the trials per task, record the full transcript and the grade for each, and record the model, the settings, and the version of the thing under test. When a trial fails because the harness broke rather than the agent, record it as `invalid` with the transcript evidence and keep it out of both pass measures. It still counts as an agent run. Fix the harness and replace the trial only inside the remaining agent-run budget.

## Read the result

Report two numbers for the task set, because they answer different questions. The share of tasks passed in at least one trial shows what the agent can do. The share passed in every trial shows what it does reliably. An agent meant to run unattended is judged on the second.

Read the transcripts of the failures, and of a few passes, before drawing any conclusion: a task can fail because the criterion was wrong, and pass for a reason that will not hold. For a before-and-after comparison, run both versions on the same tasks with the same trial count, and count the tasks that one version passed in every trial and the other did not, in each direction. Before the first trial, write down how large a difference would count as a real change for this task set. Report both counts and the number of tasks, and report `inconclusive` when the difference is smaller than that: a set this small detects large changes only.

## What you hand back

The budget, allowed against spent, with the model and settings. One row per task: its criterion, its grader kind, trials passed, and both pass measures. The failures, each classified as agent failure, task defect, or grader defect, with the transcript evidence. For a comparison, the two versions side by side and whether the difference is distinguishable. The task files and the command that reruns the eval. One overall result: `answers-the-question`, `inconclusive`, or `budget-spent`.
