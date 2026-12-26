# Ruby concurrency
Grounded on 2026-12-12.

| Unsafe form | Safe form | Detector |
|---|---|---|
| A worker ractor calls `port.receive` or `port.close` on a port it did not create | Only the creator receives or closes; every other ractor only sends | Calling `close` from another ractor raises `Ractor::Error`; the Port docs state the same creator-only rule for `receive` <https://docs.ruby-lang.org/en/4.0/Ractor/Port.html> |
| Calling `port.receive` in a loop while no sender is alive | Keep a sender alive until `join`, and receive exactly as many messages as the senders send | The docs say `receive` blocks the calling thread while the queue is empty; a thread dump showing the receiver parked confirms it <https://docs.ruby-lang.org/en/4.0/Ractor/Port.html> |
| Expecting a mutable object passed to `Ractor.new` or `port.send` to be shared, so a change on one side shows on the other | Freeze the value so it is shareable, or send a copy and let the receiver own it; use `move: true` to transfer ownership | Unshareable objects are deep-copied by default; after a move the source object's class becomes `Ractor::MovedObject` <https://docs.ruby-lang.org/en/4.0/language/ractor_md.html> |

```ruby
port = Ractor::Port.new
worker = Ractor.new(port) do |p|
  p.send(6 * 7)
end
value = port.receive
worker.join
port.close
```

## Sources

- `Port.new`, `Port#send` non-blocking, `Port#receive` blocking, `Port#close` and `Port#closed?` creator rule, `Ractor::Error`, `Ractor::ClosedError`: https://docs.ruby-lang.org/en/4.0/Ractor/Port.html
- Copy and move semantics, `move:` keyword, `Ractor::MovedObject`, `Ractor::IsolationError` for non-main ractors: https://docs.ruby-lang.org/en/4.0/language/ractor_md.html
- Ruby 4.0 Ractor changes, `Ractor::Port` replacing `Ractor.yield` and `Ractor#take`: https://www.ruby-lang.org/en/news/2025/12/25/ruby-4-0-0-released/
