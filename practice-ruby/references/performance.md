# Ruby performance
Grounded on 2026-12-12.

Measure before changing anything. YJIT statistics carry a run-time cost, so enable them for the measurement run only.

| Change | How to measure it |
|---|---|
| Check how much code YJIT actually runs with `RUBYOPT=--yjit-stats` and read `RubyVM::YJIT.runtime_stats[:ratio_in_yjit]` | The ratio of YARV instructions executed by YJIT should sit near 99 percent <https://docs.ruby-lang.org/en/4.0/jit/yjit_md.html> |
| When the ratio is low and memory allows, raise `--yjit-mem-size` | Watch `code_region_size` plus `yjit_alloc_size` in `runtime_stats`; more room compiles more code at the cost of memory <https://docs.ruby-lang.org/en/4.0/jit/yjit_md.html> |
| Skip compiling boot-only code by enabling YJIT after boot with `RubyVM::YJIT.enable` instead of the `--yjit` flag | Compare boot time and steady-state throughput with early against late enabling; set `RUBY_YJIT_ENABLE=1` when deploys cannot pass flags, and use `--yjit-disable` to keep YJIT off at boot while other `--yjit-*` options are set <https://docs.ruby-lang.org/en/4.0/jit/yjit_md.html> |
| Confirm YJIT is on with `RubyVM::YJIT.enabled?` or `ruby --yjit -v` showing `+YJIT` before trusting any number | A benchmark run with YJIT silently off measures the interpreter <https://docs.ruby-lang.org/en/4.0/jit/yjit_md.html> |
| Remove `TracePoint` and `binding` from hot methods, then find remaining exits with `--yjit-stats` | Both force deoptimization; exits name the bytecodes to refactor, and counter names change across versions so re-check after upgrades <https://docs.ruby-lang.org/en/4.0/jit/yjit_md.html> |

```sh
RUBYOPT=--yjit-stats bundle exec rake test
```

```ruby
# Run with RUBYOPT=--yjit-stats so runtime_stats is populated.
RubyVM::YJIT.enable
puts RubyVM::YJIT.runtime_stats[:ratio_in_yjit]
```

## Sources

- `--yjit-stats`, `runtime_stats`, `ratio_in_yjit`, `--yjit-mem-size`, `--yjit-log`, `RubyVM::YJIT.enable`, `enabled?`, `RUBY_YJIT_ENABLE`, `--yjit-disable`, `TracePoint` and `binding` deoptimization: https://docs.ruby-lang.org/en/4.0/jit/yjit_md.html
