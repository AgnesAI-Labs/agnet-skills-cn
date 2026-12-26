# Ruby versions and sources

Grounded on 2026-12-12.

## Versions

| Item | Version | Released | Supported until | Source |
|---|---|---|---|---|
| Ruby 4.0 | 4.0.10 | 2026-11-18 | 2029-03-31 (endoflife.date) | https://endoflife.date/api/v1/products/ruby/ |
| Ruby 3.4 | 3.4.13 | 2026-11-19 | 2028-03-31 (endoflife.date) | https://endoflife.date/api/v1/products/ruby/ |
| Ruby 3.3 | 3.3.14 (legacy maintenance) | 2026-11-19 | 2027-03-31 (endoflife.date) | https://endoflife.date/api/v1/products/ruby/ |
| Ruby 3.2 | 3.2.11 (end of life) | 2026-03-27 | 2026-04-01 | https://www.ruby-lang.org/en/downloads/branches/ |
| Bundler | 4.1.2 | 2026-12-09 | rolling | https://rubygems.org/api/v1/gems/bundler.json |
| RubyGems | 4.1.2 | 2026-12-09 | rolling | https://blog.rubygems.org/2026/12/09/4.1.2-released.html |
| RBS | 4.3.0 | 2026-12-11 | rolling | https://rubygems.org/api/v1/gems/rbs.json |
| Steep | 2.2.0 | 2026-12-11 | rolling | https://raw.githubusercontent.com/soutaro/steep/master/CHANGELOG.md |
| Sorbet and `sorbet-runtime` | 0.6.13757 | 2026-12-12 | rolling | https://rubygems.org/api/v1/gems/sorbet.json |
| RuboCop | 1.93.0 | 2026-11-25 | rolling | https://rubygems.org/api/v1/gems/rubocop.json |
| `rubocop-performance` | 1.27.0 | 2026-08-16 | rolling | https://rubygems.org/api/v1/gems/rubocop-performance.json |
| Standard | 1.57.0 | 2026-10-05 | rolling | https://rubygems.org/api/v1/gems/standard.json |
| Minitest | 6.1.0 | 2026-11-06 | rolling | https://rubygems.org/api/v1/gems/minitest.json |
| Rake | 13.4.2 | 2026-04-16 | rolling | https://rubygems.org/api/v1/gems/rake.json |
| Tapioca | 0.20.0 | 2026-09-15 | rolling | https://rubygems.org/api/v1/gems/tapioca.json |
| rbs-inline | 0.14.0 | 2026-05-10 | rolling | https://rubygems.org/api/v1/gems/rbs-inline.json |
| RSpec | 3.13.2 | 2025-10-21 | rolling | https://rubygems.org/api/v1/gems/rspec.json |
| `prop_check` | 1.0.2 | 2025-03-14 | rolling | https://rubygems.org/api/v1/gems/prop_check.json |
| `dry-monads` | 1.11.1 | 2026-11-18 | rolling | https://rubygems.org/api/v1/gems/dry-monads.json |
| `dry-schema` | 1.17.0 | 2026-11-20 | rolling | https://rubygems.org/api/v1/gems/dry-schema.json |
| `dry-validation` | 1.12.0 | 2026-12-12 | rolling | https://rubygems.org/api/v1/gems/dry-validation.json |
| Sequel | 5.111.1 | 2026-12-06 | rolling | https://rubygems.org/api/v1/gems/sequel.json |
| `httpx` | 1.10.0 | 2026-12-21 | rolling | https://rubygems.org/api/v1/gems/httpx.json |
| `async` | 2.46.0 | 2026-09-14 | rolling | https://rubygems.org/api/v1/gems/async.json |
| Zeitwerk | 2.8.3 | 2026-08-01 | rolling | https://rubygems.org/api/v1/gems/zeitwerk.json |
| `debug` | 1.13.3 | 2026-12-21 | bundled with Ruby (4.0.10 bundles 1.11.1) | https://rubygems.org/api/v1/gems/debug.json |
| `ruby-lsp` | 0.26.11 | 2026-08-20 | rolling | https://rubygems.org/api/v1/gems/ruby-lsp.json |
| `prism` | 2.3.0 | 2026-12-11 | bundled with Ruby | https://rubygems.org/api/v1/gems/prism.json |

