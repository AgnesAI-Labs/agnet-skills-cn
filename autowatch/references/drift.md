# Drift classification

Load this file during finish, when changed copies may have drifted from their owning source, and whenever a run must classify a changed copy before routing it. The parent performs the classification. Knowing that a generator exists does not prove it owns every paragraph.

Before classifying each copy, establish its authoritative source from its generator, specification, or documented contract, and assign it to one of three classes on that basis. Classify each statement on its own, so a descriptive statement and a normative promise in the same Markdown file can take different classes and different owners. A mixed page yields separate decisions, one record per statement or copy. If source or class is unresolved, name the missing evidence, leave the copy unchanged, and continue with unrelated items. Classification grants no edit authority. It only routes the copy to its owner:

- `generated_output`: route to its generator, which regenerates the copy.
- `descriptive_doc`: route to the documentation owner for safe changes.
- `active_promise` (contract, ADR, or spec): route to the contract owner without rewriting it. Never rewrite an active promise to match faulty code.

Return one record per classified statement or copy:

```yaml
artifact_path: <path>
replica_class: generated_output | descriptive_doc | active_promise
owning_source: <source>
evidence: <text>
routed_owner: <owner>
```
