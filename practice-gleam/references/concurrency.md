# Gleam concurrency
Grounded on 2026-12-12.

On the Erlang target, a `gleam_otp` actor is a BEAM process with a typed message interface, similar to a `gen_server` but with its own API. Actors handle messages sequentially, one at a time, in receive order. Supervisors group actors into a restart tree instead of letting one crash take down the program. <https://gleam-otp.hexdocs.pm/gleam/otp/actor.html> <https://gleam-otp.hexdocs.pm/gleam/otp/static_supervisor.html>

| # | Hazard | Unsafe | Safe | Detector |
|---|---|---|---|---|
| 1 | Synchronous call with no reply coming | `actor.call(subject, 10, Pop)` with a short timeout; when no reply arrives in time the sender crashes rather than getting an `Error` <https://gleam-otp.hexdocs.pm/gleam/otp/actor.html> | Give the timeout headroom for the slow path, and use `process.send` for messages that need no reply (`send` returns `Nil`) <https://gleam-otp.hexdocs.pm/gleam/otp/actor.html> | The crash names the calling process, not the actor |
| 2 | Slow work inside the message handler | Blocking IO or heavy compute in the `on_message` callback; later messages wait until it returns <https://gleam-otp.hexdocs.pm/gleam/otp/actor.html> | Keep the handler pure and fast; offload slow work to a worker actor and reply when it finishes <https://gleam-otp.hexdocs.pm/gleam/otp/actor.html> | Call timeouts start firing on unrelated messages |
| 3 | Two actors registering the same name | Starting a second actor with `named` reusing a live name; the start fails <https://gleam-otp.hexdocs.pm/gleam/otp/actor.html> | Give each supervised child a distinct name and handle the `Error` from `start` <https://gleam-otp.hexdocs.pm/gleam/otp/actor.html> | `start` returns `Error` instead of `Started` <https://gleam-otp.hexdocs.pm/gleam/otp/actor.html> |
| 4 | A crash-looping child killing its siblings | Default `restart_tolerance` lets 2 restarts through per 5 seconds, then the supervisor terminates every child and itself with reason `shutdown` <https://gleam-otp.hexdocs.pm/gleam/otp/static_supervisor.html> | Tune `restart_tolerance` for the child, and prefer `OneForOne` so only the crashed child restarts <https://gleam-otp.hexdocs.pm/gleam/otp/static_supervisor.html> | The supervisor exit reason is `shutdown` after repeated child restarts |
| 5 | An actor started outside any tree | `supervisor.start` on a bare builder; nothing restarts it when it dies <https://gleam-otp.hexdocs.pm/gleam/otp/static_supervisor.html> | Add children with `supervised` so they join the application supervision tree <https://gleam-otp.hexdocs.pm/gleam/otp/static_supervisor.html> | A dead actor stays dead; no restart is logged |
| 6 | Messages silently dropped by a custom selector | A custom `selecting` selector that does not cover the subject; unmatched messages are discarded with only a warning <https://gleam-otp.hexdocs.pm/gleam/otp/actor.html> | Add the subject to the custom selector, or handle every variant of the message type <https://gleam-otp.hexdocs.pm/gleam/otp/actor.html> | The warning log on discarded messages |
| 7 | Slow initialisation killing the actor at boot | `new_with_initialiser` work that overruns its millisecond timeout; the actor is killed and the parent gets an error <https://gleam-otp.hexdocs.pm/gleam/otp/actor.html> | Keep initialisation fast or raise the timeout; return data with `returning` <https://gleam-otp.hexdocs.pm/gleam/otp/actor.html> | `start` returns `Error(InitTimeout)` <https://gleam-otp.hexdocs.pm/gleam/otp/actor.html> |

```gleam
import gleam/otp/actor
import gleam/otp/static_supervisor as supervisor
import gleam/otp/supervision

pub type Message {
  Tick
}

fn handle_message(state: Nil, message: Message) -> actor.Next(Nil, Message) {
  case message {
    Tick -> actor.continue(state)
  }
}

fn start_counter() {
  actor.new(Nil)
  |> actor.on_message(handle_message)
  |> actor.start
}

pub fn start_supervisor() -> actor.StartResult(supervisor.Supervisor) {
  supervisor.new(supervisor.OneForOne)
  |> supervisor.add(supervision.worker(run: start_counter))
  |> supervisor.start
}
```

## Sources

- https://gleam-otp.hexdocs.pm/gleam/otp/actor.html
- https://gleam-otp.hexdocs.pm/gleam/otp/static_supervisor.html
- https://gleam-otp.hexdocs.pm/gleam/otp/factory_supervisor.html
