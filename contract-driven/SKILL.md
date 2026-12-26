---
name: "contract-driven"
name_zh: "契约驱动开发"
description: "Use when crossing a public API boundary, guarding complex invariants, or hardening untrusted input or integration seams. Not for remote or irreversible changes."
description_zh: "适用于跨越公共 API 边界、守护复杂不变量，或加固不可信输入与集成接缝时。不适用于远程或不可逆变更。"
author: "gosuda"
version: "1.0.0"
license: Apache-2.0
category: business
category_name: "Business Operations"
category_name_zh: "商业运营"
tags:
  - "contract"
  - "driven"
  - "business"
examples:
  - "Use contract driven for this task"
  - "Help me apply contract driven to my current project"
examples_zh:
  - "使用契约驱动开发处理此任务"
  - "帮助我将契约驱动开发应用到当前项目中"
---

# Contract-driven

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

Put explicit, testable guarantees at the boundary where two pieces of code meet, so bad input and bad state fail loudly at the edge instead of corrupting the interior. Use this whenever you cross a public API boundary, guard a complex invariant, or harden untrusted input and integration seams. It does not cover remote or irreversible changes: everything you write is local types, assertions, validators, and tests at the boundary, and rollback is deleting the added code or reverting the boundary change.

## What you need before you start

You need the requirements or specification for the operation being contracted, and the target source file or module holding the boundary, invariant, or untrusted seam. Existing tests that must keep passing come along when there are any. If a requirement you need is missing, stop and report it; never invent contracts or widen scope to fill the gap.

## Name boundary contracts before coding

Extract PRE, POST, and INV conditions from the requirements where cross-module boundaries, public APIs, or non-obvious invariants depend on them. Assign IDs plus one-line descriptions (for example PRE-1: amount > 0, POST-1: balance == old(balance) - amount, INV-1: balance >= 0) only when downstream specs, tests, or callers need stable trace handles; omit ID ceremony for local or self-evident checks. Never introduce extra indirection or change production shapes merely to match a contract template, and drop any contract that merely restates the implementation (ensures(result == x - y) on a subtract function is contract fatigue, not a guarantee). Language-specific annotation shapes live in `references/examples.md`, and the library or idiom to express them in each stack lives in `references/libraries.md`.

## Enforce each contract at the strongest layer that can hold it

Prefer static over runtime. Size, alignment, null and type safety, and exhaustiveness belong in the static type system or static_assert; expensive O(n)+ properties belong in test assertions; internal invariants belong in debug-only checks; public API input, and always external or untrusted input, gets active runtime guards. If a property can be verified statically, do not add a runtime contract for it. Concentrate guards at system boundaries (CLI, config, network, external APIs); trust internal types inside and keep business logic in pure functions that a thin shell calls. Every runtime contract other than those debug-only checks must run in the shipped build: never ship one compiled out or disabled. Never disable any contract, including a debug-only check, to make a build pass.

When the surface is an HTTP API that returns errors, use one error shape everywhere: a machine-readable code, a human-readable message, and optional details. Map invalid client data to 400, unauthenticated to 401, unauthorized to 403, a missing resource to 404, conflict or version mismatch to 409, semantically invalid input to 422, and server failure to 500 with no internal detail. Never mix throwing, null returns, and error envelopes on one surface.

Distinguish HTTP protocol semantics from application policy (RFC 9110 sections 15.3.2 and 15.3.5 and RFC 9457 section 3.1.2, checked 2026-12-18): a 201 succeeds when creation succeeded and the resource is identified by the target URI or a Location header; a missing Location alone does not fail it; a 204 must carry no content; an optional problem-details `status` member, when emitted, must match the actual response status, and omitting it is valid. Test the origin directly and do not infer an origin mismatch from intermediary-altered status.

## If the enforcement point moves, re-cover every entry

Relocating a guard or narrowing an adapter re-opens the boundary, so treat the move as the risky part:

- Entry re-enumeration: list every entry that reached the protected region through the old point, including callbacks, retries, forks, resume and replay paths, and test entries; record coverage or a justified exemption for each and exercise newly covered entries directly.
- Adapter argument narrowing: inventory every source field and state whether it is carried, explicitly refused, or genuinely irrelevant; a handwritten list is not automatic coverage for future fields.
- Earlier-moved validation: preserve applicability conditions, observable check order, and the established error contract, and leave a check at the later boundary when the required early state is unavailable there.
- Registry keys and path representations: use one explicit identity contract across registration, lookup, move, deletion, and busy checks, preserving public representations unless their change is authorized.
- Windows paths: distinguish operational namespace paths from comparison representations and settle drive, UNC, symlink, case, and filesystem-identity semantics before normalizing; never use naive prefix containment or universal lowercasing.
- Provider or model migrations: keep stable identifiers, display labels, credential scope, and actual request fields separate, tracing rejected fields through the current schema and request builder and proving the intended request difference offline before proposing any live call.
- Authority limit: none of this authorizes credential changes, retries, uploads, or paid services.

## Prove the boundary two ways

First, the code must compile: run the type checker, static analysis, and build with all contracts in place, and fix the contract or the implementation when they fail; static contracts are proven here. Second, prove runtime guards and test-checked invariants with boundary, security, protocol, or integration violation tests that cover distinct plausible faults at the real owner or cross-module seam and fail explicitly on bad input or bad state, rather than writing one mechanical test per clause or inventing test-only production seams. A violation test that does not fire means the contract is not enforced at the chosen layer: re-select the layer or strengthen the check, never delete the test to get green.

## Guard paid operations and stateful artifacts

Freeze the plan before any paid generation and record a pending hash for each billed request before sending it. Require explicit scope and budget for paid calls and separate approval for publication. After an ambiguous submission, reconcile pending state before anything else; never retry it automatically. Install validated output atomically and only then mark it complete with its hash. Any guard you add needs a negative control: with the check removed, or on an isolated faulty variant, the intended bad state must be rejected by the named check, while the untouched control still passes.

For a checkpoint or engine image (such as RocksDB), a digest over only the data files does not protect it: a changed manifest, pointer or write-ahead log can alter recovered data. Record the relative path, byte length and SHA-256 of every file, including `CURRENT`, `MANIFEST-*`, `OPTIONS-*`, `IDENTITY`, SST files and numbered `*.log`; exclude only `LOCK`, `LOG` and `LOG.old*`. Keep the digest manifest outside the image and protect it independently. Verify the immutable snapshot before the engine opens it, reject a changed or missing file and any unexpected file with a typed error, and require recovery from a trusted source. A failed check never authorizes deleting or replacing stored data. Open a private full copy or a verified copy-on-write clone of the same bytes (not a writable hard link), verify the copy before opening it, and re-verify the original after recovery rolls a manifest or replays a log. Use the same inventory and digest rules for every writer, including offline converters.

## What you leave behind

Local code with each needed contract enforced at its strongest verification layer and active at runtime where required, selective boundary violation tests covering distinct plausible faults at the real owner or cross-module seam, and explicit boundary failures on invalid input or state.

## Reach for more only when

| File | Load when |
|---|---|
| `references/examples.md` | Writing language-specific PRE, POST, and INV annotations or runtime assertions |
| `references/libraries.md` | Choosing a contract enforcement library or idiom for a target language |
