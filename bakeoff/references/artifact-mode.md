# Competing artifact implementations (`fidelity: artifact`)

Generate, cross-judge, graft, and verify competing concrete implementations of one artifact in isolated local paths. Keep everything local (candidate worktrees or directories and the synthesis artifact); rollback is deleting them. Never mutate remote, credential, VCS history, or published state.

## Setup and isolation

State the artifact contract and derive a 3 to 6 criterion rubric where every criterion names an observable behavior rather than a vague quality. Keep the rubric strictly for the coordinator and cross-judge; candidates receive only the task prompt, an optional shared grounding path, and their own isolated output path (a git worktree where possible, or a unique local directory, never shared mutable paths). Supply candidate count `N` (minimum 2) and an optional model pool (defaulting to available models, preferring a different model family for the cross-judge).

## Contest sequence

1. Fan out: spawn all `N` candidates concurrently with the task prompt, optional grounding path, and isolated output path. Require both the artifact and a short rationale naming considered and rejected alternatives (mandatory for grafting). Record an empty candidate as a dropout and continue with `N - 1`.
2. Cross-judge: only after every candidate finishes writing, spawn one read-only judge (preferring a different model family from the coordinator when available) with the rubric and labeled candidate paths to score each criterion and recommend a base with rationale.
3. Pick the base: read every candidate end to end and score criterion by criterion against the rubric. Confirm judge agreement or resolve disagreement by reading both rationales (reframing an ambiguous rubric if needed). Pick the candidate easiest for a future maintainer to extend without breaking invariants, preferring a cleaner boundary or smaller surface on ties.
4. Graft: inspect each losing candidate for 1 to 2 ideas worth porting, fold each graft in by hand re-derived from first principles so one coherent mental model holds rather than pasted seams, and record each graft's origin and each rejection's reason. If all candidates converged, ship the consensus without grafting.
5. Verify: run the full external verification the artifact would face outside the arena. If verification fails, return to grafting if a losing candidate caught it, or reframe and restart if the brief itself was flawed. Leave one synthesis note alongside the artifact at the base path naming the base candidate, grafts with origins, rejections with reasons, dropouts, cross-judge verdict, and verification result.

## Stop conditions

- Fewer than two candidates producing output: report `blocked` with dropout reasons; judge nothing.
- Wildly diverging incompatible shapes: the task was under-specified; reframe and restart rather than averaging incompatible shapes.
