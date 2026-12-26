# Ruby failure diagnosis
Grounded on 2026-12-12.

| Symptom | Cause | Fix | How to confirm |
|---|---|---|---|
| An HTTP call that should have timed out is treated as success | The expired timeout arrives as an `HTTPX::ErrorResponse`, and without `raise_for_status` the failure looks like a normal response | Call `raise_for_status` or branch on the response class | Re-run against a slow endpoint and see `HTTPX::TimeoutError` raised or an `ErrorResponse` handled <https://honeyryderchuck.gitlab.io/httpx/wiki/Timeouts.html> |
| `srb tc` still checks `foo.rb` after adding `--ignore foo` to `sorbet/config` | Patterns match whole path components: `foo` matches `/foo/bar.rb` but not `/foo.rb` | Anchor the directory, as in `--ignore /generated`, or name the fuller component | Re-run `srb tc`; the file no longer appears in the file list <https://sorbet.org/docs/cli> |
| An `srb tc` report is full of errors in files the task does not touch | The run picked up `sorbet/config` plus every path argument, so project-wide noise hides the local failure | Reproduce with `srb tc --no-config path/to/file.rb` so only explicit arguments are read | The minimal run shows only the error under test <https://sorbet.org/docs/cli> |
| A property test fails with a large generated input | The raw failing seed is not the report; shrinking already reduced it to the `Failed on:` block, sometimes marked `(shrinking impossible)` | Read the `Failed on:` block as the minimal case and fix the code for that input, not the generator | Re-run `PropCheck.forall` with the minimal input and watch it fail deterministically <https://raw.githubusercontent.com/Qqwy/ruby-prop_check/master/README.md> |
| `port.receive` or `port.send` raises `Ractor::ClosedError` | The port was closed while a sender or receiver was still using it; a closed port rejects sends, and rejects receives once its queue drains | Close only after workers join, guard loops with `closed?`, and rescue `ClosedError` at shutdown | Re-run the shutdown sequence; no `ClosedError` escapes <https://docs.ruby-lang.org/en/4.0/Ractor/Port.html> |

```ruby
response = HTTPX.with(timeout: {request_timeout: 10}).get(url)
response.raise_for_status
```

## Sources

- Timeout kinds and `HTTPX::ErrorResponse` against `raise_for_status`: https://honeyryderchuck.gitlab.io/httpx/wiki/Timeouts.html
- `--ignore` matching, `--no-config`: https://sorbet.org/docs/cli
- `Failed on:` output, shrinking: https://raw.githubusercontent.com/Qqwy/ruby-prop_check/master/README.md
- `Port#close`, `Port#closed?`, `Port#receive`, `Port#send`, `Ractor::ClosedError`: https://docs.ruby-lang.org/en/4.0/Ractor/Port.html
