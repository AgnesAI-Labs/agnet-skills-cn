---
name: "tui-testing"
name_zh: "终端界面测试"
description: "Use when testing a terminal UI over a PTY with pinned TERM, color, locale and size, parsed screen cells, raw ANSI negotiation bytes, application-state checks and process cleanup. Not for browser or Electron pages: use browser-testing. Not for native desktop windows: use gui-testing. Not for cross-service journeys: use e2e."
description_zh: "适用于在 PTY 上测试终端 UI，固定 TERM、颜色、locale 与尺寸，解析屏幕单元格、原始 ANSI 协商字节、应用状态检查并清理进程。不适用于浏览器/Electron 页面（用 browser-testing）、原生桌面窗口（用 gui-testing）或跨服务旅程（用 e2e）。"
author: "gosuda"
version: "1.0.0"
license: Apache-2.0
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "tui"
  - "testing"
  - "development"
examples:
  - "Use tui testing for this task"
  - "Help me apply tui testing to my current project"
examples_zh:
  - "使用终端界面测试处理此任务"
  - "帮助我将终端界面测试应用到当前项目中"
---

# Repeatable terminal UI tests over a PTY

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

Drive a real program in a pseudo-terminal, parse its output stream with a stateful VT emulator, assert on the parsed screen, and confirm the effect through application state outside the terminal. This skill runs in the parent; it does not start a subagent. If a feature, query or platform path is unavailable, report the scenario as not run and name what was missing instead of inferring the result.

## Route the request first

- Browser-rendered page or Electron app: use `browser-testing` instead.
- Native desktop window: use `gui-testing` instead.
- One-off plain CLI reproduction or profiling, with no repeated PTY runs and no parsed-screen assertions: use the `control-cli` reference under `tests-advanced` instead.
- Journey across services or processes: use `e2e` instead.

Use this skill for repeated terminal tests: PTY scenarios that must repeat under a pinned profile, across cases, or as regressions. A single plain command run is not a terminal test merely because its output is captured.

## Pin the terminal profile

Before any build or launch, trusted pinned code runs normally, including an explicitly trusted same-project PR head. Run untrusted or unknown code only in a credential-free, network-denied process sandbox with no host sockets or unrelated mounts and a private PTY inside the sandbox, never the host terminal. If that sandbox is unavailable, inspect statically only and report execution as `not run`.

Before launch, fix and record the profile the run depends on:

- `TERM` naming an entry present in the deployed terminfo database. Terminfo is the capability database that screen-oriented programs use to describe a terminal. [terminfo(5), inspected 2026-12-18]
- Color depth, for example the value of `COLORTERM` and the terminal's color capability.
- Locale, for example `LANG` and `LC_ALL`.
- PTY rows and columns, set on the slave with `TIOCSWINSZ`, and give the VT emulator the same rows and columns.

Run with an allowlisted environment free of live credentials and with disposable `HOME`, config, data and session directories.

Build before capture. Snapshot the executable to a private path with execute permission and hash the snapshot before launch; record the source path, launch path, digest, arguments, fixture, working directory and pinned environment. A later hash of the build path cannot identify the running image.

At creation, start the monotonic deadline and arrange cleanup in a `finally` block covering the rest of the run. Create the controlling terminal with `pty.fork()` or `openpty()` plus `os.login_tty(slave)` in the child, and do not call `setsid()` before or after `os.login_tty`. With `pty.fork()`, the parent gets the master fd and the child gets the slave as stdin, stdout and stderr in a new session with that slave as controlling terminal. [Python `pty`, inspected 2026-12-18] `login_tty` creates the session, makes the slave controlling, duplicates it onto 0, 1 and 2, and closes the slave fd if it lies beyond 2; do not close it again in the child. [openpty(3), inspected 2026-12-18] In the `openpty()` branch, the parent closes its slave copy after forking and the child closes the master; in the `pty.fork()` branch, use only the parent master and the child standard descriptors (0, 1 and 2), with no parent slave copy or child master to close. Do not check the foreground process group immediately after launch, because the child may not have finished setup. Wait within the deadline, with no sleep, until the child confirms terminal setup or the program reaches a readiness condition on the parsed screen or application state. Only then verify `tcgetpgrp` for the PTY equals `os.getpgid(child_pid)`; if they differ, stop and report the setup `not run`, because input signals and job control would not target the child's group.

