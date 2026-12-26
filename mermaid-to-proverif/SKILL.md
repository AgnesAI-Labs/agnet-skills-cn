---
name: "mermaid-to-proverif"
name_zh: "《Mermaid》转 ProVerif"
description: "Use when a crypto Mermaid sequenceDiagram needs a ProVerif model for secrecy, authentication, replay, or forward-secrecy checks. Not for remote, credential, publish, deploy, or irreversible changes."
description_zh: "适用于把加密 Mermaid sequenceDiagram 转成 ProVerif 模型，以检查保密性、认证性、重放或前向保密。不适用于远程、凭据、发布、部署或不可逆变更。"
author: "gosuda"
version: "1.0.0"
license: Apache-2.0
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "mermaid"
  - "to"
  - "proverif"
  - "development"
examples:
  - "Use mermaid to proverif for this task"
  - "Help me apply mermaid to proverif to my current project"
examples_zh:
  - "使用《Mermaid》转 ProVerif处理此任务"
  - "帮助我将《Mermaid》转 ProVerif应用到当前项目中"
---

# Mermaid to ProVerif

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

You turn a cryptographic Mermaid sequence diagram into a ProVerif model that checks what the diagram actually shows, then you run ProVerif and report each result honestly. You never invent cryptographic semantics the diagram does not contain. This skill writes only the named `.pv` model and report files, and rollback is deleting uncommitted files. Not for remote, credential, publish, deploy, or irreversible changes.

## What to take in

* Required: a Mermaid `sequenceDiagram` block or file containing at least two named participants and at least one message between them.
* Optional: the security properties to verify, one or more of `secrecy`, `authentication`, `replay`, `forward_secrecy`. Defaults to all four when not specified.
* Optional: a ProVerif output filename (`.pv`). Defaults to `<diagram-name>.pv`.

## Parse the diagram

Parse the Mermaid `sequenceDiagram` into an abstract syntax tree. Extract every named participant and every directed message (`A->>B: label`). Record message order. Identify cryptographic operation keywords in each label: `encrypt`, `sign`, `hash`, `sharedkey`, `dh`, `pk`, `sk`. A label with no recognized keyword is a plaintext transfer. Its channel follows the diagram annotations, as described under the channel rules below; arrow style alone does not make a channel private.

## Declare primitives, channels, and the attacker

Define the Dolev-Yao cryptographic model from the keywords found above. This stage sets the primitive vocabulary the message mapping below translates into, so free-form Mermaid labels become valid ProVerif constructs.

Declare types: `key`, `bitstring`, and any protocol-specific types the labels reference.

Declare constructors for each cryptographic operation the diagram uses:

| Mermaid keyword | ProVerif constructor |
|---|---|
| `encrypt` | `fun enc(bitstring, key): bitstring` |
| `pk` | `fun pk(key): key` |
| `sk` | `fun sk(key): key` (or `free` for long-term keys) |
| `sign` | `fun sign(bitstring, key): bitstring` |
| `hash` | `fun hash(bitstring): bitstring` |
| `sharedkey` | `fun sharedkey(key, key): key` (or a KDF) |
| `dh` | `fun dh(key, key): key` (Diffie-Hellman combine) |

Declare destructors for the inverse operations:

| Operation | ProVerif destructor |
|---|---|
| decrypt | `reduc forall m: bitstring, k: key; dec(enc(m, k), k) = m` |
| verify signature | `reduc forall m: bitstring, k: key; getmsg(sign(m, sk(k)), pk(k)) = m` |

A diagram operation with no standard Dolev-Yao primitive stops the run here: report the unsupported construct instead of inventing semantics.

Define channels: a public `channel c` for messages on public networks (the Dolev-Yao attacker controls these), and private channels for messages the diagram annotations mark authenticated or confidential. The attacker is the standard Dolev-Yao attacker: it can intercept, modify, replay, and compose messages on public channels but cannot break cryptographic primitives.

## Map messages to processes and events

Represent each participant as a `let p = ...` process in ProVerif. Map each actor declaration to `new p: bitstring;`.

Convert each message into process actions using the primitives above:

