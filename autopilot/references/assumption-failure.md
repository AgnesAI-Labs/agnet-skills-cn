# Assumption failure record

Load this file only when evidence against an approved assumption surfaces during a run. The parent checks the evidence against one approved premise in `spec_path` at the exact `spec_revision`. Do not rewrite the approved spec from this record.

If the code violates a valid premise, treat it as a code defect and leave the plan unchanged. Missing or inconclusive evidence does not disprove the premise. A plain code defect or uncertain claim emits no record and makes no spec edit.

Fill out and return the record only if the evidence disproves that premise. Quote the premise verbatim in `stated_premise` and cite the contradiction in `disproving_evidence`. Trace all direct and transitive dependents into `affected_dependent_clauses`. List a clause in `unaffected_runnable_clauses` only if it has no such dependency and can run now.

```yaml
spec_path: <path>
spec_revision: <revision>
clause_id: <id>
stated_premise: <text>
disproving_evidence: <text>
affected_dependent_clauses: [<ids>]
unaffected_runnable_clauses: [<ids>]
handoff_target: spec-driven
```

Pause only `affected_dependent_clauses` and continue `unaffected_runnable_clauses`. A disproved premise pauses its dependents. It never invalidates unrelated clauses.
