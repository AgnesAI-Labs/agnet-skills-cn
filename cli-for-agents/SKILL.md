---
name: "cli-for-agents"
name_zh: "智能体 CLI 设计指南"
description: "Use when designing, building, or reviewing a command-line interface so coding agents and scripts can run it headlessly, covering flags, help output, stdin, errors, idempotency, dry-run, and structured output. Not for driving or profiling an existing CLI in a terminal."
description_zh: "适用于设计、构建或审查命令行界面，使其可被编码智能体与脚本无头运行，涵盖参数、帮助输出、stdin、错误、幂等性、dry-run 与结构化输出。不适用于在终端中驱动或分析已有 CLI。"
author: "gosuda"
version: "1.0.0"
license: Apache-2.0
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "cli"
  - "for"
  - "agents"
  - "development"
examples:
  - "Use cli for agents for this task"
  - "Help me apply cli for agents to my current project"
examples_zh:
  - "使用智能体 CLI 设计指南处理此任务"
  - "帮助我将智能体 CLI 设计指南应用到当前项目中"
---

# CLI for agents

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

Human-oriented CLIs routinely stall coding agents and automation with interactive menus, giant manuals dumped on every run, and vague error strings. This skill designs, builds, or reviews command-line interfaces so headless callers and pipelines can run them reliably.

Choose one mode from the request. Review mode is read-only and changes no files. Design and build mode edits only the target CLI source, help text, and tests the user names, stays local and reversible through version control, and touches nothing remote, no credentials, and no published releases.

## Design and build rules

Apply all nine rules across every command and subcommand you design or modify.

1. Non-interactive first: make every required input expressible as a flag or flag value. Never require arrow-key menus, interactive selectors, or timed prompts. Only fall back to interactive prompts when flags are missing and stdin is an interactive terminal, never the other way around.
   Bad: `mycli deploy` -> interactive prompt asking which environment to pick.
   Good: `mycli deploy --env staging`.
2. Layered discovery without context dumps: keep the top-level command short so callers discover subcommands incrementally (`mycli`, then `mycli deploy --help`). Let each subcommand own its own help text so unused commands stay out of caller context. Never print the entire manual on every invocation.
3. Actionable `--help` with real examples: give every subcommand `--help`, and include an `Examples:` block with real copy-pasteable invocations alongside options and defaults. Examples disambiguate syntax faster than prose.
   ```text
   Options:
     --env     Target environment (staging, production)
     --tag     Image tag (default: latest)
     --force   Skip confirmation

   Examples:
     mycli deploy --env staging
     mycli deploy --env production --tag v1.2.3
     mycli deploy --env staging --force
   ```
4. Stdin, flags, and pipeline composability: accept stdin where structured or bulk input fits pipelines (for example, `cat config.json | mycli config import --stdin`). Avoid fragile positional ordering, never fall back to an interactive prompt on a missing value in a pipeline, and provide single-value or machine-readable output modes so commands chain cleanly (for example, `mycli deploy --env staging --tag "$(mycli build --output tag-only)"`).
5. Fail fast with actionable errors: on invalid arguments, or on missing required flags whenever stdin is not an interactive terminal (or no interactive fallback applies), exit non-zero immediately instead of hanging, and print the failure plus a valid example invocation (and, when useful, the command that lists valid choices).
   ```text
   Error: No image tag specified.
     mycli deploy --env staging --tag <image-tag>
     Available tags: mycli build list --output tags
   ```
