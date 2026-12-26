---
name: "practice-ruby"
name_zh: "《Ruby》开发实践"
description: "Use when writing, reviewing, or refactoring Ruby code, from syntax and core classes to gems and tests. Not for other languages."
description_zh: "适用于编写、审查或重构 Ruby 代码，从语法与核心类到 gem 与测试。不适用于其他语言。"
author: "gosuda"
version: "1.0.0"
license: Apache-2.0
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "practice"
  - "ruby"
  - "development"
examples:
  - "Use practice ruby for this task"
  - "Help me apply practice ruby to my current project"
examples_zh:
  - "使用《Ruby》开发实践处理此任务"
  - "帮助我将《Ruby》开发实践应用到当前项目中"
---

# Ruby practice

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

This skill makes you write Ruby 4.0 idioms, prove them with the project's own toolchain, and avoid the forms that Ruby 3.x, Bundler 2, and Minitest 5 still produce. You change only the Ruby source, gemspec, `Gemfile`, and config the task names, and nothing remote.

## Before you write

Grounded on 2026-12-12 against Ruby 4.0.10, Bundler 4.1.2, and Minitest 6.1.0.

Read the `Gemfile`, `Gemfile.lock`, gemspec, `Rakefile`, and `sorbet/config` first. The versions and flags pinned there win over this skill. Never raise a pin or move a version bound unasked. New code targets Ruby 4.0. Code that must still run on 3.4 avoids leading `&&` or `||` continuations, `Ractor::Port`, and any assumption that `Set` is core.

## Picks for new code

| Pick | Replaces | Why |
|---|---|---|
| Formatter: `standard` (`standardrb`) | a hand-rolled `.rubocop.yml` | zero-config wrapper over RuboCop; it cannot be configured by design, so choose RuboCop when the project needs its own rules |
| Linter: `rubocop` with `rubocop-performance` | `ruby -w` alone | rejects wrong and slow programs before they run |
| Type checker: Sorbet `sig` with `sorbet-runtime` | RBS comments with Steep | static checks plus runtime enforcement; `tapioca init` writes `sorbet/config` |
| Test runner: Minitest | RSpec | bundled with Ruby; `minitest --bisect` isolates order failures |
| Property testing: `prop_check` | `rantly` | shrinks built-in generators to a minimal failing input; `rantly` needs opt-in shrinking |
| Error handling: `dry-monads` `Result` | `nil` returns and bare `rescue` | typed `Success` and `Failure` the caller must handle |
| Boundary validation: `dry-validation` with `dry-schema` | hand-rolled hash checks | coercion and rules with one error object |
| DB access: Sequel datasets | interpolated SQL strings | escapes values by default and supports bound variables |
| HTTP client: `httpx` | `Net::HTTP` without timeouts | per-request timeouts and HTTP/2 |
| Concurrency: `Ractor::Port` for CPU-parallel work with no shared mutable state; the `async` gem with `Fiber::Scheduler` for IO fan-out | raw `Thread` with `Mutex` | raw threads stay for code that native gems force onto one scheduler; do not mix M:N threads with native gems you have not vetted |

Picks cover new code and projects. In existing projects, follow the project's choice, say so once, and do not migrate unasked.

## What changed

Syntax and runtime:

