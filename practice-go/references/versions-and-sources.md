# Go versions and sources

Grounded on 2026-12-12.

Loaded only when refreshing the skill or checking where a fact came from.

## Versions

| Item | Version | Released | Supported until | Source |
|---|---|---|---|---|
| Go | 1.27.5 | 2026-12-08 | Go 1.29 ships | `https://go.dev/doc/devel/release` |
| Go previous line | 1.26.12 | 2026-12-08 | Go 1.28 ships | `https://go.dev/doc/devel/release` |
| `gglint` | v0.1.5 | 2026-12-09 | current release, no EOL policy | `https://github.com/gosuda/gglint/releases` |
| `golangci-lint` (existing projects only) | v2.16.0 | 2026-12-09 | current release, no EOL policy | `https://github.com/golangci/golangci-lint/releases` |
| `govulncheck` (`golang.org/x/vuln`) | v1.11.0 | 2026-12-10 | current release, no EOL policy | `https://proxy.golang.org/golang.org/x/vuln/@latest` |
| `rapid` | v1.3.0 | 2026-04-30 | current release, no EOL policy | `https://github.com/flyingmutant/rapid/releases` |
| `golang.org/x/sync` (`errgroup`) | v0.25.0 | 2026-10-15 | current tag, no EOL policy | `https://proxy.golang.org/golang.org/x/sync/@latest` |
| `testify` | v1.12.1 | 2026-08-17 | current tag, no EOL policy | `https://proxy.golang.org/github.com/stretchr/testify/@latest` |
| `go-cmp` | v0.7.0 | 2025-01-14 | current tag, no EOL policy | `https://proxy.golang.org/github.com/google/go-cmp/@latest` |
| `google/uuid` | v1.6.0 | 2024-01-23 | superseded by the standard `uuid` package from Go 1.27 | `https://proxy.golang.org/github.com/google/uuid/@latest` |

Go publishes no LTS line. Each major is supported until two newer majors ship. Go 1.26 stays supported, and Go 1.25 reached end of life with 1.27.0.

## Pick checks on 2026-12-12

- OSV queries for `golangci-lint/v2`, `testify`, `rapid`, `x/sync`, `go-cmp`, and `x/vuln` returned no records.
- GitHub release pages and the module proxy confirm the versions above are current. None of the projects is archived.

## Sources

- `https://go.dev/doc/devel/release`
- `https://go.dev/doc/go1.21` through `https://go.dev/doc/go1.27`
- `https://pkg.go.dev/encoding/json/v2`
- `https://pkg.go.dev/uuid`
- `https://pkg.go.dev/log/slog`
- `https://pkg.go.dev/golang.org/x/sync/errgroup`
- `https://pkg.go.dev/cmd/go`, `https://pkg.go.dev/cmd/gofmt`, `https://pkg.go.dev/cmd/vet`
- `https://pkg.go.dev/pgregory.net/rapid`
- `https://golangci-lint.run/docs/configuration/file/`
- `https://golangci-lint.run/docs/formatters/`
- `https://golangci-lint.run/docs/product/migration-guide/`
- `https://github.com/golangci/golangci-lint/releases`
- `https://github.com/gosuda/gglint/releases`
- `https://github.com/flyingmutant/rapid/releases`
- `https://proxy.golang.org/golang.org/x/sync/@latest`, `https://proxy.golang.org/golang.org/x/vuln/@latest`
- `https://proxy.golang.org/github.com/stretchr/testify/@latest`, `https://proxy.golang.org/github.com/google/go-cmp/@latest`, `https://proxy.golang.org/github.com/google/uuid/@latest`
- `https://endoflife.date/api/v1/products/go/`
