# Accessibility checklist

Baseline reference for WCAG 2.2 AA audits and remediation.

## Essential checks

Keyboard navigation:
- Every interactive control is reachable via Tab in logical visual order.
- Focus remains visible (`outline` or custom focus ring) on every background.
- Custom widgets support Enter/Space activation, Escape dismissal, and Arrow navigation.
- Zero keyboard traps exist; modals trap focus while open and restore focus on close.
- A skip-to-content link sits at the top of the page (visible on keyboard focus).

Screen readers:
- Informative images carry descriptive `alt` text; decorative images use `alt=""`.
- Every form input pairs with a visible `<label>` (or `aria-label` when space forbids).
- Buttons and links describe their action or destination out of context; icon-only buttons carry `aria-label`.
- Pages carry one `<h1>` and avoid skipping heading levels.
- Dynamic updates announce through `aria-live`; data tables use `<th scope="...">`.

Visual and pointer targets:
- Normal text contrast is >= 4.5:1; large text (>= 24 CSS px, or ~18.67 CSS px bold) and UI component borders/icons are >= 3:1 without rounding failing ratios up.
- Color is never the sole carrier of state; pair color with icons, borders, or text.
- Text scales to 200% without overlap or loss; nothing flashes above 3 Hz.
- Pointer targets satisfy WCAG 2.2 SC 2.5.8 (`24x24` CSS px size or spacing exception; `44x44` CSS px is AAA).

Forms and page metadata:
- Required fields and errors indicate state beyond color, with error summaries focusable and field errors linked via `aria-describedby`.
- Known personal fields include `autocomplete` attributes (`type="email" autocomplete="email"`).
- Document declares `<html lang="...">` and a descriptive `<title>`.

## Semantic HTML patterns

```html
<button type="button" onclick="handleDelete()">Delete item</button>
<a href="/items/123">View item</a>

<label for="email">Email address</label>
<input id="email" type="email" autocomplete="email" required />

<nav aria-label="Main navigation">...</nav>
<dialog aria-modal="true" aria-labelledby="dialog-title">
  <h2 id="dialog-title">Confirm delete</h2>
</dialog>
```

## ARIA live regions

| Attribute | Announcement timing | Use for |
|---|---|---|
| `aria-live="polite"` | Next speech pause | Status confirmations, async results |
| `aria-live="assertive"` | Immediate interruption | Validation errors, urgent alerts |
| `role="status"` | Same as `polite` | Non-blocking status banners |
| `role="alert"` | Same as `assertive` | Error banners |

## Common anti-patterns

| Anti-pattern | Defect | Remediation |
|---|---|---|
| Clickable `<div>` or `<span>` | Unfocusable, no keyboard activation | Replace with `<button>` or `<a href>` |
| Missing `alt` attribute | Screen reader announces filename or skips | Add descriptive `alt` or `alt=""` |
| Color-only state | Invisible to color-blind users | Add text, icon, or pattern |
| Custom dropdown missing ARIA | Unusable via keyboard or screen reader | Prefer `<select>` or full ARIA listbox pattern |
| Removed focus outline | Keyboard users lose cursor location | Style visible focus indicators |
| Empty button or link | Announced with no label | Add visible text or `aria-label` |
| `tabindex > 0` | Breaks natural DOM tab order | Restrict `tabindex` to `0` or `-1` |
