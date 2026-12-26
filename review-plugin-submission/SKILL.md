---
name: "review-plugin-submission"
name_zh: "插件提交评审"
description: "Use when asked to review a plugin for marketplace readiness via a read-only audit of published quality gates. Not for reviewing a PR or code diff: use reviews."
description_zh: "适用于要求通过只读审计已发布的质量门禁来评审插件是否达到市场上架就绪时。不适用于评审 PR 或代码 diff（用 reviews）。"
author: "gosuda"
version: "1.0.0"
license: Apache-2.0
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "review"
  - "plugin"
  - "submission"
  - "development"
examples:
  - "Use review plugin submission for this task"
  - "Help me apply review plugin submission to my current project"
examples_zh:
  - "使用插件提交评审处理此任务"
  - "帮助我将插件提交评审应用到当前项目中"
---

# Plugin submission review

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

Marketplace readiness gets a read-only audit here: a plugin directory goes in, a sectioned pass/fail report with a submission recommendation comes back in chat. Files, version control state, credentials, paid actions, published artifacts, deployed targets, and remote state all stay untouched. No file is written; the report is the sole artifact. Remote reads stay limited to what the audit itself needs.

Reviewing a pull request or code diff belongs to `reviews`, not to this job.

You need `plugin_root` (required), the absolute path to the plugin directory under audit. You can also supply `gate_rules_path` (optional), an absolute path to a gate rules file defining the named gates, each gate's pass condition, and the exact failure message for its fail path. Without it, the audit runs three built-in default gates: manifest-present, manifest-complete, and file-valid, with no allowlist entries.

## Reading the rules and the manifest

Parse the gate rules file first when one is supplied. Record each named gate (a check, rule, or criterion block) with its pass condition and the exact failure message for its fail path. Also parse the allowlist section when present: each entry is a path prefix, and a file matches when its path relative to `plugin_root` starts with that prefix.

Then confirm the manifest. Locate the plugin manifest at `.claude-plugin/plugin.json`, `.codex-plugin/plugin.json`, `plugin.yaml`, or `plugin.json` under `plugin_root` (reject with a failure report when none exists). Reject with a failure report when the manifest lacks `name`, `version`, or `description`, naming the missing fields. Reject when `name` is not lowercase kebab-case, starting and ending with an alphanumeric character.

## Examining every file in scope

Walk every file under `plugin_root` by traversing directories and following symlinks that resolve inside `plugin_root`. Skip any symlink whose resolved target falls outside `plugin_root`. Leave binary blobs, `node_modules`, and hidden paths out of scope.

For each file in scope, verify syntactic validity for its declared format, then apply each applicable gate to its contents. Treat an absolute path, a `..` traversal that escapes `plugin_root`, a declared component path with no matching file, or a rule, skill, agent, or command file missing its `name` or `description` frontmatter as a gate violation. A gate fails when any file violates its condition; it passes only when every in-scope file satisfies it. Keep evaluating after failures: a parse error for one file (report its path and the error) never halts the rest, and a gate violation marks that gate FAIL while the remaining gates still run.

An allowlisted violation becomes a warning, not a failure: when a violating file's path matches a parsed allowlist entry, record the file path with the matched entry. The gate still passes.

## Independent check for subjective gates

Mechanical checks (manifest presence and fields, syntactic validity, path-escape and missing-file diagnostics) stay in the parent. Any custom gate, allowlist entry, or subjective judgment (whether a named gate's condition holds, whether a violation is allowlisted, whether a warning applies) goes to a new read-only worker that receives the artifact, rubric and sources only: `plugin_root`, the gate rules and allowlist, and the gate rubric; strip author rationale and the parent's preliminary verdict before dispatch. Record two-axis isolation (`parent-turn`: `verified` or `unverified`; `host-instructions`: `excluded` or `leaked (<carrier>)`). If the worker fails, times out, or returns empty, retry once with a new read-only worker; never fork or resume a reviewer and never self-review; a second failure records that gate as `not run`, which blocks the recommendation for that gate (never PASS, never APPROVE) until it is rechecked. Never grade subjective gates via self-review or same-context substitution.

## What you hand back

A chat message carrying the complete sectioned report:

- Summary: one line naming every failing gate and every gate that is `not run`, with the overall recommendation (`APPROVE`, `APPROVE WITH WARNINGS`, or `REJECT`) or a statement that the recommendation is withheld
- Gate results: per named gate, its status (`PASS`, `FAIL`, or `not run`) with a one-line evidence summary
- Warnings: per allowlisted violation, the file path and the matched allowlist entry
- Recommendation: `APPROVE` when all gates pass, `APPROVE WITH WARNINGS` when all gates pass with allowlist triggers, or `REJECT` when one or more gates fail. When no gate fails but at least one is `not run`, withhold the recommendation and name the gates to recheck.

A report containing a FAIL gate is a valid terminal output. Fabricating a passing result is never acceptable.
