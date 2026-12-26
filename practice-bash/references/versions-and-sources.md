# Bash versions and sources

Grounded on 2026-12-12.

## Dated versions

| Item | Version | Released | Supported until | Source |
|---|---|---|---|---|
| `bash` | 5.3 | 2025-07-05 | no LTS line and no end-of-life record found | https://lists.gnu.org/archive/html/bug-bash/2025-07/msg00005.html |
| POSIX shell (`sh`) | POSIX.1-2024, Issue 8 | 2024 | no end-of-support date stated in the standard | https://pubs.opengroup.org/onlinepubs/9799919799.2024edition/mindex.html |
| `shellcheck` | 0.12.0 | 2026-12-02 | rolling releases, no LTS line stated | https://github.com/koalaman/shellcheck/releases/tag/v0.12.0 |
| `shfmt` (`mvdan/sh`) | 3.15.0 | 2026-12-01 | rolling releases, no LTS line stated | https://github.com/mvdan/sh/blob/master/CHANGELOG.md |
| `bats-core` | 1.14.0 | 2026-07-21 | rolling releases, no LTS line stated | https://github.com/bats-core/bats-core/blob/master/docs/CHANGELOG.md |
| `readline` | 8.3 | 2025-07-05 | ships with `bash` 5.3 | https://lists.gnu.org/archive/html/bug-bash/2025-07/msg00005.html |

`endoflife.date` has no `bash` product record today. The `npm` registry serves `bats` 1.13.0 on 2026-12-12, one release behind GitHub.

## Install channels

| Tool | Channels |
|---|---|
| `bash` 5.3 | distro package, or the pinned tarball `bash-5.3.tar.gz` (dated 2025-07-30) from `https://ftp.gnu.org/gnu/bash/` |
| `shellcheck` 0.12.0 | distro package, or the prebuilt binary from the release page |
| `shfmt` 3.15.0 | distro package, `go install mvdan.cc/sh/v3/cmd/shfmt@latest` (needs Go only when built from source), or the prebuilt binary |
| `bats` 1.14.0 | distro package, `brew install bats-core`, `npm install --save-dev bats` (npm serves 1.13.0 on 2026-12-12, not 1.14.0), `./install.sh`, or `bats/bats` from Docker Hub |
| `bats-assert`, `bats-support`, `bats-file` | the same channels as `bats`, then `bats_load_library` with `BATS_LIB_PATH` |

## Maintenance checks for picks

Before each refresh, check each pick for archive status, open advisories (an OSV batch query for packages that have one), and release cadence, then record the date of the check. The picks are `shellcheck`, `shfmt`, `bats-core`, `bats-assert`, `bats-support`, and `bats-file`. Check that the ShellCheck and shfmt changelogs still name the codes listed in SKILL.md (SC2002, SC2336, SC2337, SC3003, SC3013, SC3040).

## Sources

- https://tiswww.case.edu/php/chet/bash/NEWS
- https://tiswww.case.edu/php/chet/bash/bashref.html
- https://lists.gnu.org/archive/html/bug-bash/2025-07/msg00005.html
- https://ftp.gnu.org/gnu/bash/
- https://pubs.opengroup.org/onlinepubs/9799919799.2024edition/utilities/V3_chap02.html
- https://pubs.opengroup.org/onlinepubs/9799919799.2024edition/mindex.html
- https://www.gnu.org/software/bash/manual/
- https://github.com/koalaman/shellcheck/releases/tag/v0.12.0
- https://github.com/koalaman/shellcheck/releases/tag/v0.11.0
- https://github.com/koalaman/shellcheck/blob/master/shellcheck.1.md
- https://www.shellcheck.net/wiki/
- https://github.com/mvdan/sh
- https://github.com/mvdan/sh/blob/master/CHANGELOG.md
- https://github.com/mvdan/sh/blob/master/cmd/shfmt/shfmt.1.scd
- https://github.com/bats-core/bats-core
- https://github.com/bats-core/bats-core/blob/master/docs/CHANGELOG.md
- https://bats-core.readthedocs.io/en/stable/
- https://bats-core.readthedocs.io/en/stable/usage.html
- https://bats-core.readthedocs.io/en/stable/writing-tests.html
- https://bats-core.readthedocs.io/en/stable/installation.html
- https://registry.npmjs.org/bats
- https://bats-core.readthedocs.io/en/stable/warnings/BW02.html
