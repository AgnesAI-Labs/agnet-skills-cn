---
name: "gui-testing"
name_zh: "桌面 GUI 测试"
description: "Use when testing a native desktop application window through AT-SPI2, AXUIElement or Windows UI Automation with real keyboard or pointer input and persisted-state checks. Not for browser or Electron pages: use browser-testing. Not for terminal interfaces: use tui-testing."
description_zh: "适用于通过 AT-SPI2、AXUIElement 或 Windows UI Automation 以真实键盘/指针输入及持久化状态检查测试原生桌面应用窗口。不适用于浏览器或 Electron 页面（用 browser-testing）或终端界面（用 tui-testing）。"
author: "gosuda"
version: "1.0.0"
license: Apache-2.0
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "gui"
  - "testing"
  - "development"
examples:
  - "Use gui testing for this task"
  - "Help me apply gui testing to my current project"
examples_zh:
  - "使用桌面 GUI 测试处理此任务"
  - "帮助我将桌面 GUI 测试应用到当前项目中"
---

# Testing native desktop windows

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

Exercise a real application window on Linux, macOS or Windows. You launch the built application, drive it with keyboard or pointer input, confirm the effect through state the application persists or serves, and capture a screenshot only when the claim is visual. This skill runs in the parent; it does not start a subagent. If a platform driver or input path is unavailable, record that scenario as not run and name the missing capability. Never claim behavior for a platform you did not exercise.

## Route the request first

- Browser-rendered page or Electron app: use `browser-testing` instead.
- Terminal or PTY interface: use `tui-testing` instead.
- One-off plain CLI reproduction or profiling, with no native-window assertions: use the `control-cli` reference under `tests-advanced` instead.
- Journey across several services or processes: use `e2e` instead.

## Pick the platform accessibility driver

- Linux uses AT-SPI2 (`atspi` 2.0). Accessible objects expose a role and name, actions through `AtspiAction`, and onscreen bounds through `AtspiComponent`; `ATSPI_RELATION_LABELLED_BY` links a control to its label. `atspi_generate_keyboard_event` synthesizes a keyboard event as if hardware input occurred, and `atspi_generate_mouse_event` synthesizes pointer input at a screen coordinate. The library default method-call timeout is 800 ms, so raise it only for genuinely slow applications. [AT-SPI2, inspected 2026-12-18]
- macOS uses AXUIElement (`AXUIElement.h`). Find elements through `AXUIElementCreateApplication(pid)` and `AXUIElementCopyAttributeValue`, list actions with `AXUIElementCopyActionNames`, invoke them with `AXUIElementPerformAction`, and resolve a point with `AXUIElementCopyElementAtPosition`. Check `AXIsProcessTrusted()` first. Treat `kAXErrorAPIDisabled` as "accessibility API off", `kAXErrorCannotComplete` as "unresponsive or waiting for input", and `kAXErrorInvalidUIElement` as "refetch the element". [AXUIElement.h, inspected 2026-12-18]
- Windows uses Microsoft UI Automation, the Win32 accessibility framework that exposes most desktop UI elements programmatically and is designed for automated test scripts. Query elements through the UI Automation client and assert on the reported control type and name. [Microsoft UI Automation, inspected 2026-12-18]

## Find controls by role and name

Prefer the accessible role and name over screen coordinates. Locate the target control by role and name in the accessibility tree, act on it through its exposed input path, and wait for its state to change. Use coordinates or bounds only when the control has no accessible role or name.

When a canvas or custom-drawn region exposes no accessible children, use image matching or OCR against the captured window as the locator, limited to that region. Record the reason accessibility lookup failed, the template or OCR input, and the match location. Never fall back to image matching for a control that role and name can identify.

## Send real input to a real window

Launch the built executable, wait for its top-level window to be mapped, and bring that window to the foreground through the platform window manager. Record the window id and geometry. For a real-input claim, drive keyboard and pointer events into that window through the host input path or hardware-synthesizing APIs such as `atspi_generate_keyboard_event` and `atspi_generate_mouse_event` on Linux and platform equivalents on macOS and Windows, then wait for focus or control state to change. Setting a widget value directly bypasses focus, dispatch, hit testing and key handling, so it proves no real-input path.

Keep action-level evidence separate: `AtspiAction`, `AXUIElementPerformAction` and UI Automation pattern calls such as Invoke invoke a named control action directly. A pass proves only that the control exposes and handles that action, not key handling, coordinates, hit testing, focus traversal or foreground state. Use an action call only for an action-level claim, labeled as such; if real input is unavailable, report that claim `not run` rather than substituting the action call.

## Pin the environment

Before any build or launch, trusted pinned code runs normally, including an explicitly trusted same-project PR head. Run untrusted or unknown code only in a credential-free, network-denied process sandbox with no host sockets or unrelated mounts and a private virtual display inside the sandbox, never the real desktop. If that sandbox is unavailable, inspect statically only and report execution as `not run`.

Before launch, set and record the settings that change rendering and input:

- Locale, for example `LANG` and `LC_ALL`.
- Theme, including light or dark and the toolkit theme in use.
- Display scale, DPI and font scale, through the toolkit's scale variables.
- Screen size and the window's position and size; confirm the applied geometry from the reported window bounds.

In CI, run the application under a headless virtual display with a fixed screen size and DPI, plus the same locale and theme. Never depend on a developer desktop's settings.

Isolate the profile, settings and data for each run. Point `HOME`, config, cache and data directories at disposable paths, install only the fixture needed by the scenario, and discard them afterwards. Do not touch the user's real profile.

## Wait on conditions, not delays

Wait for an observable condition with a bounded deadline: the window is mapped, an element with the expected role and name is present, the element state changed, a file was written, or a server replied. Poll the condition or subscribe to accessibility events. A fixed sleep is not a wait. After the last read of a settling period, recheck the condition before asserting, because the UI can change during that read.

## Verify application state, not only pixels

Check the effect through state the application itself produces: a persisted file, a database record, an IPC reply, a second launch that reads the stored state, or a request to a local test server. Screenshots are reserved for visual claims such as layout, clipping, theme, contrast or DPI scaling. A matching screenshot does not prove a save, and a state check does not prove a rendering claim.

## Exercise every requested scenario

Exercise every scenario in the request within the repository time budget, and when the budget is spent, stop and report what was covered and what was not. Report each scenario as pass, fail or not run with its evidence; missing accessibility or input support is not a pass.

## Clean up the process group

Start the application in its own process group or session and record the handle before driving it. In a cleanup step that always runs, terminate the whole process group, stop any helper processes the application started, and verify the group is gone. Destroy any disposable sandbox and private display the run required, before removing the disposable profile and data directories and stopping any virtual display started for the run. Keep cleanup signals and timeouts separate from product failures.

## Return the evidence

For each scenario report the steps, the input events sent, the condition waited on, the state evidence with its path or reply, any screenshot and the visual claim it supports, the verdict and the cleanup result. Include the driver and platform you actually ran. Mark unverifiable anything the run could not show.

## Sources

- AT-SPI2 libatspi 2.0 reference (library 2.62.0.1), GNOME: https://gnome.pages.gitlab.gnome.org/at-spi2-core/libatspi/ (inspected 2026-12-18).
- Apple Application Services AXUIElement.h: https://developer.apple.com/documentation/applicationservices/axuielement_h (inspected 2026-12-18).
- Microsoft UI Automation, Win32 documentation (page updated 2025-07-16): https://learn.microsoft.com/en-us/windows/win32/winauto/entry-uiauto-win32 (inspected 2026-12-18).
