# Odin versions and sources

Grounded on 2026-12-12.

## Versions

| Item | Version | Released | Maintenance and advisories checked 2026-12-12 | Source |
|---|---|---|---|---|
| Odin (`odin-lang/Odin`) | `dev-2026-12` (`709b1cf`) | 2026-12-01 | Active, not archived, zlib license (since `dev-2026-02`), 0 published GitHub security advisories | https://github.com/odin-lang/Odin/releases/tag/dev-2026-12 |
| `ols` and `odinfmt` (`DanielGavin/ols`) | `dev-2026-12` (`d2d09b5`) | 2026-12-07 | Active, not archived, MIT license, 0 published GitHub security advisories | https://github.com/DanielGavin/ols/releases/tag/dev-2026-12 |
| LLVM backend | `17` to `22` (Windows bundles `22.1.8`) | 2026-11-03 (`dev-2026-11`) | LLVM 14 removed in `dev-2026-07` | https://odin-lang.org/docs/install/ |

## Release policy and platform status

- Odin publishes monthly tagged `dev-YYYY-MM` releases plus nightly builds, with no LTS channel. `endoflife.date` has no Odin record (HTTP 404 on 2026-12-12).
- Vendor updates: `dev-2026-12` updated `vendor:zlib` to `1.4`; `vendor:curl` bundles `nghttp2` (`1.71.0`) and `zstd` (`1.6.0`) for `CVE-2026-124851`.
- Windows requires MSVC and the Windows SDK and defaults to `radlink` (`dev-2026-10`).
- Linux enables PIE and full RELRO by default (`dev-2026-07`) and builds on `amd64`, `arm64`, `i386`, `arm32`, and `riscv64`.
- macOS `darwin_amd64` stays in the compiler, but CI and official binary builds ended in `dev-2026-09`.
- Android (`-subtarget:android`, `odin bundle android`) landed in `dev-2026-11`. Haiku support was removed in `dev-2026-06`. `-bedrock` enables a restricted freestanding subset (`dev-2026-07`).

## Standard library and vendor picks in dev-2026-12

| Domain | Packages | Notes |
|---|---|---|
| OS, files, processes | `core:os`, `core:path/filepath`, `core:path/slashpath` | Replaces pre-`dev-2026-03` `core:os`, `core:os/os2`, and removed `core:os/old` |
| CLI and terminal | `core:flags`, `core:terminal`, `core:terminal/ansi` | `core:flags` honors `NO_COLOR` through `Color_Mode.Auto` |
| Strings, text, diff | `core:fmt`, `core:strings`, `core:strconv`, `core:text/regex`, `core:diff` | `core:strconv` uses Eisel-Lemire and Zmij float conversion |
| Containers | `core:mem/virtual`, `core:mem`, `[dynamic; N]T`, `core:container/xar`, `core:container/handle_map`, `core:slice` | `[dynamic; N]T` replaces `core:container/small_array` |
| Data encodings | `core:encoding/json`, `cbor`, `csv`, `xml`, `base64`, `base32`, `hex`, `uuid`, `asn1`, `pem` | Audited for strict spec compliance and typed errors in `dev-2026-12` |
| Compression and archives | `core:compress/deflate`, `lz4`, `lzma`, `xz`, `bzip2`, `ppmd`, `core:archive` (`zip`, `tar`, `sevenz`) | Output bounds enforced |
| Cryptography and TLS | `core:crypto/aead`, `argon2id`, `ed25519`, `ecdsa`, `ecdh`, `x25519`, `mlkem`, `mldsa`, `noise`, `x509`, `tls`, `cert_store` | Blocking TLS 1.3 client with OS trust stores landed in `dev-2026-12` |
| Networking and async I/O | `core:net`, `core:nbio`, `vendor:curl` | `core:http/server` is on `master` after `dev-2026-12`, not in it |
| Math and SIMD | `core:math`, `core:math/linalg`, `core:math/rand`, `core:math/big`, `core:simd` | `core:simd/x86` and `core:simd/arm` cover AVX-512F and NEON |
| Graphics, windowing, audio, physics | `vendor:sdl3` (`3.4.20`), `vendor:glfw` (`3.5.1`), `vendor:wgpu`, `vendor:vulkan`, `vendor:OpenGL`, `vendor:directx/*`, `vendor:darwin/Metal`, `vendor:raylib` (`6.2`), `vendor:miniaudio` (`0.11.26`), `vendor:box2d` (`3.2.0`), `vendor:box3d`, `vendor:stb/*` | Shipped in `vendor:`; check each package's own license |

