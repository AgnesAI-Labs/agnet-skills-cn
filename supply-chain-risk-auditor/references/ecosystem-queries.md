# Ecosystem advisory queries

You look up known advisories for each direct dependency using the method for the detected ecosystem. Load only the section below that matches the ecosystem before step 4 of the procedure in `SKILL.md`. Every match records advisory ID, severity, affected version ranges, and fixed version. Anything reached without a lockfile follows the no-lockfile rule stated per ecosystem.

## npm

Run `npm audit --json` against the lockfile when present. When no lockfile exists, query the GitHub Advisory Database API for each direct dependency name and declared version range. Record advisory ID, severity, affected version ranges, and fixed version for each match.

Without a lockfile, transitive dependencies are not enumerated and are marked unassessable with reason `no-lockfile`.

## PyPI

Query the OSV API (`https://api.osv.dev/v1/query`) with the package name and resolved version. The request body is:

```json
{
  "package": { "name": "<package>", "ecosystem": "PyPI" },
  "version": "<resolved-version>"
}
```

When no lockfile exists, use the declared version constraint from `requirements.txt` or `pyproject.toml` as the version. Transitive dependencies are marked unassessable with reason `no-lockfile`.

Record advisory ID, severity, affected version ranges, and fixed version for each match.

## Go

Parse `go.mod` for direct dependencies (require blocks without `// indirect`) and their declared versions. When `go.sum` is present, confirm module integrity; `go.mod` carries the version.

Query the Go vulnerability database for each module. The database is served at `https://vuln.go.dev` and exposes JSON indexes:

- `https://vuln.go.dev/index/modules.json` lists every module with known vulnerabilities, with the vulnerability IDs for each.
- `https://vuln.go.dev/ID/<vuln-id>.json` returns the full advisory for a specific vulnerability ID.

Fetch `https://vuln.go.dev/index/modules.json` once and look up each direct dependency by its `path`. For every ID in that module's `vulns`, fetch `https://vuln.go.dev/ID/<vuln-id>.json` and check the `affected` ranges listed for that module against the declared version. Record advisory ID (`id`), severity (recorded as missing, because the Go vulnerability database publishes none), affected version ranges, and fixed version for each match.

When `go.sum` is absent, direct dependencies are assessed against their `go.mod` declared versions. Transitive dependencies (those with `// indirect` in `go.mod`) are marked unassessable with reason `no-lockfile` because their resolved versions cannot be confirmed without `go.sum`.

A module path absent from a successfully fetched `index/modules.json` has no known vulnerabilities: classify the dependency as assessed-clean. If the index cannot be fetched, classify it as unassessable with reason `network-failure`.
