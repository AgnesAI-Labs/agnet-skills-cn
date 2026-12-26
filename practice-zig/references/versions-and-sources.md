# Zig versions and sources

Grounded on 2026-12-12.

## Versions

| Item | Version | Released | Supported until | Source |
|---|---|---|---|---|
| Zig | `0.17.1` | 2026-11-02 | No EOL published | https://ziglang.org/download/ ; https://ziglang.org/download/index.json |
| Zig LTS line | None listed | Not applicable | The download page lists stable and master only; the endoflife.date API returns 404 for `zig` | https://ziglang.org/download/ ; https://endoflife.date/api/v1/products/zig/ |
| Zig 0.16 | `0.16.0` | 2026-04-13 | Not stated | https://ziglang.org/download/index.json |
| LLVM bundled | `22.1.8` | 2026-10-01 (Zig 0.17.0 date) | Ships with Zig 0.17.0 | https://ziglang.org/download/0.17.0/release-notes.html |
| musl bundled | `1.2.5` | 2026-10-01 (Zig 0.17.0 date) | Ships with Zig 0.17.0 | https://ziglang.org/download/0.17.0/release-notes.html |
| glibc bundled | `2.44` | 2026-10-01 (Zig 0.17.0 date) | Ships with Zig 0.17.0 | https://ziglang.org/download/0.17.0/release-notes.html |
| ZLS | `0.17.0` | 2026-10-19 | The default branch's `build.zig.zon` sets `minimum_zig_version` to `0.18.0-dev.1260+833623422`, so pin the release | https://zigtools.org/zls/releases/0.17.0/ ; https://github.com/zigtools/zls/releases ; https://raw.githubusercontent.com/zigtools/zls/master/build.zig.zon |
| zig-clap | `0.13.0` | 2026-11-26 | `build.zig.zon` at the tag sets `minimum_zig_version` to `0.17.0-dev.1941+71115f0ab`; 1.6k stars; no published advisories | https://github.com/Hejsil/zig-clap/releases ; https://raw.githubusercontent.com/Hejsil/zig-clap/0.13.0/build.zig.zon |

The 0.17.0 toolchain bundles LLVM 22.1.8, musl 1.2.5, glibc 2.44, Linux 7.2 headers, macOS 27.0 headers, NetBSD 11.0 libc, and OpenBSD 7.9 libc.

## Maintenance checks for picks

- ZLS: the 0.17.0 release is dated 2026-10-19 and matches Zig 0.17.0. The default branch targets 0.18.0-dev, so pin the release.
- `zlint` (`DonIsaac/zlint`): latest release `v0.11.0`, published 2026-12-21, sets `.minimum_zig_version = "0.17.0"` at its tag and supports Zig 0.17.x (read on 2026-12-22). It is a third-party option for 0.17 projects; the compiler diagnostics stay the pick.
- `baskingspot/ziglint`: latest release `v0.13.0`, published 2026-12-22, sets `.minimum_zig_version = "0.17.0"` at its tag (https://raw.githubusercontent.com/baskingspot/ziglint/v0.13.0/build.zig.zon; read on 2026-12-22).
- `kmoneil/zigvet`: latest release `v0.57.0`, published 2026-12-10, sets `.minimum_zig_version = "0.17.1"` at its tag (https://raw.githubusercontent.com/kmoneil/zigvet/v0.57.0/build.zig.zon); `main` sets `"0.17.1"`.
- `ikskuh/zig-args` (formerly `MasterQ32/zig-args`): `master` sets `.minimum_zig_version = "0.17.0-dev.704+b8cb78023"`. Its last push date and release state are `unconfirmed on 2026-12-12`.
- `karlseguin/http.zig`: no GitHub releases. Its activity is `unconfirmed on 2026-12-12`. `karlseguin/log.zig`: `unconfirmed on 2026-12-12`.
- `mattnite/gyro`: `https://github.com/mattnite/gyro` returns 404, so the package no longer resolves there.
- `nektro/zigmod` is a third-party package manager outside the first-party path.
- `CogitatorTech/minish` `v0.5.0`, published 2026-10-03, and `phiat/zigcheck` `v0.6.1`, published 2026-10-28, are third-party packages outside the standard library.
- Advisories: the advisory pages for `Hejsil/zig-clap` and `zigtools/zls` each read "There aren't any published security advisories" (checked 2026-12-12).

## Facts checked on 2026-12-12

- `zig build` runs `build.zig` as a separate configurer process from the maker, so editing `build.zig` does not rebuild the maker <https://ziglang.org/download/0.17.0/release-notes.html>.

## Sources

- https://ziglang.org/download/
- https://ziglang.org/download/index.json
- https://ziglang.org/download/0.17.0/release-notes.html
- https://ziglang.org/download/0.16.0/release-notes.html
- https://ziglang.org/download/0.15.1/release-notes.html
- https://ziglang.org/documentation/0.17.1/
- https://ziglang.org/learn/build-system
- https://codeberg.org/ziglang/zig/raw/tag/0.17.1/lib/compiler/test_runner.zig
- https://codeberg.org/ziglang/zig/raw/tag/0.17.1/lib/std/heap/SafeAllocator.zig
- https://codeberg.org/ziglang/zig/raw/tag/0.17.1/lib/std/testing.zig
- https://codeberg.org/ziglang/zig/raw/tag/0.17.1/lib/std/Io.zig
- https://codeberg.org/ziglang/zig/raw/tag/0.17.1/lib/init/src/main.zig
- https://codeberg.org/ziglang/zig/raw/tag/0.17.1/lib/init/build.zig.zon
- https://codeberg.org/ziglang/translate-c
- https://github.com/zigtools/zls/releases
- https://github.com/zigtools/zls/security/advisories
- https://zigtools.org/zls/releases/0.17.0/
- https://raw.githubusercontent.com/zigtools/zls/master/build.zig.zon
- https://github.com/Hejsil/zig-clap/releases
- https://github.com/Hejsil/zig-clap/security/advisories
- https://raw.githubusercontent.com/Hejsil/zig-clap/0.13.0/build.zig.zon
- https://github.com/DonIsaac/zlint/releases
- https://raw.githubusercontent.com/DonIsaac/zlint/v0.11.0/build.zig.zon
- https://raw.githubusercontent.com/DonIsaac/zlint/main/build.zig.zon
- https://github.com/baskingspot/ziglint/releases
- https://raw.githubusercontent.com/baskingspot/ziglint/main/build.zig.zon
- https://raw.githubusercontent.com/baskingspot/ziglint/v0.13.0/build.zig.zon
- https://github.com/kmoneil/zigvet/releases
- https://raw.githubusercontent.com/kmoneil/zigvet/main/build.zig.zon
- https://raw.githubusercontent.com/kmoneil/zigvet/v0.57.0/build.zig.zon
- https://github.com/ikskuh/zig-args
- https://raw.githubusercontent.com/ikskuh/zig-args/master/build.zig.zon
- https://github.com/karlseguin/http.zig/releases
- https://github.com/mattnite/gyro
- https://github.com/nektro/zigmod
- https://github.com/CogitatorTech/minish/releases
- https://github.com/phiat/zigcheck/releases
- https://endoflife.date/api/v1/products/zig/