| Stale form | Current form | Since |
|---|---|---|
| `list.map { \|x\| x.upcase }` on a trivial one-liner | `list.map { it.upcase }` | 3.4 |
| bare `it` method call inside a block with no ordinary parameters | `self.it` or `it()`; bare `it` refers to the block parameter | 3.3 (deprecated), 3.4 (bound) |
| `_1` in a one-line block that uses one parameter | `it` | 3.4 |
| block or keyword arguments in index assignment, as in `a[0, kw: 1] = 2` | plain index assignment or a named method; the form is rejected | 3.4 |
| Trailing `&&` or `\|\|` at the end of a line to continue a condition | leading `&&` or `\|\|` at the start of the next line; older releases raise `SyntaxError` | 4.0 |
| `*nil` calls `nil.to_a` | `*nil` passes no arguments, as `**nil` does | 4.0 (`**nil` in 3.4) |
| Backtraces with `<internal:array>` frames | internal frames report at the caller line, as in `-e:1:in 'Array#fetch_values'` | 4.0 |
| Error text with a backtick, `` `foo' `` | single quotes with the owner, as in `'Object#foo'` | 3.4 |
| `{"user"=>1}` from `Hash#inspect` | `{"user" => 1}`; `{user: 1}` for symbol keys | 3.4 |
| `Float("1.")` raises `ArgumentError` | returns `1.0` | 3.4 |
| `Range#size` on any range | raises `TypeError` when the range is not iterable | 3.4 |
| `Refinement#refined_class` | removed; restructure the refinement | 3.4 |
| `Regexp.new` with three arguments | at most two; the third was removed | 3.3 |
| `Kernel#open` or `IO` class methods with a leading `\|` to spawn a process | `Open3` or `IO.popen` with an argument vector | 4.0 |
| `Process::Status#&` and `Process::Status#>>` | read `exitstatus` and test it | 4.0 (deprecated in 3.3) |
| `ObjectSpace._id2ref` | remove every use; deprecated since 4.0 | 4.0 |
| Parser assumed to be `parse.y` | Prism is the default parser; use `--parser=parse.y` only to bisect a suspected parser bug | 3.4 |
| Literals in a file without `# frozen_string_literal: true` | add the magic comment; mutating such a literal warns under `-W:deprecated` | 3.4 |

Core classes and stdlib:

| Stale form | Current form | Since |
|---|---|---|
| `require "set"` before using `Set` | nothing; `Set` is core | 4.0 |
| `#<Set: {1, 2}>` in assertions | `Set[1, 2]` from `Set#inspect` | 4.0 |
| `SortedSet` from the stdlib | `sorted_set` gem with `require "sorted_set"`; `set/sorted_set.rb` was deleted | 4.0 |
| `require "pathname"` | nothing; `Pathname` is core | 4.0 |
| arguments to `Enumerable#to_set` or `Set#to_set` | none; passing them is deprecated | 4.0 |
| `Binding#local_variables` listing numbered parameters | numbered parameters are excluded; read them with `Binding#implicit_parameters` | 4.0 |
| `array.reverse_each.find` for a reverse search | `Array#rfind` | 4.0 |
| `strip`, `lstrip`, `rstrip` with no arguments only | they accept `*selectors` | 4.0 |
| `require "cgi"` for escaping | `require "cgi/escape"`; the full `cgi` library left the default gems | 4.0 |
| `Net::HTTP` POST or PUT with a body and no `Content-Type` | set `req.content_type = "application/json"`; the automatic form default was removed | 4.0 |
| `URI` parsing that relied on RFC 2396 quirks | RFC 3986 by default; retest | 3.4 |
| `Timeout.timeout` with a negative value | rejected | 3.4 |
| Socket connects with the old fallback algorithm | Happy Eyeballs v2 by default; `fast_fallback: false` per call or `RUBY_TCP_NO_FAST_FALLBACK=1` to disable it | 3.4 |
| `Tempfile.create` without options | `anonymous: true` is accepted | 3.4 |
| Stdlib gems assumed to ship | bundled gems since 3.3 and 3.4 (`racc`, `abbrev`, `base64`, `bigdecimal`, `csv`, `drb`, `getoptlong`, `mutex_m`, `nkf`, `observer`, `repl_type_completor`, `resolv-replace`, `rinda`, `syslog`) and 4.0 (`benchmark`, `fiddle`, `irb`, `logger`, `ostruct`, `pstore`, `rdoc`, `readline`, `reline`, `win32ole`); declare each one you require in the gemspec | 3.3, 3.4, 4.0 |

Ractors:

| Stale form | Current form | Since |
|---|---|---|
| `Ractor.yield`, `Ractor#take`, `Ractor#close_incoming`, `Ractor#close_outgoing` | `Ractor::Port`: create with `Ractor::Port.new`, pass it to `Ractor.new` (only the creator can call `receive` or `close`), and wait with `Ractor#join` and `Ractor#value` | 4.0 |
| `Ractor.select` over arbitrary objects | accepts only ractors and ports; returns when a ractor terminates | 4.0 |

Minitest 6:

| Stale form | Current form | Since |
|---|---|---|
| `assert_equal(nil, value)` | `assert_nil(value)`; the old form now errors | 6.0 |
| `assert_send` | `assert_predicate` or `assert_operator` | 6.0 |
| `require "minitest/mock"` from core | `require "minitest-mock"`, required explicitly; it is a gem | 6.0 |
| `MiniTest` namespace | `Minitest` only; compat namespaces were deleted | 6.0 |
| plugins loaded automatically | require each plugin in `test_helper.rb`, or call `Minitest.load_plugins` | 6.0 |
| `ENV["N"]` for the parallel count | `MT_CPU` | 6.0 |
| `--name` filter | `--include`; `minitest --bisect` (short flag `-b`) isolates order failures | 6.0 |