## Rejected rivals and maintenance checks

- `RainerXE/odintooling` (`olt`): pre-1.0 at `0.98.5`, 5 stars on 2026-12-12; it does not replace `odin check -vet`.
- Odin ships no package manager; keep collections in the repository.
- `ols` must match the Odin release; upgrade both together.

## Sources

- https://odin-lang.org/docs/install/
- https://odin-lang.org/docs/testing/
- https://odin-lang.org/docs/faq/
- https://odin-lang.org/docs/nightly/
- https://odin-lang.org/docs/overview/
- https://odin-lang.org/docs/directives/
- https://odin-lang.org/docs/attributes/
- https://odin-lang.org/news/moving-towards-a-new-core-os/
- https://odin-lang.org/news/newsletter-2026-q1/
- https://odin-lang.org/news/newsletter-2026-spring-summer/
- https://odin-lang.org/news/newsletter-2026-09/
- https://odin-lang.org/news/newsletter-2026-10/
- https://odin-lang.org/news/newsletter-2026-11/
- https://odin-lang.org/news/newsletter-2026-12/
- https://pkg.odin-lang.org/
- https://pkg.odin-lang.org/base/
- https://pkg.odin-lang.org/vendor/
- https://pkg.odin-lang.org/core/os/
- https://pkg.odin-lang.org/core/mem/virtual/
- https://pkg.odin-lang.org/core/compress/deflate/
- https://pkg.odin-lang.org/core/compress/zlib/
- https://pkg.odin-lang.org/core/crypto/tls/
- https://pkg.odin-lang.org/core/http/server/
- https://pkg.odin-lang.org/core/log/
- https://github.com/odin-lang/Odin
- https://github.com/odin-lang/Odin/releases
- https://github.com/odin-lang/Odin/releases/tag/dev-2026-12
- https://github.com/odin-lang/Odin/releases/tag/dev-2026-11
- https://github.com/odin-lang/Odin/releases/tag/dev-2026-10
- https://github.com/odin-lang/Odin/releases/tag/dev-2026-09
- https://github.com/odin-lang/Odin/releases/tag/dev-2026-08
- https://github.com/odin-lang/Odin/releases/tag/dev-2026-07
- https://github.com/odin-lang/Odin/releases/tag/dev-2026-06
- https://github.com/odin-lang/Odin/releases/tag/dev-2026-04
- https://github.com/odin-lang/Odin/releases/tag/dev-2026-03
- https://github.com/odin-lang/Odin/releases/tag/dev-2026-02
- https://github.com/odin-lang/Odin/security/advisories
- https://raw.githubusercontent.com/odin-lang/Odin/dev-2026-12/src/main.cpp
- https://raw.githubusercontent.com/odin-lang/Odin/dev-2026-12/check_all.sh
- https://raw.githubusercontent.com/odin-lang/Odin/dev-2026-12/core/testing/testing.odin
- https://raw.githubusercontent.com/odin-lang/Odin/dev-2026-12/base/runtime/core.odin
- https://raw.githubusercontent.com/odin-lang/Odin/dev-2026-12/core/os/file.odin
- https://raw.githubusercontent.com/odin-lang/Odin/dev-2026-12/core/os/file_util.odin
- https://raw.githubusercontent.com/odin-lang/Odin/dev-2026-12/core/mem/virtual/arena.odin
- https://raw.githubusercontent.com/odin-lang/Odin/dev-2026-12/core/slice/sort.odin
- https://github.com/DanielGavin/ols
- https://github.com/DanielGavin/ols/releases/tag/dev-2026-12
- https://github.com/DanielGavin/ols/security/advisories
- https://raw.githubusercontent.com/DanielGavin/ols/dev-2026-12/tools/odinfmt/main.odin
- https://github.com/RainerXE/odintooling