## Check the parsed screen and the raw bytes

Drain the master concurrently while waiting, with bounded selects, reads, total bytes and monotonic deadline, so the child cannot block on a full PTY buffer or hang silently. Keep the raw byte stream, decode UTF-8 incrementally, and feed a stateful VT emulator such as `pyte`. Assert layout, text, cursor, attributes and color on parsed cells, not substring matches on the raw stream: control sequences and partial updates can hide text the user never sees that way.

Inspect the raw bytes for the protocol exchanges the scenario claims. Answer terminal queries once per occurrence, buffer sequences split across reads, and record replies separately from input keys.

- Primary device attributes: `CSI c` or `CSI 0 c` asks for the terminal's DA1, and the terminal answers `CSI ? ... c` such as `CSI ? 1 ; 2 c`. Secondary DA is `CSI > Ps c` with reply `CSI > Pp ; Pv ; Pc c`. [ctlseqs, inspected 2026-12-18]
- XTGETTCAP: `DCS + q Pt ST`, where `Pt` is a semicolon-separated list of hex-encoded terminfo or termcap capability names. A valid request is answered with `DCS 1 + r Pt ST` and each name and value pair, an invalid one with `DCS 0 + r ST`. The interface recognizes special-key capabilities plus `Co` (`colors`), `TN` (`name`) and `RGB`; cursor-movement capabilities are intentionally outside it. [ctlseqs, inspected 2026-12-18]
- OSC: `OSC Ps ; Pt BEL` or `OSC Ps ; Pt ST` sets text parameters. For colors and fonts, `Pt` equal to `?` elicits a reply containing the sequence that would set the same value; dynamic colors include foreground 10 and background 11. Test background reply handling with `OSC 11 ; ? ST`. [ctlseqs, inspected 2026-12-18]
- When the emulator profile claims other queries such as mode or version reporting, answer them according to that profile and cover them in the same way.

## Drive one input at a time

Send one input at a time, log its bytes in hex with cumulative byte offsets, and wait for the expected condition on the parsed screen or application state before the next input. After a bounded settling interval, recheck the condition after the last read; a dialog can appear during that read.

Send the actual key binding the application defines: carriage return `0d` where Enter submits, a bare Escape `1b` with no following sequence byte, Ctrl-C `03`, and the application's navigation keys. For pasted text, honor bracketed paste mode: when the application enabled it, wrap the pasted text in `ESC [ 200 ~` and `ESC [ 201 ~`. [ctlseqs, inspected 2026-12-18]

## Cover the terminal behaviors

- Keyboard navigation: move focus with the application's documented keys, activate a control, and assert focus and caret on the parsed screen.
- Resize after startup: resize the PTY with `TIOCSWINSZ` (notifying the foreground process group with `SIGWINCH`), then set the emulator to the new PTY dimensions before parsing the redraw, then assert the redraw and cursor position; and if the original size is restored, resize both the PTY and the emulator again, with the emulator set before parsing that redraw. A resize that only occurs at startup is not covered.
- Alternate-screen restoration: check the switch bytes. Mode 1049 saves the cursor and switches to the alternate screen buffer after clearing it; modes 1047 and 1048 split those effects. After normal exit, confirm the application restored the primary screen. [ctlseqs, inspected 2026-12-18]
- Mouse mode: check enable and disable of the tracking mode in use, for example 1000 for normal tracking, 1002 for button-event, 1005 for UTF-8 coordinates, 1006 for SGR encoding and 1016 for SGR-Pixels. In SGR 1006 mode the report starts with `CSI <` and semicolon-separated fields. [ctlseqs, inspected 2026-12-18]
- Wide graphemes and combining marks: place East Asian Wide or Fullwidth characters and a base character followed by a combining mark on the screen, then assert cell occupancy and cursor advance. East Asian Width is the normative property behind wide classification, combining marks have no advance width, and the standard notes terminal emulators must tailor width rules rather than use the property as an off-the-shelf answer, so the emulator under test and the application's configured width table decide the expected cells. Extended grapheme clusters keep a base and its combining marks as one user-perceived character. [UAX #11, inspected 2026-12-18] [UAX #29, inspected 2026-12-18]
- `NO_COLOR` and dumb terminals: set `NO_COLOR` for one run and `TERM=dumb` for another, then assert the permitted output change on the parsed screen and raw bytes, plus clean navigation and exit. Do not attribute behavior to the environment that the application or emulator did not show.