Bundler 4 and RubyGems 4:

| Stale form | Current form | Since |
|---|---|---|
| `bundle install` with remembered flags: `--clean`, `--deployment`, `--frozen`, `--path`, `--system`, `--without`, `--with` | `bundle config set --local without development test` | Bundler 4 |
| bare `bundle` assumed to mean install in scripts | spell out `bundle install`; bare `bundle` is context-dependent, and `default_cli_command cli_help` makes it help only | Bundler 4 |
| `bundle inject` | `bundle add` | Bundler 4 |
| `bundle install --binstubs` | `bundle binstubs --all` | Bundler 4 |
| lockfile without checksums | new lockfiles carry a `CHECKSUMS` section; add it to an old one with `bundle lock --add-checksums` | Bundler 4 |
| `Bundler.with_clean_env`, `Bundler.environment` | `Bundler.with_unbundled_env`, `Bundler.load` | Bundler 4 |
| `gem query`, `gem install --default` | `gem search` or `gem list`; the flag is removed | RubyGems 4 |
| Upgrading old scripts blind | preview on Bundler 2.7 with `BUNDLE_SIMULATE_VERSION=4` | Bundler 4 |

Runtime flags and typing:

| Stale form | Current form | Since |
|---|---|---|
| `--yjit-exec-mem-size` alone as the memory cap | `--yjit-mem-size` (default 128MiB) as the soft limit plus `--yjit-exec-mem-size` as the hard executable-memory limit, with `--yjit-log` and `RubyVM::YJIT.runtime_stats` | 3.4 |
| `--rjit` | removed | 4.0 |
| ZJIT in production | experimental in 4.0; needs Rust 1.85.0 or newer to build; run with `--zjit` or `RubyVM::ZJIT.enable`; trails YJIT | 4.0 |
| `RUBY_GC_HEAP_INIT_SLOTS` | no-op; set `RUBY_GC_HEAP_{0,1,2,3,4}_INIT_SLOTS` instead, and tune the collector with `GC.config` | 3.3 |
| RBS self type written as the class | `singleton(C)` is allowed as a module self type; `rbs --inline` reads inline declarations | RBS 4.3 |
| Dropping a file to `T.unsafe` to pass `srb tc` | raise strictness file by file with `# typed:` sigils; `srb tc --suggest-unsafe` is the only source of silencing edits, and the Sorbet docs recommend it for version upgrades | Sorbet |
| RBS comment signatures (`#:`) as the Sorbet type source | experimental in Sorbet; write `sig` blocks with `extend T::Sig` | Sorbet |

## Check the work

On an untrusted checkout, such as a contributor pull request, read the build, test, and task scripts first. Run them only with the user's consent or in a credential-free sandbox: they run project code with your process access, and a timeout bounds only duration.

Prefer the project's `Rakefile` tasks (`rake test`, `rake standard`) when they exist. Otherwise run each command under a timeout:

```sh
timeout 300 bundle install
timeout 300 bundle exec rake test
timeout 120 bundle exec standardrb
timeout 300 bundle exec srb tc
```

- Isolate an order-dependent failure with `bundle exec minitest --bisect`.
- Run focused tests with the `test:fu` task when the `Rakefile` defines it.

## Keep this skill current

When the grounding date is over 90 days old or a command fails as written, open the release pages in references/versions-and-sources.md, correct the facts, and update the date.

## Reach for more only when

| File | Load when |
|---|---|
| `references/practices.md` | the task reviews existing code or designs a public API |
| `references/common-failures.md` | a build, test, or run fails and the cause is not yet known |
| `references/security.md` | the task handles untrusted input, authentication, secrets, cryptography, deserialization, file paths, or subprocesses |
| `references/concurrency.md` | the task adds threads, async tasks, shared state, locks, channels, or cancellation |
| `references/performance.md` | the task optimizes a measured hot path |
| `references/testing.md` | the task writes or repairs tests |
| `references/versions-and-sources.md` | the task names a version, release date, or pinned gem, or the grounding date is more than 90 days old |
