---
name: "yara-rule-authoring"
name_zh: "《YARA》规则编写"
description: "Use when writing, reviewing, optimizing, validating, or migrating YARA or YARA-X malware-detection rules, including CRX or DEX rules. Not for network IDS or memory-forensics rules."
description_zh: "适用于编写、审查、优化、验证或迁移 YARA/YARA-X 恶意软件检测规则，包括 CRX 或 DEX 规则。不适用于网络 IDS 或内存取证规则。"
author: "gosuda"
version: "1.0.0"
license: Apache-2.0
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "yara"
  - "rule"
  - "authoring"
  - "development"
examples:
  - "Use yara rule authoring for this task"
  - "Help me apply yara rule authoring to my current project"
examples_zh:
  - "使用《YARA》规则编写处理此任务"
  - "帮助我将《YARA》规则编写应用到当前项目中"
---

# YARA-X rule authoring

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

You write malware detection rules that match their family, stay silent on clean files, and scan fast. Static analysis needing disassembly, dynamic sandbox analysis, network IDS rules, memory forensics, and plain hash list detection stay out of scope.

Only the rule files change on disk. Everything else (sample scans, goodware scans, lint, atom analysis) reads the rule and corpus without altering them. Credential access, publishing, and deployment stay out of bounds. Report syntax, style, atom, match, timing, and skipped validation results as separate signals, never as one verdict.

What you need before starting:

- Rule source or specification (required): an existing rule to review, optimize, or migrate, samples to write against, or IOC and threat intel to convert.
- Positive sample corpus: files the rule must match. Optional to start, required before the rule counts as done.
- Goodware corpus: clean files proving zero false positives. Same status as above.
- Target platform (optional, defaults to Windows PE): macOS Mach-O, JavaScript/npm, Chrome extension, Android DEX, or Office document.

## Picking the target and pulling candidate strings

Name the malware family and platform, then assemble several variants. Single sample rules stay brittle, so gather more variants when they exist. Packed samples (entropy above 7.0, few readable strings, known packer) call for rules against the unpacked payload or the packer itself, never the packed layer. Extract candidates with yarGen (`yarGen.py -m samples/ --excludegood`) or FLOSS (`floss sample.exe` for obfuscated or stack strings). Most of that output gets discarded in the next pass, so expect roughly four fifths to fail. This step is done when the family, platform, and sample set are fixed and candidates are extracted from every available sample.

Test every candidate and reject it on the first failure:

| Test | Why it fails | Do instead |
|---|---|---|
| Under 4 bytes | No atom generated | Find a longer string |
| Repeated bytes (0000, 9090) | Weak atom | Add surrounding context |
| Common API name (VirtualAlloc, CreateRemoteThread) | Every packer and installer calls it | Hex pattern of the call site plus a unique marker |
| Appears in Windows system files | Guaranteed false positives | Find something family specific |
| Common path (C:\Windows\, cmd.exe) | Ubiquitous | Find malware specific paths |
| Appears in other malware families | Not identifying this family | Combine with a family specific marker |

Choose string types from confirmed evidence. Exact ASCII or Unicode text suits known strings (`ascii wide` only with confirmed encoding evidence). Fixed byte sequences suit hex. Variable bytes suit hex wildcards (`??`). Structured patterns like URLs and paths suit bounded regex. Unknown encodings suit the XOR modifier. Never use `nocase` or `wide` speculatively: `nocase` doubles atom generation and `wide` doubles string matching. Fixed bytes belong in hex rather than regex. Rank survivors by value: mutex names rank gold, C2 paths silver, error messages bronze. Stack strings run almost always unique. Needing more than 6 strings signals over fitting. This step is done when every candidate passed all tests or was rejected with its reason, and the survivors are ranked.

## Writing the rule for speed and precision

Name rules `{CATEGORY}_{PLATFORM}_{FAMILY}_{VARIANT}_{DATE}` (example: `MAL_Win_Emotet_Loader_Jan25`). Categories: `MAL_`, `HKTL_`, `WEBSHELL_`, `EXPL_`, `SUSP_`, `GEN_`. Platforms: `Win_`, `Lnx_`, `Mac_`, `Android_`, `CRX_`. Every rule carries `description` (starting with "Detects"), `author`, `reference`, and `date`.

Order the condition so cheap tests short circuit first: `filesize <` (instant), magic bytes (nearly instant), strings (cheap), modules (expensive). Conditions longer than 5 lines split into multiple rules.

Magic byte checks demand attention to endianness. `uintNN()` reads little endian, so write the constant bytes reversed or switch to `uintNNbe()` in file order. A ZIP or OOXML file opens with bytes `50 4B 03 04`, so `uint32(0) == 0x04034B50` matches while `uint32(0) == 0x504B0304` compiles and never fires. A Mach-O universal binary on disk reads `CA FE BA BE`, so `uint32(0) == 0xCAFEBABE` stays dead and `uint32be(0) == 0xCAFEBABE` works. Confirm each magic byte check with `yr scan` against one known good sample.

| Platform | Magic bytes | Prefer | Avoid |
|---|---|---|---|
| Windows PE | `uint16(0) == 0x5A4D` | Mutex names, PDB paths | API names, Windows paths |
| macOS Mach-O | `uint32(0) == 0xFEEDFACF` (64-bit), `uint32be(0) == 0xCAFEBABE` (universal) | Keylogger artifacts (CGEventTapCreate), persistence paths (~/Library/LaunchAgents), credential theft (security find-generic-password) | Common Obj-C methods |
| JavaScript | (none) | Obfuscator signatures (_0x, eval+atob), Ethereum function selectors ({ a9 05 9c bb }), specific C2 domains | require, fetch, axios, Buffer, crypto, process.env alone |
| npm packages | (none) | Suspicious package names, exfil URLs, postinstall hooks | postinstall, dependencies alone |
| Chrome extensions | Use `crx` module | Permission abuse, manifest anomalies | Common Chrome APIs |
| Android apps | Use `dex` module | Obfuscated classes, suspicious permissions, DexClassLoader reflection | Standard DEX structure |
| Office docs | `uint32(0) == 0x04034B50` | Macro auto-exec, encoded payloads | VBA keywords |

