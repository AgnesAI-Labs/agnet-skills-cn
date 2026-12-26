# Before-and-after capture for Electron and local UI apps

Verify or reproduce local browser or Electron UI behavior by capturing `before.*` and `after.*` evidence in one directory and leaving zero spawned processes behind. Touch nothing remote, use only credentials the human explicitly supplied, and mutate nothing beyond the evidence directory. Rollback is deleting the evidence directory and terminating any spawned process.

## Inputs needed

- Target (required): local app command, local URL, or Electron entry supplied by the human. Refuse remote targets or missing unprovided credentials rather than working around them.
- Optional: viewport size, authentication state file, and evidence directory name (defaults to a timestamped directory under the working directory).

## Capture before, act, capture after

1. Create or reuse the named evidence directory under the working directory first.
2. Launch the app or browser, navigate to the target, and record `before.*` into the evidence directory: viewport, screenshot, console log, and relevant DOM state.
3. Perform the behavior under test (click, input, navigation, or exact reproduction steps), recording each step as taken.
4. Record `after.*` in the same format (screenshot, console log, DOM state), compare against expected behavior, and classify as `pass`, `fail`, or `mismatch`, citing differing evidence filenames.
5. Terminate every app or browser process spawned during the run and verify none remain.

## Failure handling

- App or browser fails to start: record launch error, leave zero processes, return `blocked` naming the error.
- `after` matches `before`: keep both evidence sets, return `mismatch`, and never invent a difference.
- Spawned process outlives capture: kill it by PID; if unkillable, return `blocked` naming the PID.
- Mid-capture failure: keep `before.*`, discard incomplete `after.*` artifacts, and return `blocked` naming the failed capture step.

Hand back the before/after evidence directory (screenshots, console logs, DOM state) and a one-line classification (`pass`, `fail`, `mismatch`, or `blocked`) citing the evidence filenames.
