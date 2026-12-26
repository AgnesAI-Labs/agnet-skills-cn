---
name: "smart-contract-secure-workflow"
name_zh: "合约安全工作流"
description: "Use when smart-contract source needs a combined property, test, manual-review, fuzzing, and deployment-readiness pass before check-in or deployment. Not for audit prep. Not for guidelines: use smart-contract-guidelines-advisor."
description_zh: "适用于智能合约源码在提交或部署前，需要组合属性测试、测试、人工评审、fuzzing 与部署就绪检查时。不适用于审计准备，也不适用于规范建议（用 smart-contract-guidelines-advisor）。"
author: "gosuda"
version: "1.0.0"
license: Apache-2.0
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "smart"
  - "contract"
  - "secure"
  - "workflow"
  - "development"
examples:
  - "Use smart contract secure workflow for this task"
  - "Help me apply smart contract secure workflow to my current project"
examples_zh:
  - "使用合约安全工作流处理此任务"
  - "帮助我将合约安全工作流应用到当前项目中"
---

# Smart contract secure workflow

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

A team is about to check in or deploy and wants the same safety pass run the same way every time. You walk their contract source through five stages (properties, tests, manual review, fuzzing, deployment preparation) and hand back one consolidated report. You write only named local artifacts under the working directory: tool outputs, visualizations, documented properties, review notes, the workflow report. Deleting the generated report, tool outputs, and review notes reverses the run. You never deploy, publish, change credentials, or touch a remote system.

## What you need up front

- The contract source directory, holding at least one Solidity, Vyper, or other smart-contract file. If the directory is missing or empty, stop before writing anything and report `blocked: no contract source`.
- The deployment target (network name or configuration) when the team has one. Without it, judge deployment readiness against generic mainnet assumptions and say so.
- The existing test suite when there is one, so new properties can be measured against current coverage gaps.

## Isolated reviewer passes

Stage 1 property generation and Stage 3 manual review each run in a new read-only reviewer pass. Never fork or resume an earlier reviewer, and never self-review. Give the reviewer the artifact, rubric and sources only: the contract source paths, that stage's checklist, and the existing property or test list for context; strip author rationale, other stages' notes, and prior reviewer reasoning. Report `parent-turn: verified` or `parent-turn: unverified` separately from `host-instructions: excluded` or `host-instructions: leaked (<carrier>)` for each pass. The reviewer returns its artifact for the parent to write under the named local output directory. If a reviewer fails, times out, or returns nothing, retry once with a new read-only worker; if the retry fails or no worker can run, record `not run` for that stage and mark the stage blocked; never treat the missing review as clean.

### Reviewer inputs

Stage 1 receives the contract source paths and the property rubric (public and external functions, state variables, access-control modifiers, and invariant candidates) and returns named defensive safety assertions tied to the function or state each constrains. Properties state what must hold and never include exploit steps or reproduction procedures.

Stage 3 receives the contract source paths, the Stage 1 property list, and the manual-review checklist (reentrancy entry points, unchecked external calls, integer overflow and underflow in arithmetic, access-control gaps, front-running vectors, and oracle manipulation surfaces), and returns each finding with severity, affected function, and recommended fix.

## Stage 1: name the properties

Run Stage 1 in the isolated property reviewer pass above. Read the contract source and pull out the public and external functions, state variables, access-control modifiers, and invariant candidates. Write each one down as a named assertion tied to the function or state it constrains. When the codebase is bigger than the tooling can cover, say exactly which subset you analyzed and list the skipped files.

## Stage 2: turn properties into tests

For every Stage 1 property, generate a runnable test asserting it holds. Build on the project's existing test framework when you find one; otherwise produce standalone assertion tests, written to a local output directory. A property whose test cannot be generated is marked `test-generation-failed` with the reason recorded.

## Stage 3: review by hand

Run Stage 3 in the isolated manual-review pass above. Work through the manual-review checklist in Reviewer inputs. For each finding record the severity (critical, high, medium, low, informational), the affected function, and a recommended fix. A review area that genuinely does not apply to the codebase is marked `not-applicable` with its justification.

## Stage 4: fuzz the properties

When a fuzzer is available in the environment (Echidna, Foundry fuzz, Medusa), run property-based fuzzing against the Stage 1 properties and record the tool, campaign duration, corpus size, and every violation found. With no fuzzer available, mark the stage `unavailable: no fuzzer in environment` and compensate inside the stage's scope: stress-test the edge cases by hand against the identified properties, and document what the manual pass cannot cover.

## Stage 5: prepare the deployment

Read the deployment scripts and configuration for hardcoded addresses, missing constructor arguments, upgradeable-proxy initialization gaps, gas-limit assumptions, and network-specific parameters. Every named risk gets an evidence-backed disposition, and the report states whether it judged a real target or fell back to generic mainnet assumptions.

## Call the run honestly

Give each stage a truthful status (completed, unavailable-with-compensating-analysis, or blocked) along with its artifact count and unresolved-risk count. The overall status follows one precedence: `blocked` if any stage could neither proceed nor compensate, `passed-with-unresolved` if any stage carries unresolved risks, `passed` otherwise. A stage with zero findings is a valid completed result recorded as zero; never re-run it with a widened scope to hunt for more. Never mark a skipped or blocked stage completed. Keep every completed stage's artifacts even when later stages fail. A stage that loops without settling, such as fuzzing finding and fixing the same property repeatedly, stops after three iterations: record the oscillation and mark the stage `non-converged`. A stage whose tool is missing is marked `unavailable`, compensated within its own scope with its coverage limit documented, and the workflow continues.

Return the consolidated Markdown status report first, then the documented properties, generated tests and raw tool outputs, manual-review notes, deployment checks, and visualizations; keep stages 1 to 5 in order and findings ordered by severity. Report each stage's reviewer isolation fields (`parent-turn`, `host-instructions`) and any `not run` stage.
