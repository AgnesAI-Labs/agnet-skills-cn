# DStack Infra

DStack workflows for CI, deployment, observability, cost, and infrastructure tooling. Install it with `claude plugin install dstack-infra@dstack` in Claude Code or `codex plugin add dstack-infra@dstack` in Codex; Claude Code invokes its skills as `/dstack-infra:<slug>`. Read a skill's SKILL.md before you recommend it.

## Routes

- Red CI is core `/skill:ci-fix`; building or changing pipelines and quality gates is `/skill:ci-cd`, which requires a rollback only when the pipeline deploys. For local shell and just recipes that verify obligations, use `/skill:shell-gate-authoring`.
- Environment-dependent code or missing runtime configuration: `/skill:environment-contract-audit`. Telemetry and alerts, including the telemetry to diagnose a production issue that current signals cannot explain: `/skill:observability`. Local Terraform HCL formatting and validation, excluding state changes and deployment: `/skill:terraform-style-check` (user only). `/skill:environment-contract-audit`, `/skill:observability`, and `/skill:terraform-style-check` (user only) verify outputs at hand-back. CI capacity and required-check safety: core `/skill:reduce-ci-time` (`mode: audit-only`).
- Shipping a merged or ready change to running users (release gating, publishing or deploying through the repository mechanism, live verification of the destination, and rollback): `/skill:release-and-deploy`. It binds shipped examples to producers and versions, checks for missing public entries or migration destinations, and keeps announcements separate from deployment approval. It never performs merge queue, merge train, or auto-merge operations; those need dstack-git's `/skill:gate-and-merge` (user only).
- Explaining one failed or slow request by ordering its spans, logs, and events across services: `/skill:trace-forensics`.