Group strings by confidence for graduated requirements. Prefix groups such as `$a*` for library indicators, `$b*` for behavioral, `$c*` for C2 let the condition require evidence from several categories (`any of ($a*) and any of ($b*)`). Reserve `any of them` for strings each individually unique to the malware. Reserve `all of them` for strings that are common alone but suspicious combined.

Reach for modules only when byte checks fall short. `uint16` and `uint32` cover magic bytes and simple offsets with no module overhead. The PE module covers imphash, rich header, authenticode, and section names. The `crx` module covers extension permissions. The `lnk` module covers LNK target paths. When `uint32()` answers the question, skip the module.

Bound every expensive construct:

- Anchor each regex to a 4+ byte literal prefix. Unanchored regex evaluates at every file offset.
- Bound each quantifier: `.{0,30}`, never `.*`.
- Bound loops by filesize: `filesize < 100KB and for all i in (1..#a) : ...`. Bare `#a` can reach thousands.
- Prefer hex over regex where bytes stay fixed.

Version gated syntax stays available by version: `$helper = "pattern" private` matches without appearing in output (v1.3.0+); `// suppress: slow_pattern` silences one warning inline (v1.4.0+); `filesize < 10_000_000` numeric underscore syntax (v1.5.0+); `$_unused` suppresses unused string warnings. The rule is done when naming, metadata, the short circuiting condition, correct endianness, confidence grouping, and bounded performance all hold.

Reviewing an existing rule, migrating from legacy YARA, CRX module rules, DEX module rules, structural pivots when strings fail, and rationalizations to reject live in `references/branches.md` and apply on those branches only.

## Validating syntax, format, atoms, and corpora

Run the checks in this order:

```
yr check rule.yar
yr fmt --check rule.yar
```

Fix every error at its reported line (`yr fmt -w rule.yar` applies formatting fixes). Treat `yr check --relaxed-re-syntax` as a diagnostic: fix the regex, then verify clean without relaxed mode. Both commands pass before moving on.

Audit every string and condition line by hand against the atom, bounding, and ordering criteria above:

- Reject any string under 4 bytes, repeated-byte sequences (`0000`, `9090`), speculative `nocase` or `wide`, or standalone common API names and Windows system paths.
- Confirm every regex is anchored to a 4+ byte literal prefix with bounded quantifiers (`.{0,30}`, never `.*`), fixed byte patterns use hex instead of regex, and loops over `#a` carry a `filesize <` bound.
- Confirm cheap checks short-circuit first (`filesize <`, endianness-verified magic bytes, grouped strings, modules last) in under 5 lines, and judge whether the strings identify this specific family rather than generic code.

Move on once `yr check`, `yr fmt --check`, and the manual atom and structure review all pass.

```
time yr scan -s rule.yar corpus/
```

Match all target samples. Coverage under 50% of known variants runs too narrow. Then scan the goodware corpus with zero matches required. One or two goodware hits mean investigate and tighten. Three to five mean find different indicators. Six or more mean start over. The corpus step is done when the rule matches every target sample and zero goodware, or the gap is reported with its cause.

Close by reporting each category on its own: syntax and format pass or fail with line numbers; manual lint and atom quality findings per string; positive sample match count and timing; goodware match count; validations skipped plus the reason. Partial results stay partial: report performed and unperformed validations separately. The run is done when every category above is reported on its own.

| Failure | Detection | Recovery |
|---|---|---|
| Syntax error | `yr check` reports line and message | Fix at the reported line; re-run until clean |
| Format inconsistency | `yr fmt --check` reports deviation | Run `yr fmt -w` |
| Lint or structure defect | Manual audit finds unanchored regex, unbounded quantifier, unguarded loop, or expensive terms before cheap ones | Anchor regex to 4+ bytes, bound quantifiers, add `filesize` guard, reorder cheap checks first; re-run `yr check` |
| Atom weakness | Manual string audit flags under-4-byte strings, repeated bytes, speculative `nocase`/`wide`, or common API/system strings | Replace, lengthen, or add family-specific context to flagged strings; re-check against goodware |
| False positive on goodware | `yr scan` matches a clean file | 1-2: investigate and tighten or add an exclusion. 3-5: find different indicators. 6+: restart with different strings. |
| Too narrow | Under 50% of known variants match | Broaden the condition or add variant strings; re-validate against goodware |
| Performance regression | `time yr scan` shows excessive time | Anchor regex to a 4+ byte literal; bound all quantifiers; prefer hex; add a filesize guard to loops |
| Wrong endianness | Magic byte check compiles but matches zero known good samples | Switch between `uintNN()` and `uintNNbe()`; verify with `yr scan` against one known good sample |
| Packed sample | Entropy above 7.0, few readable strings | Target the unpacked payload or the packer itself |
| Validation not performed | Tool or corpus unavailable | Name exactly what was skipped and why; never present it as clean |

What you hand back: the new or modified YARA-X rule file on disk with proper naming, metadata, short circuiting condition, and bounded performant patterns; a validation report with the separated signals above; and when migrating, a migration report naming legacy issues, fixes, and post fix verification without relaxed mode.
