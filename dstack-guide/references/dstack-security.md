# DStack Security

DStack workflows for security review, vulnerability triage, and defensive implementation. Install it with `claude plugin install dstack-security@dstack` in Claude Code or `codex plugin add dstack-security@dstack` in Codex; Claude Code invokes its skills as `/dstack-security:<slug>`. Read a skill's SKILL.md before you recommend it.

## Routes

- Start from core `/skill:security-review` for a diff or a component; define, resolve, or staleness-check repository `SECURITY_MODEL.md` policies with `/skill:security-model`.
- One concrete finding, report, CVE, or bounty submission: `/skill:triage-security-finding`; a named allegation that needs a verdict: `/skill:security-finding-verification`, which returns `inconclusive` when evidence is missing.
- Analysis: `/skill:codeql-security-analysis`, `/skill:project-findings-onto-graph` (its graph mode needs Trailmark installed), `/skill:function-audit-context-analyzer` (user only). Fuzzing campaigns, harnesses, dictionaries, and obstacle bypasses: `/skill:fuzzing`. By domain: `/skill:c-security-review` (user only) (verifies findings and coverage evidence at hand-back), `/skill:zeroize-audit`, `/skill:vector-forge` (turns existing Wycheproof JSON vectors into new ones that catch surviving mutants), `/skill:mermaid-to-proverif` (user only), `/skill:supply-chain-risk-auditor` (user only), `/skill:yara-rule-authoring` (user only).
- Smart contracts: `/skill:smart-contract-guidelines-advisor`, `/skill:smart-contract-secure-workflow` for one combined property, test, manual-review, fuzzing, and deployment-readiness pass, `/skill:blockchain-vulnerability-scanner` (user only) (verifies findings and coverage evidence at hand-back), `/skill:token-integration-analyzer` (user only).
