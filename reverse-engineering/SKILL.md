---
name: "reverse-engineering"
name_zh: "二进制逆向分析"
description: "Use when triaging an unknown binary, decompiling with Ghidra, scripting radare2, or diffing two builds for patched functions. Not for ELF structure basics: use elf-inspection."
description_zh: "适用于分诊未知二进制、用 Ghidra 反编译、编写 radare2 脚本，或对比两个构建版本中的补丁函数。不适用于 ELF 基础结构（用 elf-inspection）。"
author: "gosuda"
version: "1.0.0"
license: Apache-2.0
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "reverse"
  - "engineering"
  - "development"
examples:
  - "Use reverse engineering for this task"
  - "Help me apply reverse engineering to my current project"
examples_zh:
  - "使用二进制逆向分析处理此任务"
  - "帮助我将二进制逆向分析应用到当前项目中"
---

# Reverse engineering

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

Use this when someone must understand a binary without source: triage an unknown file, recover logic with a decompiler, script an analysis, identify C++ patterns or the entry point in a stripped binary, patch a copy, or find which functions changed between two builds. Work on a copy in a scratch directory named in the report, never on the original in place. Untrusted binaries belong in an isolated lab machine or VM, never on a workstation with credentials. There is no remote mutation. Each question is answered with tool output as evidence: the file type, the protections, the decompiled region or disassembly, and for diffs the list of changed functions.