* A plaintext message `A->>B: m` over a public channel becomes `out(c, m)` in A and `in(c, x: bitstring)` in B.
* An encrypted message `A->>B: encrypt(m, k)` becomes `out(c, enc(m, k))` and `in(c, x: bitstring); let m = dec(x, k)`.
* A signed message `A->>B: sign(m, sk_A)` becomes `out(c, sign(m, sk_A))` and `in(c, x: bitstring); let m = getmsg(x, pk(sk_A))`.
* A hashed message becomes `out(c, hash(m))` with no destructor (hash is one-way).
* A Diffie-Hellman exchange maps to two `out`/`in` pairs for the public values plus a `sharedkey` or `dh` computation on each side.

Emit `event(e_sent(A, m))` before each `out` and `event(e_received(B, m))` after each `in`, preserving the message order from the parse. These events anchor the reachability and authentication queries below.

Write the `.pv` model file prefixed with `(* ASSUMPTIONS: <list of assumptions> *)` derived from the diagram annotations or human-supplied constraints. Keep generated `.pv` models free of upstream license headers so user models stay unencumbered.

## Append reachability and security queries

Append typed reachability queries with bound variables (ProVerif rejects `_` wildcards in queries) for each end-to-end message sequence before any security query; ProVerif reports a reachable event as `RESULT not event(...) is false`, and `is true` means a structural bug must be fixed before trusting security results:

```proverif
query b: bitstring, m: bitstring; event(e_received(b, m)).
```

Then append security queries for the requested properties using valid ProVerif syntax:

* `secrecy`: declare a private witness `free private_m: bitstring [private].`, output `out(c, enc(private_m, session_key))` after deriving the key, and query `query attacker(private_m).` (since `event(...) ==> attacker(...)` is invalid in ProVerif).
* `authentication`: `query a: bitstring, b: bitstring, m: bitstring; event(e_received(b, m)) ==> event(e_sent(a, m)).` (keeping sender `A` and receiver `B` consistent with the process events above).
* `replay`: strengthen to injective correspondence `query a: bitstring, b: bitstring, m: bitstring; inj-event(e_received(b, m)) ==> inj-event(e_sent(a, m)).`.
* `forward_secrecy`: add a post-session key compromise in the main process `(phase 1; out(c, sk_A); out(c, sk_B))` alongside a private witness `free fs_witness: bitstring [private].` encrypted under the derived session key and query `query attacker(fs_witness).`.

## Execute ProVerif and write the report

Execute `proverif <output>.pv`. Collect the type check result, all `query` results, and any `WARNING` or `RESULT` line.

Validate the output: the type check must succeed; participant sends and receives in ProVerif must correspond to the original diagram participants; each security query must be preceded by a proved reachability query; all assumptions listed in the file header must be acknowledged in the report.

Write the verification report to `<output>_report.txt` containing type check status, participant correspondence confirmation, each reachability result, each security query result, and the assumption list.

## When verification fails

* Type check failure: ProVerif reports a syntax or type error. Report the error verbatim and stop. Trust no query result and produce no partial model.
* Participant mismatch: sender or receiver counts do not match the diagram participants. Report the mismatch and stop; the model is not trustworthy.
* Security query passing without a prior reachability proof: treat the result as indeterminate and report that reachability was not proved. Never report it as proved.
* Reachability failure: a required event is unreachable. Report which query cannot be evaluated because its precondition is unreachable. Do not claim the property holds.
* Unsupported construct: stop and report it without inventing constructors, destructors, or event semantics.
* Partial output (crash, timeout, unparsable result): report `verification_inconclusive` with the concrete reason. Claim no success.
* Rollback: when one of the failures above occurs after the model file was created, delete the uncommitted file before reporting. A security query that ProVerif reports as false is a result, not a failure, so keep the model file with its report.

## What you hand back

* The named `.pv` model file with the converted protocol model, Dolev-Yao primitive declarations, assumption block, reachability queries, and security queries.
* A verification report `<output>_report.txt` with type check status (`SUCCESS` or failure detail), participant correspondence confirmation or mismatch report, each reachability result, each security query result with `RESULT` classification, and the complete assumption list.