## Normalize unstable fields

Before comparing captured output, normalize the fields that legitimately change per run: time and timestamps, PIDs, temporary paths and durations. Keep the normalization narrow so a real difference is not erased. Run the same scenario twice and confirm the normalized result is identical.

## Verify application state outside the screen

Check the result through a persisted file, a database row, an IPC or socket reply, a second launch reading the saved state, or the local server. The screen proves what was painted; the state check proves the application effect. Do not treat an expected string on screen as proof that a save or request succeeded.

## Prove exit and always release the PTY

Keep the master open through the normal quit and its output. Poll only the target child with `waitpid(pid, WNOHANG)` in the same bounded drain loop. [waitpid(2), inspected 2026-12-18] `(0, 0)` means only still running at that poll, not exited, reaped or graceful. A `(pid, status)` result reaped the child in that call: keep the first status, decode normal exit versus terminating signal from it, and never reap the same child twice.

Continue draining until the child is reaped and output ends, or the deadline expires. On Linux, after the last slave side closes, the master returns buffered bytes then fails with `EIO`; a zero-byte read is EOF. Treat `EIO` and EOF alike as end of output only: neither proves graceful exit or a successful effect. Graceful exit requires the normal quit, output drained to end, the saved normal-exit status, and the independent state check; a missing or signal status, a driver kill, or `EIO`/EOF alone is not graceful.

In `finally`, on every exit including an early failure or timeout, poll only the verified owned survivors this run started and has not already reaped, keeping any first wait status. Signal a survivor's owned group only after its fresh group exists; before login_tty creates one, terminate only that child by its handle, never its shared parent group. Keep termination bounded, escalate to a force-stop only if still alive after that bound, and reap each child. Close every remaining PTY descriptor this process still holds in all exits, and remove disposable directories. Closing a descriptor alone does not prove that no live child or open PTY remains. Report cleanup as failed, separately from the product verdict, if any survivor or unreaped child remains after the cleanup deadline.

## Return the evidence

For each scenario report the pinned profile, bytes sent in hex, parsed screen frames before and after, the condition waited on, raw query and reply bytes, the state evidence, the verdict, the child wait status and the cleanup result. A screenshot or recording does not prove terminal input or exit.

## Sources

- XTerm Control Sequences (ctlseqs), revised for XTerm Patch #413, 2026-12-01: https://invisible-island.net/xterm/ctlseqs/ctlseqs.html (inspected 2026-12-18).
- terminfo(5), ncurses 6.6, 2026-10-10: https://invisible-island.net/ncurses/man/terminfo.5.html (inspected 2026-12-18).
- Unicode Standard Annex #11, East Asian Width, Unicode 18.0.0, 2026-07-31: https://www.unicode.org/reports/tr11/ (inspected 2026-12-18).
- Unicode Standard Annex #29, Unicode Text Segmentation, Unicode 18.0.0, 2026-09-01: https://www.unicode.org/reports/tr29/ (inspected 2026-12-18).
- openpty(3): https://man7.org/linux/man-pages/man3/openpty.3.html (inspected 2026-12-18).
- Python 3 `pty` documentation: https://docs.python.org/3/library/pty.html (inspected 2026-12-18).
- waitpid(2): https://man7.org/linux/man-pages/man2/waitpid.2.html (inspected 2026-12-18).
