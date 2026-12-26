# Brocard triage for reports, CVEs, and bounty submissions

Evaluate whether a vulnerability report, CVE, bug-bounty submission, or unanchored automated alert deserves deep verification using only the technical evidence supplied. Work read-only: no file, VCS, credential, paid, published, deployed, or remote change. Output is chat text only.

## Required inputs

- Report text, CVE identifier, bug-bounty submission, or automated scanner finding (required).
- Component, service, library, or commit under evaluation (required unless inferrable from the report).
- Authorized attack surface or bounty scope rules (optional; when absent, the scope brocard returns `NEEDS-MORE-INFO`).

Extract the affected component, vulnerability class, claimed impact, attack prerequisites, and cited evidence (proof of concept, logs, screenshots, code references). If the report lacks an identifiable component, vulnerability class, and technical claim, stop and return `NEEDS-MORE-INFO` naming each missing field. Never evaluate brocards against absent evidence.

## Running the seven brocards in order

Evaluate each brocard in order. Stop at the first brocard that returns `DISMISS`; run later ones only when no earlier brocard returned `DISMISS`. When no scope definition exists, mark the scope brocard `NEEDS-MORE-INFO` and continue with the rest. When a brocard depends on external systems, private databases, or unseen context, mark it `NEEDS-MORE-INFO`, note the unavailable evidence, and never invent missing facts.

| Brocard | Question | Verdict rule |
|---|---|---|
| Deployed component | Is the affected component present in a deployed or shippable artifact (production, staging, release candidate, or distributable)? | `DISMISS` when it exists nowhere shippable; unshipped code has no security impact. |
| Already known | Is this already tracked, patched, or publicly disclosed with a fix in the current version? | `DISMISS` when it duplicates a known issue with an available remediation. |
| Privileged prerequisite | Does exploitation need access the attacker model does not grant (root, admin, physical access, internal network position, or unobtainable credentials)? | `DISMISS` when the prerequisite exceeds the defined attacker model. |
| Meaningful impact | Does the claimed impact cause a real security consequence (code execution, data exfiltration, privilege escalation, production-path denial of service, authentication bypass)? | `DISMISS` when the impact is informational, a best-practice deviation with no exploit path, or unsubstantiated theory. |
| Practical exploitability | Is exploitation feasible under realistic conditions (default configuration, standard deployment, typical user interaction, reachable network path)? | `DISMISS` when it requires an improbable configuration, contrived event sequence, or conditions absent in practice. |
| Sufficient evidence | Does the report carry enough to evaluate (proof of concept, reproduction steps, code trace, crash log, concrete observation)? | `NEEDS-MORE-INFO` when impact is asserted without assessable evidence; never returns `DISMISS`. |
| In scope | Does the finding sit inside the bounty program, assessment boundary, or defined perimeter? | `DISMISS` when explicitly out of scope; `NEEDS-MORE-INFO` when no scope definition exists. |

Where verdicts conflict, `DISMISS` takes precedence over `NEEDS-MORE-INFO`, which takes precedence over `ACCEPT`. The documented reason is the first `DISMISS` in evaluation order.

## Overall disposition and handoff

- Any `DISMISS`: overall `DISMISS`, citing the first `DISMISS` verdict and rationale, and stating why no further action is needed.
- No `DISMISS` and no `NEEDS-MORE-INFO`: overall `ACCEPT`, attaching a complete deep-verification brief (claim, affected boundary, evidence, missing proof, required verification result) directly without calling another skill.
- No `DISMISS` with at least one `NEEDS-MORE-INFO`: overall `NEEDS-MORE-INFO`, listing each missing piece of evidence or context and what the reporter must provide.

Hand back a markdown table of brocard, verdict, and rationale, followed by the overall disposition, a one-sentence rationale, the missing evidence list (or "None"), and the explicit next step.