## Maintenance checks for picks

- On 2026-12-12 (`httpx` and `debug` on 2026-12-22) each gem above was verified on RubyGems: latest stable non-prerelease version, release date, not yanked.
- Each gem's GitHub or GitLab repository was checked: not archived.
- Both OSV (https://api.osv.dev/v1/query) and `rubysec/ruby-advisory-db` showed zero open advisories for the listed versions. `httpx` CVE-2026-129784 (https://api.osv.dev/v1/vulns/CVE-2026-129784) affects 1.9.0 and was fixed in 1.9.1. `ruby-lsp` CVE-2026-34060 was fixed in 0.26.9.
- Second-pass check on 2026-12-12: the `httpx`, `dry-validation`, `prop_check`, `Sorbet`, `RuboCop`, `Minitest`, `Standard`, `Tapioca`, RBS, and Ruby end-of-life rows were re-read against the sources above. The other rows were not re-read in this pass.

## Sources

- https://endoflife.date/api/v1/products/ruby/
- https://www.ruby-lang.org/en/news/2025/12/25/ruby-4-0-0-released/
- https://www.ruby-lang.org/en/news/2024/12/25/ruby-3-4-0-released/
- https://www.ruby-lang.org/en/news/2023/12/25/ruby-3-3-0-released/
- https://www.ruby-lang.org/en/news/2026/11/18/ruby-4-0-10-released/
- https://www.ruby-lang.org/en/downloads/releases/
- https://www.ruby-lang.org/en/downloads/branches/
- https://docs.ruby-lang.org/en/4.0/Ractor/Port.html
- https://docs.ruby-lang.org/en/4.0/language/ractor_md.html
- https://docs.ruby-lang.org/en/4.0/Data.html
- https://docs.ruby-lang.org/en/4.0/language/exceptions_md.html
- https://docs.ruby-lang.org/en/4.0/security/security_rdoc.html
- https://docs.ruby-lang.org/en/4.0/jit/yjit_md.html
- https://raw.githubusercontent.com/ruby/ruby/v4.0.10/doc/jit/yjit.md
- https://raw.githubusercontent.com/ruby/ruby/v3_4_13/NEWS.md
- https://blog.rubygems.org/2025/12/03/upgrade-to-rubygems-bundler-4.html
- https://blog.rubygems.org/2026/12/09/4.1.2-released.html
- https://guides.rubygems.org/make-your-own-gem/
- https://github.com/standardrb/standard
- https://sorbet.org/docs/cli
- https://sorbet.org/docs/rbs-support
- https://raw.githubusercontent.com/soutaro/steep/master/CHANGELOG.md
- https://raw.githubusercontent.com/ruby/rbs/master/CHANGELOG.md
- https://raw.githubusercontent.com/minitest/minitest/master/History.rdoc
- https://raw.githubusercontent.com/minitest/minitest/master/README.rdoc
- https://raw.githubusercontent.com/abargnesi/rantly/master/README.md
- https://raw.githubusercontent.com/Qqwy/ruby-prop_check/master/README.md
- https://sequel.jeremyevans.net/doc/security.html
- https://sequel.jeremyevans.net/doc/prepared_statements.html
- https://honeyryderchuck.gitlab.io/httpx/wiki/Timeouts.html
- https://github.com/rubysec/ruby-advisory-db
- https://api.osv.dev/v1/query
- https://api.osv.dev/v1/vulns/CVE-2026-129784
- https://rubygems.org/api/v1/gems/bundler-audit.json
- https://rubygems.org/api/v1/gems/rubygems-update.json
