# Run gglint and repair findings

Use [gglint](https://github.com/gosuda/gglint) on a named Go module and package set. It runs analyzers through `go vet -vettool`. A package-load failure is not a clean scan. It is not golangci-lint: its config is `gglint.toml`, never `.golangci.yml`, and a clean gglint scan replaces neither golangci-lint nor tests where the repository requires them.

Keep scans read-only unless repairs are requested. Installation, policy changes, commits, and publication need separate authority.

## Establish scope and policy

1. Locate the module, requested package patterns, and existing CI or task-runner invocation. Reuse its settings. Without package arguments, `gglint run` targets `./...`.
2. On first use or a version change, inspect `gglint version`, `gglint run -h`, and `gglint rules -h`. Help requests exit `2` intentionally. A missing binary is a missing prerequisite, not permission to install it.
3. Read the effective `gglint.toml`. Automatic discovery walks upward from the working directory and stops at a Git boundary or a world-writable directory. `-config PATH` selects a file explicitly. A normal run names the loaded config on stderr.
4. Inspect `gglint rules -selected`. With an explicit config, use `gglint rules -selected -config PATH`. Plain `gglint rules` shows the catalog, not the repository's selected rules.
5. Record mode, enabled rules, disabled rules, test coverage settings, build tags, complexity limits, and exclusions. Preserve that policy during repairs.

## Run and interpret

From the module root, the normal structured scan is:

```bash
gglint run -format json ./...
```

Put flags before package patterns. Use `-format agent` for compiler-style findings or `-format text` for readable detail. Preserve an existing approved invocation when it differs.

Capture stdout, stderr, and the scanner's actual exit status. A logging pipeline must not replace that status.

- `0`: no findings remained after configured filtering. This covers only the selected packages and policy.
- `1`: findings remain. Read the report on stdout.
- `2`: the scan had a usage or configuration error. Read stderr and correct the actual cause.
- `3`: package loading, an analyzer, the tool, or an interruption failed the scan. Report the cause and rerun only after resolving it.
- Any other status: report it unchanged. Empty output after a failure is not evidence of clean code.

JSON contains `mode`, `findings`, and an optional `config` path. An empty `findings` array is not sufficient without a successful exit status.

`-new-from-rev REV` restricts normal findings to changed lines. It does not clear unchanged code, and `typecheck` findings remain visible. Report that scope when the approved invocation uses this flag.

## Trace and repair

1. Read the finding token and cited code. Tokens name a rule or a rule plus analyzer, such as `staticcheck:SA1015`. Use `gglint rules` and the actual analyzer documentation to establish what the token checks.
2. Distinguish a genuine defect from a syntax-level false positive. A `typecheck` finding requires resolving the package's compiler or type error, not adding an exemption.
3. For authorized repairs, simplify the cited behavior without changing outputs, errors, API, or ownership unless the requested fix explicitly changes that contract. Do not extract wrappers solely to move a metric elsewhere.
4. `-fix` writes source files. Use it only when source edits are authorized and its proposed changes are understood. Do not add it to a read-only scan.
5. Preserve tests that protect consumer-visible behavior. Use an existing failure report or failing test as the reproduction. Add coverage only when a relevant invariant lacks a meaningful test.
6. Keep mode, thresholds, enable/disable lists, test inclusion, build tags, and exclusions unchanged. Do not delete tests, skip packages, or suppress real defects to clear output.

## Handle an approved exception

A false positive needs a concrete counterexample and explicit authority for a narrow exception. Report the rule, location, and invariant that makes the diagnostic inapplicable. Never exempt a finding merely because its repair is inconvenient.

An approved inline directive uses `//nolint:rule // reason`. Name the actual rule token. Broad, malformed, unknown, or unused directives can produce findings. `typecheck` findings cannot be suppressed.

An approved `[[exclude]]` entry matches all fields that it sets. Available selectors include path regexes, rule tokens, test-file status, and message regexes. Read the installed schema before writing the entry. Do not copy another project's exception list.

## Verify and report

Rerun the exact original invocation with the same package patterns, config, mode, and filtering flags. Run the narrow repository-native proof for changed behavior and any required repository gate. A targeted rerun does not replace the original scope.

Report the command, version, config, package scope, exit status, remaining findings, and native proof. Generated-file filtering, test exclusions, and changed-line filtering limit the claim. Generated code can still produce `typecheck` findings.

Done requires a successful scan under unchanged policy and successful required behavior checks. Report unresolved findings or unavailable checks instead of claiming completion.