6. Idempotent retries: agents retry commands after timeouts or partial failures. Running the same successful command twice should be a safe no-op or report an explicit already-done status rather than duplicating side effects.
7. Guarded destructive and remote actions: provide `--dry-run` (or an equivalent plan preview) so callers can inspect changes before committing. Keep safe defaults for interactive humans while offering explicit `--yes` or `--force` flags to skip confirmation headlessly. Never let `--help`, `--dry-run`, or argument validation mutate state or reach remote services.
8. Predictable command grammar: use one consistent structure across the entire CLI, such as `resource` followed by `verb`. If `mycli service list` exists, `mycli deploy list` and `mycli config list` follow the same shape.
9. Structured machine-useful success output: return concrete identifiers, URLs, paths, or durations on stdout in plain parseable key-value lines or JSON rather than relying on decorative spinners or prose alone.
   ```text
   deployed v1.2.3 to staging
   url: https://staging.example.com
   deploy_id: dep_abc123
   duration: 34s
   ```

## Procedure

### When designing or building a CLI

1. Read the existing command tree, argument parser, help strings, error paths, and tests (or the target specification for a new CLI) before editing. If changing an existing public flag, exit code, or stdout format would break current callers, show an exact preview of the old and new contract and wait for explicit approval before modifying published contracts.
2. Implement or update each touched command and its tests so all nine rules hold.
3. Build and run the CLI in a shell using the repository's build command, and verify each touched subcommand with `--help`, a missing-required-flag call with stdin closed or redirected from `/dev/null` (confirming immediate non-zero exit and an example invocation), a `--dry-run` call for any destructive or remote command, and a representative success invocation only against safe local fixtures or targets. Never run a live remote, visible, or destructive command during verification; stop at `--dry-run` or safe local tests. If the environment cannot build or run the CLI, record that gap explicitly rather than claiming runtime verification.

### When reviewing an existing CLI

1. Inspect the command tree, flag definitions, help output, stdin handling, error messages, retry behavior, destructive guards, and stdout formatting across every command in scope.
2. Check each command against all nine rules: non-interactive path, layered help, examples on `--help`, stdin and pipeline composability, fail-fast errors with example invocations, idempotency, `--dry-run`, confirmation bypass flags, side-effect-free validation and help, consistent command grammar, and structured success output.
3. Report each gap with its `file:line` (or command name) and the smallest concrete fix. Make no file edits.

### When deriving an installed CLI's contract offline

Resolve the launcher to the executable it actually selects and record its version and the applicable local manual or schema; a wrapper can invoke a different binary from the one on `PATH`. Identify a documented offline, echo or dry-run mode before invoking the CLI. Run only in an approved disposable environment that blocks external network access and holds no credentials, production state or service sockets, with updates and interactive prompts disabled. A network trace such as `strace -f -e trace=network` is diagnostic, not isolation; stop on an attempted external connection or an unexplained relay, and stop at static evidence when isolation cannot be established.

Use synthetic input and save stdout, stderr and the producer's exit status separately. For structured output record framing, fields, order and terminal status, and compare the installed records with the schema by version instead of generalizing one capture to other modes. Try an invalid flag, a missing required input and an invalid workspace through the same isolated path; check whether rejection precedes any protocol record, and preserve a sanitized error even when no frame arrives. Label failures the offline mode cannot produce as unverified, parse captured records against independently derived outcomes, and report a missing binary as skipped rather than passed.

## Stop conditions

- No target CLI path, command tree, or specification named: ask which CLI to design or review instead of inventing one.
- Breaking change to existing published flags, exit codes, or machine-readable output: stop, show an exact preview of the old and new contract, and obtain explicit user approval before modifying the public interface.

## What you hand back

In design or build mode, hand back the changed files, confirmation of each of the nine rules per touched command, and the observed `--help`, error, `--dry-run`, and success outputs (or the exact checks left unverified). A touched command counts as done only when all nine rules hold for it and its tests, and any breaking contract change was ruled out or explicitly approved from an exact preview; where the environment could not build or run the CLI, report that limit instead of claiming runtime verification.

In review mode, after reading the source files for every command in scope, hand back a checklist table across all nine rules with exact file locations, concrete gaps, and minimal fixes, with no files mutated. A command counts as audited only when it carries a pass or gap verdict for each of the nine rules and every gap carries an exact location and the smallest concrete fix.