Bring the binary path and the question (file identity, a function's logic, a patch location, or a between-builds comparison). The toolchain is gathered as needed: `file`, `strings`, `readelf`, `objdump`, `checksec`, Ghidra, radare2 6.2 (the flags below were confirmed on 6.2.0).

## Triage before opening a disassembler

Identify the format, protections, and readable content first:

```bash
file suspicious_binary
strings -n 8 suspicious_binary | head -50
strings -el suspicious_binary | head -20
xxd suspicious_binary | head -20
readelf -h suspicious_binary
nm -D suspicious_binary | head
checksec --file=suspicious_binary
```

| Output | Meaning |
|---|---|
| `file` fields | Architecture, static or dynamic, stripped or not |
| `strings` | URLs, paths, error messages, key material |
| `readelf -s` | Symbol table, when not stripped |
| `checksec` | RELRO, stack canary, NX, PIE, RPATH |

Record the architecture, stripped state, and protections before moving on.

## Read it in Ghidra for full understanding

Analyze headlessly, then read the decompiler. A custom script needs `-scriptPath`; `-import` adds new files while `-process` runs against a file already in the project:

```bash
analyzeHeadless /tmp/ghidra_projects MyProject -import suspicious_binary
analyzeHeadless /tmp/ghidra_projects MyProject -process suspicious_binary \
  -scriptPath /tmp/scripts -postScript ListLargeFunctions.java
```

In the GUI the order is: let auto-analysis finish, press `F` to define a function at a missed entry, open the decompiler for C-like output, rename with `L`, and search cross-references with `Ctrl+Shift+F`. A script lists the functions worth reading first:

```java
import ghidra.program.model.listing.*;
FunctionManager fm = currentProgram.getFunctionManager();
for (Function f : fm.getFunctions(true)) {
    if (f.getBody().getNumAddresses() > 100)
        println(f.getName() + " @ " + f.getEntryPoint());
}
```

Script Ghidra with Jython (Python 2.7 syntax) or native PyGhidra 3.2.0 (use Ghidra 12.2 or later, because earlier releases have a critical advisory, GHSA-pjx5-3v6w-px6v; it requires JDK 25 and CPython 3 via JPype >=1.5.2, except 1.6.0 and 1.7.0). For GUI sessions with an in-process CPython 3 console and script manager bound to `currentProgram`, launch Ghidra via `support/pyghidraRun` (`pyghidraRun.bat` on Windows). For headless automation, initialize via `pyghidra.start()` (or `pyghidra <binary> <script.py>` CLI). Because PyGhidra runs in-process via JNI/JPype, it cannot attach to an arbitrary already-running GUI process. Never silently restart or terminate an active Ghidra instance to attach (doing so loses in-flight analyst work); treat an actual need to attach to an already-running external GUI as a reported capability gap. If legacy `ghidra-bridge` (v1.0.0, Jan 2023, failing maintenance policy) is discussed for legacy setups, heed its security warning: it exposes an unauthenticated, unencrypted TCP socket (default port 48884) granting arbitrary remote code execution in Ghidra's JVM and interception; never start or expose it automatically. The target function is done when it is decompiled and renamed identifiers record the analyst's reading.

## Script it in radare2 for terminal work

Open writable only when patching, with `r2 -w`:

```
[0x00001000]> aaa          # analyze all (imports, entry, symbols, calls)
[0x00001000]> afl          # list functions
[0x00001000]> s main; pdf  # seek to main, disassemble it
[0x00001000]> iz           # strings in data sections with xrefs
[0x00001000]> VV           # visual graph mode
```

```bash
r2 -qc 'aaa; afl' suspicious_binary
r2 -i analysis.r2 suspicious_binary
```

Patching writes to the opened copy:

```
[0x00001000]> wx 9090 @ 0x401234   # write two NOPs at the address
[0x00001000]> wt patched_binary    # write the modified copy out
```

The question is done when it is answered from `pdf`/graph output, or the patched copy is written out under the scratch directory.

## C++ patterns, stripped binaries, firmware, and diffs

Read C++ binaries through their patterns. A virtual call loads the vtable pointer from the object and calls through a slot (`mov rax, [rdi]` then `call [rax+0x10]`); constructors store the vtable address first; templates appear as mangled `_Z` names with duplicated logic per type; `std::string` shows either an inline buffer or a heap pointer at offset 0. Demangle with `c++filt _ZN4Math3addEii`. Each virtual call target in the region is resolved to a vtable slot.

For a stripped binary, find `main` through the C runtime: `readelf -s binary | grep -E 'main|__libc_start_main'`, or `afl~entry` in radare2 and follow the argument passed as the first function pointer. Then anchor on string cross-references to error handlers and on `syscall` instructions for the binary's real behavior. FLIRT-style library signatures in Ghidra or Binary Ninja label the libc functions so only application code remains unknown. Done when `main` and the string-referenced handlers are identified.

For firmware, extract before analysis: `binwalk -e firmware.bin`, then open the extracted ELF for its architecture in Ghidra with the matching language (ARM versus Thumb matters; a wrong choice decodes garbage). For packed executables, unpack first (`upx -d` for UPX) and analyze the unpacked copy. Done when the extracted executable parses as the architecture stated in its header.

For a between-builds comparison, diff at the function level: `sha256sum` both files to confirm they differ, then `diff <(objdump -d v1) <(objdump -d v2)` to list changed functions, or use Diaphora or BinDiff for matched-function diffing. The changed functions are the patch; read those first when hunting a fixed vulnerability. Done when the changed function list is reported with the differing disassembly quoted.

## Cautions from hard cases

When stripped-binary analysis produces implausibly large functions or sparse discovery, compare discovered entries with available unwind metadata. FDE starts are candidate function-boundary evidence, not guaranteed complete coverage. Derive ELF-to-analysis address translation from load addresses and the tool's actual memory map, then verify known anchors before seeding analysis. Do not hardcode a rebase delta, assume every encoding has one layout, or prescribe fixed heap and timeout values. For packaged CLIs, inspect a scratch copy of the shipped bundle, embedded modules, and request-building code to recover candidate endpoints, fields, signing, and error contracts. Record artifact version and hash and distinguish static inference from observed behavior. This local-analysis authority does not authorize contacting an endpoint, supplying credentials, downloading replacements, or invoking a paid service.

## Freeze evidence and derive only supported claims

For a frozen corpus, named claim or clean-room contract, work offline on the named component, release, compatibility constraints and permitted local artifacts; never execute the subject, investigate people or seek restricted material, and stop at a privacy boundary. Never change the original to make an assertion true. Inventory each supplied file and embedded asset separately by origin, version or observation date, path, byte count and SHA-256, and record the tool version, options and parent digest for each transformation. Verify copies against that manifest; a checksum establishes integrity relative to the manifest, not authorship or time of publication, and a pin mismatch or missing required source stops the work. Freeze both paths and bytes once cited, with no renames, headers, annotations or fixes inside the corpus, and put navigation and recorded defects in one sidecar. Use a dated snapshot of closed files for a running export, never the live index.

Check the content of each supplied source, not its label: an archive receipt does not prove the payload survived, and a shell response or mirrored copy is not independent confirmation. Compare against known empty and populated artifacts, check actual format, resolution, coverage and dates, and before reporting a missing term find a known term in the same indexed fields and compare page counts against the inventory; report absence only within those fields. Separate original text, image-only evidence, quotations and paraphrases, keep one transcription per image with a precise location, mark unclear glyphs, verify identifiers against original text rather than OCR, mark unread sources unverified, and accept an item only with an origin, a stable locator and an evidence grade. Derive each requirement from its owning implementation for behavior, raw descriptor for declared schema or shipped script for that script's fallback; resolve disagreements at the owning definition and label supported deductions separately from observations. Compare rendered fields with raw descriptors, match fully qualified names, derive types from the schema first and use exact spelling for closed literal sets; label shapes inferred from consumers and give unresolved bodies distinct named opaque types. For authored derivatives, register each override by path and reason before regeneration, keep authored bytes separate, regenerate the manifest from actual outputs, compare recovered files byte for byte with their originals and verify the authored list and digests survive a second merge; restore a clobbered override from a known copy and correct the register rather than editing the digest. Write `Evidence gap:` with the missing proof and strongest surviving evidence for any unresolved claim, and do not make it normative.

Check every citation against its claim. Resolve map paths, prose citations and section links relative to their owner using the target renderer's heading rules, report rows checked and bad paths, and preserve carriage returns when numbering line citations, splitting only on LF and checking inclusive bounds. For a named function, locate the nearest preceding definition header, match the exact qualified name and require the entire window to end before the next definition; a call site is not a definition, a body can prove behavior without repeating its name, trace aliases to implementations, and move a misplaced citation to the actual definition rather than widening the range. For a binary, cite a mapped byte range or indexed analysis record, never an invented line number.

Prove each check by altering one thing in a disposable passing copy and requiring a nonzero exit with the expected diagnostic, such as pointing a requirement at a neighboring function that calls the right symbol; a path and substring check would both pass that row. After tightening a check, rerun it over every in-scope document, reconcile counts, exclusions and unresolved claims, and recheck the frozen manifest. Report exact commands, versions, counts and results, use `no detected delta under these checks` only for bounded comparisons, and claim byte identity only after direct comparison with the pinned original; equal file sizes do not establish it. Do not issue a complete contract while required evidence or checks remain missing.

## When tools mislead

| Failure | Cause | Fix |
|---|---|---|
| Ghidra decompiler output is wrong | Indirect jumps or bad types | Fix the function signature and define structs for the parameters; re-decompile |
| radare2 analysis is incomplete | Large binary | Run `aaa`, then broaden with `-AA`, and raise analysis depth before concluding a function is absent |
| Wrong instruction decoding | Architecture or mode mismatch (ARM versus Thumb, MIPS variant) | Set the arch (`-a arm`) or the Ghidra language and re-analyze |
| Patching refuses to write | The file was opened read-only | Reopen with `r2 -w` on a copy, never on the original |
| No cross-reference to a string | Position-independent code reaches it through the GOT | Follow the GOT entry, or analyze at runtime with `gdb` |
| Packed binary shows no code | The code is compressed or encrypted; entropy spikes mark those sections | Unpack, then analyze the unpacked copy |

Never claim a partial result as complete. If a step cannot finish, the report states which steps ran and which are blocked.

## What your report holds

An analysis report containing triage (format, architecture, stripped state, and protections with the tool output), findings (each question answered with the decompiled or disassembled evidence quoted), patched copies (paths under the scratch directory, with the addresses and bytes changed), and diff results (the changed function list for comparisons, with the differing disassembly).
